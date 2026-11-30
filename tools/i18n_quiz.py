# -*- coding: utf-8 -*-
"""The proactivity check-in, the personal profile it produces, the micro-lessons
and the achievements. Order of tuple values: he, en, fr, ru, ar

Tone rules for everything in this file: talk to the reader the way a slightly
older friend would. Never diagnose, never scold, never say the reader is lazy or
broken. "There is room to grow" beats "you are not good enough".

Gender: write {masculine|feminine} and segment at the WORD, not the phrase.
    good : '{אתה|את} {מתחיל|מתחילה}'   -> unset renders  אתה/את מתחיל/ה
    bad  : '{אתה מתחיל|את מתחילה}'      -> unset renders  אתה מתחיל/את מתחילה
When nobody has said which, the segments are merged into the slash form Hebrew
actually uses, and that only reads well if each pair shares a prefix. For
buttons and imperatives prefer an infinitive or a noun, which is genderless in
Hebrew, Arabic and Russian alike, and needs no segment at all.
"""

QUIZ = {

# ---------- the check-in shell ----------
'qz.t': ('{בוא|בואי} נראה איפה {אתה|את} {עומד|עומדת}', "Let's see where you stand", 'Voyons où tu en es', 'Посмотрим, где ты сейчас', 'لنرَ أين {أنت|أنتِ} الآن'),
'qz.s': ('12 שאלות, בערך דקה. אין תשובות נכונות — רק {ענה|עני} מה באמת קורה אצלך.', '12 questions, about a minute. There are no right answers — just say what actually happens.', '12 questions, environ une minute. Pas de bonne ou de mauvaise réponse — dis simplement ce qui se passe vraiment.', '12 вопросов, примерно минута. Правильных ответов нет — просто скажи, как есть на самом деле.', '12 سؤالاً، نحو دقيقة. لا توجد إجابات صحيحة — {قل|قولي} ما يحدث فعلاً.'),
'qz.count': ('שאלה {n} מתוך {t}', 'Question {n} of {t}', 'Question {n} sur {t}', 'Вопрос {n} из {t}', 'السؤال {n} من {t}'),
'qz.prev':       ('שאלה קודמת', 'Previous question', 'Question précédente', 'Предыдущий вопрос', 'السؤال السابق'),
'qz.notest': ('זו תמונת מצב של עכשיו, והיא משתנה ברגע שמתחילים לעשות.', 'This is a snapshot of right now, and it changes the moment you start taking action.', "C'est une photo de l'instant présent, qui change dès que tu passes à l'action.", 'Это снимок «здесь и сейчас» — он меняется, как только ты начинаешь действовать.', 'هذه صورة للوضع الآن، وتتغيّر حين {تبدأ|تبدئين} بالفعل.'),

# ---------- the five dimensions ----------
'dim.init':      ('יוזמה', 'Initiative', 'Initiative', 'Инициатива', 'المبادرة'),
'dim.goal':      ('מטרות', 'Goals', 'Objectifs', 'Цели', 'الأهداف'),
'dim.time':      ('ניהול זמן', 'Time management', 'Gestion du temps', 'Управление временем', 'إدارة الوقت'),
'dim.solve':     ('מציאת פתרונות',
                  'Finding solutions',
                  'Trouver des solutions',
                  'Поиск решений',
                  'إيجاد الحلول'),
'dim.plan':      ('תכנון מראש', 'Planning ahead', 'Anticipation', 'Планирование', 'التخطيط المسبق'),
'dim.choice':    ('בחירה', 'Choice', 'Choix', 'Выбор', 'الاختيار'),
'rs.st.choice':  ('{אתה יודע|את יודעת} לעצור רגע ולבחור איך להגיב',
                  'you know how to pause and choose how to respond',
                  'tu sais t\'arrêter un instant et choisir comment réagir',
                  'ты умеешь остановиться и выбрать, как реагировать',
                  '{تعرف|تعرفين} كيف {تتوقّف|تتوقّفين} لحظة و{تختار|تختارين} ردّك'),
'rs.gr.choice': ('לעצור רגע בין מה שקרה לבין מה {שאתה עושה|שאת עושה}', 'taking a moment between what happens and what you do', 'faire une pause entre ce qui arrive et ce que tu fais', 'делать паузу между тем, что случилось, и тем, что ты делаешь', 'أن {تتوقّف|تتوقّفي} لحظة بين ما حدث وما {تفعله|تفعلينه}'),
'rs.ac.choice.1': ('כשמשהו מעצבן, {קח|קחי} שלוש נשימות לפני {שאתה עונה|שאת עונה}', 'When something annoys you, take three breaths before answering', "Quand quelque chose t'agace, prends trois respirations avant de répondre", 'Когда что-то злит, сделай три вдоха, прежде чем отвечать', 'حين يزعجك شيء، {خذ|خذي} ثلاثة أنفاس قبل أن {تردّ|تردّي}'),
'rs.ac.choice.2':('בערב, {כתוב|כתבי} רגע אחד שבו בחרת איך להגיב',
                  'In the evening, write down one moment when you chose how to respond',
                  'Le soir, note un moment où tu as choisi comment réagir',
                  'Вечером запиши один момент, когда ты выбрал{|а}, как реагировать',
                  'في المساء، {اكتب|اكتبي} لحظة واحدة {اخترت|اخترتِ} فيها كيف {تتصرّف|تتصرّفين}'),
'rs.ac.choice.3': ('פעם ביום, {החלף|החליפי} "אני {חייב|חייבת}" ב"אני {בוחר|בוחרת}"', 'Once a day, swap "I have to" for "I choose to"', 'Une fois par jour, remplace « je dois » par « je choisis »', 'Раз в день заменяй «я долж{ен|на}» на «я выбираю»', 'مرة في اليوم، {استبدل|استبدلي} "يجب عليّ" بـ"أنا أختار"'),
'rs.newdim': ('נוסף לשאלון תחום חדש: בחירה. {ענה|עני} שוב כדי לראות אותו.', 'The check-in has a new area: choice. Take it again to see it.', 'Le bilan a un nouveau domaine : le choix. Refais-le pour le voir.', 'В опросе появилась новая область — выбор. Пройди его снова, чтобы её увидеть.', 'أُضيف إلى الاستبيان مجال جديد: الاختيار. {أجب|أجيبي} مجدداً {لتراه|لتريه}.'),

# The questions themselves live in i18n_qbands.py, one set per age band.

# ---------- results screen ----------
'rs.t':          ('הפרופיל שלך', 'Your profile', 'Ton profil', 'Твой профиль', 'ملفك الشخصي'),
'rs.s': ('זו נקודת ההתחלה שלך. מכאן רק מתקדמים.', 'This is your starting point. From here, you only move forward.', "C'est ton point de départ. À partir de là, tu ne peux qu'avancer.", 'Это твоя точка старта. Отсюда — только вперёд.', 'هذه نقطة انطلاقك. من هنا، إلى الأمام فقط.'),
'rs.index':      ('מדד פרואקטיביות', 'Proactivity score', 'Indice de proactivité', 'Индекс проактивности', 'مؤشر المبادرة'),
'rs.mean':       ('מה זה אומר?', 'What does this mean?', 'Ça veut dire quoi ?', 'Что это значит?', 'ماذا يعني هذا؟'),
'rs.try':        ('מה כדאי לך לנסות', 'What to try next', 'À essayer maintenant', 'Что стоит попробовать', 'ما الذي يستحق تجربته'),
'rs.cta': ('קדימה, נתחיל', "Come on, let's get started", 'Allez, on commence', 'Отлично, начнём', 'هيا نبدأ'),
'rs.again': ('לענות שוב', 'Answer again', 'Refaire le bilan', 'Пройти заново', '{أعد|أعيدي} الإجابة'),
'rs.updated':    ('הפרופיל עודכן', 'Profile updated', 'Profil mis à jour', 'Профиль обновлён', 'تم تحديث الملف'),
'rs.ageband': ('הגיל השתנה מאז שענית. אם בא לך, אפשר לענות שוב על שאלות שמתאימות יותר.', 'Your age has changed since you answered. If you like, retake it with questions that fit better.', 'Ton âge a changé depuis tes réponses. Si tu veux, refais le bilan avec des questions plus adaptées.', 'Твой возраст изменился с тех пор, как ты отвечал{|а}. Если хочешь, пройди заново — вопросы подойдут лучше.', 'تغيّر عمرك منذ أن أجبت. إن شئت، {أعد|أعيدي} الإجابة على أسئلة تناسبك أكثر.'),
'rs.none': ('השאלון מחכה לך. זה לוקח דקה.', 'The check-in is waiting for you. It takes a minute.', "Le bilan t'attend. Ça prend une minute.", 'Опрос ждёт тебя. Это займёт минуту.', 'الاستبيان بانتظارك. يستغرق دقيقة.'),

# ---------- score bands ----------
'rs.b1': ('בתחילת הדרך', 'Just starting', 'Au début', 'В самом начале', 'في البداية'),
'rs.b2': ('בונה תנופה', 'Building momentum', "Prise d'élan", 'Набираешь ход', '{تبني|تبنين} زخماً'),
'rs.b3': ('בשליטה', 'In control', 'Aux commandes', 'Всё под контролем', '{مُمسِك|مُمسِكة} بالزمام'),
'rs.b4': ('{מוביל|מובילה} את עצמך', 'Leading yourself', 'Pilote de ta vie', 'Сам{|а} себе лидер', '{تقود|تقودين} نفسك'),

# ---------- interpretation: strengths (one per dimension) ----------
'rs.st.init':    ('כשמשהו חשוב לך, {אתה|את} לא מחכה שיגידו לך — {אתה|את} {זז|זזה}',
                  'when something matters to you, you do not wait to be told — you move',
                  'quand un truc compte pour toi, tu n\'attends pas qu\'on te le dise — tu bouges',
                  'когда что-то для тебя важно, ты не ждёшь указаний — ты действуешь',
                  'حين يهمّك شيء، لا {تنتظر|تنتظرين} أن يُطلب منك — بل {تتحرّك|تتحرّكين}'),
'rs.st.goal': ('{אתה יודע|את יודעת} לאן {אתה רוצה|את רוצה} להגיע, וזה כבר חצי מהעבודה', 'you know where you want to get to, and that is already half the work', "tu sais où tu veux aller, et c'est déjà la moitié du travail", 'ты знаешь, куда хочешь прийти, а это уже половина дела', '{تعرف|تعرفين} إلى أين {تريد|تريدين} الوصول، وهذا نصف العمل'),
'rs.st.time': ('{אתה יודע|את יודעת} להתחיל בזמן במקום לרוץ בסוף', 'you know how to start on time instead of sprinting at the end', 'tu sais démarrer à temps au lieu de tout faire à la dernière minute', 'ты умеешь начинать вовремя, а не гнать в последний момент', '{تعرف|تعرفين} كيف {تبدأ|تبدئين} في الوقت المناسب بدل الركض في اللحظة الأخيرة'),
'rs.st.solve': ('כשמשהו נתקע, {אתה מחפש|את מחפשת} פתרון במקום להיתקע איתו', 'when something jams, you look for a way through instead of freezing', 'quand ça coince, tu cherches une solution au lieu de rester bloqué{|e}', 'когда что-то застревает, ты ищешь выход, а не зависаешь', 'حين يتعطّل شيء، {تبحث|تبحثين} عن حلّ بدل أن {تتجمّد|تتجمّدي}'),
'rs.st.plan': ('{אתה חושב|את חושבת} קדימה, ולכן פחות דברים מפתיעים אותך', 'you think ahead, so fewer things catch you off guard', 'tu anticipes, donc moins de choses te prennent au dépourvu', 'ты думаешь наперёд, поэтому тебя реже что-то застаёт врасплох', '{تفكّر|تفكّرين} مسبقاً، لذا يقلّ ما يفاجئك'),

# ---------- interpretation: growth areas (one per dimension) ----------
'rs.gr.init':    ('לקחת את הצעד הראשון בעצמך',
                  'taking the first step yourself',
                  'faire le premier pas toi-même',
                  'делать первый шаг сам{|а}',
                  'أن {تأخذ|تأخذي} الخطوة الأولى بنفسك'),
'rs.gr.goal':    ('לכתוב את מה שחשוב לך, כדי שיהפוך לתוכנית',
                  'writing down what matters to you so it becomes a plan',
                  'écrire ce qui compte pour toi pour en faire un plan',
                  'записывать важное, чтобы оно стало планом',
                  'أن {تكتب|تكتبي} ما يهمّك ليصبح خطة'),
'rs.gr.time': ('לתת לדברים החשובים מקום קבוע, עוד לפני שהם דחופים', 'giving the important things a fixed place before they turn urgent', "donner une place fixe à l'important avant qu'il devienne urgent", 'отводить важному постоянное место, пока оно не стало срочным', 'أن {تخصّص|تخصّصي} للأمور المهمة مكاناً ثابتاً قبل أن تصبح عاجلة'),
'rs.gr.solve':   ('לנסות דרך נוספת כשמשהו נתקע',
                  'trying another way when something gets stuck',
                  'essayer une autre voie quand ça bloque',
                  'пробовать другой путь, когда что-то застряло',
                  'أن {تجرّب|تجرّبي} طريقاً آخر حين يتعثّر شيء'),
'rs.gr.plan':    ('לפתוח את היום עם תוכנית קצרה',
                  'starting the day with a short plan',
                  'commencer la journée avec un petit plan',
                  'начинать день с короткого плана',
                  'أن {تبدأ|تبدئي} يومك بخطة قصيرة'),

'rs.line': ('נראה ש{strong}. הצעד הבא שלך: {grow}. שם מחכה לך הצמיחה הכי גדולה עכשיו.', 'It looks like {strong}. Your next step: {grow}. That is where you can grow the most right now.', "On dirait que {strong}. Ton prochain pas : {grow}. C'est là que tu peux le plus progresser maintenant.", 'Похоже, {strong}. Твой следующий шаг: {grow}. Именно здесь ты сейчас можешь вырасти больше всего.', 'يبدو أنك {strong}. خطوتك التالية: {grow}. هنا أكبر مساحة للنمو الآن.'),

# ---------- three suggested actions, per weakest dimension ----------
'rs.ac.init.1': ('{בחר|בחרי} דבר אחד השבוע {שאתה עושה|שאת עושה} בלי שמישהו ביקש', 'Pick one thing to do this week without anyone asking', "Cette semaine, choisis une chose à faire sans qu'on te le demande", 'Выбери на этой неделе одно дело, которое сделаешь, не дожидаясь просьбы', '{اختر|اختاري} شيئاً واحداً هذا الأسبوع {تفعله|تفعلينه} دون أن يطلبه أحد'),
'rs.ac.init.2': ('בפעם הבאה שמחפשים מתנדב — {תן|תני} לעצמך 3 שניות {ותרים|ותרימי} יד', 'Next time they need a volunteer — give yourself 3 seconds and raise your hand', "La prochaine fois qu'on cherche un volontaire, compte jusqu'à 3 et lève la main", 'Когда в следующий раз будут искать добровольца, дай себе 3 секунды и подними руку', 'في المرة القادمة حين يطلبون متطوّعاً — {امنح|امنحي} نفسك 3 ثوانٍ {وارفع|وارفعي} يدك'),
'rs.ac.init.3': ('{שלח|שלחי} הודעה טובה למישהו — חבר, מורה, מישהו מהמשפחה', 'Send a kind message to someone — a friend, a teacher, a family member', "Envoie un message sympa à quelqu'un — un ami, un prof, ta famille", 'Отправь доброе сообщение кому-нибудь — другу, учителю, родным', '{أرسل|أرسلي} رسالة لطيفة لأحد — صديق أو معلّم أو أحد من العائلة'),

'rs.ac.goal.1':  ('{כתוב|כתבי} מטרה אחת במשפט אחד, עם תאריך',
                  'Write one goal in one sentence, with a date',
                  'Écris un objectif en une phrase, avec une date',
                  'Запиши одну цель в одном предложении, со сроком',
                  '{اكتب|اكتبي} هدفاً واحداً في جملة واحدة، مع تاريخ'),
'rs.ac.goal.2': ('{פרק|פרקי} אותה לצעד אחד שאפשר לעשות היום', 'Break it into one step you can do today', "Découpe-le en une étape faisable aujourd'hui", 'Выдели из неё один шаг, который можно сделать сегодня', '{استخرج|استخرجي} منه خطوة واحدة يمكنك فعلها اليوم'),
'rs.ac.goal.3':  ('בסוף השבוע {תסתכל|תסתכלי} עליה שוב {ותשנה|ותשני} מה שצריך',
                  'At the end of the week look at it again and change what needs changing',
                  'En fin de semaine, relis-le et ajuste ce qu\'il faut',
                  'В конце недели посмотри на неё снова и поменяй, что нужно',
                  'في نهاية الأسبوع {انظر|انظري} إليه مجدداً {وغيّر|وغيّري} ما يلزم'),

'rs.ac.time.1':  ('{בחר|בחרי} משימה אחת {ותן|ותני} לה 5 דקות עכשיו',
                  'Pick one task and give it 5 minutes now',
                  'Choisis une tâche et donne-lui 5 minutes maintenant',
                  'Выбери одну задачу и удели ей 5 минут прямо сейчас',
                  '{اختر|اختاري} مهمة واحدة {وامنحها|وامنحيها} 5 دقائق الآن'),
'rs.ac.time.2': ('{קבע|קבעי} לעצמך שעה קבועה ביום למשימה אחת', 'Give one task a fixed hour in your day', 'Donne à une tâche une heure fixe dans ta journée', 'Закрепи за одной задачей постоянное время в течение дня', '{خصّص|خصّصي} لمهمة واحدة ساعة ثابتة في يومك'),
'rs.ac.time.3':  ('{התחל|התחילי} את היום מהמשימה הכי חשובה — ומשם הכל קל יותר',
                  'Start the day with the most important task — everything is easier after that',
                  'Commence la journée par la tâche la plus importante — tout devient plus simple ensuite',
                  'Начни день с самой важной задачи — дальше всё легче',
                  '{ابدأ|ابدئي} يومك بالمهمة الأهم — وبعدها كل شيء أسهل'),

'rs.ac.solve.1': ('{תן|תני} לעצמך 10 דקות של ניסיון לבד — לפעמים זה כל מה שצריך',
                  'Give yourself 10 minutes to try on your own — sometimes that is all it takes',
                  'Donne-toi 10 minutes pour essayer seul{|e} — parfois, ça suffit',
                  'Дай себе 10 минут попробовать сам{|а} — иногда этого достаточно',
                  '{امنح|امنحي} نفسك 10 دقائق للمحاولة بمفردك — أحياناً هذا كل ما يلزم'),
'rs.ac.solve.2': ('{בחר|בחרי} משהו {שאתה רוצה|שאת רוצה} לשפר, {וכתוב|וכתבי} רעיון אחד איך',
                  'Pick something you want to improve and write one idea for how',
                  'Choisis une chose à améliorer et écris une idée pour y arriver',
                  'Выбери то, что хочешь улучшить, и запиши одну идею, как это сделать',
                  '{اختر|اختاري} شيئاً {تريد|تريدين} تحسينه {واكتب|واكتبي} فكرة واحدة لذلك'),
'rs.ac.solve.3': ('{נסה|נסי} דרך חדשה לעשות משהו מוכר — שינוי אחד קטן',
                  'Try a new way of doing something familiar — one small change',
                  'Essaie une nouvelle façon de faire un truc habituel — un petit changement',
                  'Попробуй сделать привычное по-новому — одно маленькое изменение',
                  '{جرّب|جرّبي} طريقة جديدة لشيء مألوف — تغيير صغير واحد'),

'rs.ac.plan.1':  ('בערב, {כתוב|כתבי} שלושה דברים למחר. לא יותר',
                  'In the evening, write three things for tomorrow. No more',
                  'Le soir, écris trois choses pour demain. Pas plus',
                  'Вечером запиши три дела на завтра. Не больше',
                  'في المساء، {اكتب|اكتبي} ثلاثة أشياء للغد. لا أكثر'),
'rs.ac.plan.2': ('{הכן|הכיני} בערב את מה שצריך למחר, במקום בבוקר', 'In the evening, get ready what you need for tomorrow, instead of in the morning', 'Prépare le lendemain le soir plutôt que le matin', 'Готовь завтрашний день вечером, а не утром', '{جهّز|جهّزي} ما يلزم للغد في الليل بدل الصباح'),
'rs.ac.plan.3': ('{בחר|בחרי} יום קבוע בשבוע להסתכל על השבוע הבא', 'Pick one fixed day a week to look at the week ahead', 'Choisis un jour fixe par semaine pour regarder la semaine à venir', 'Выбери постоянный день недели, чтобы продумать следующую неделю', '{اختر|اختاري} يوماً ثابتاً في الأسبوع للنظر في الأسبوع القادم'),

# ---------- micro-lessons ----------
'ls.t': ('ללמוד להיות פרואקטיבי{|ת}', 'Learn to be proactive', 'Apprendre à être proacti{f|ve}', 'Учимся быть проактивными', '{تعلّم أن تكون مبادراً|تعلّمي أن تكوني مبادرة}'),
'ls.s': ('הסברים קצרים. כל אחד לוקח פחות מדקה, ונגמר בדבר אחד שאפשר לעשות עכשיו.', 'Short reads. Each one takes under a minute and ends with one thing you can do now.', "Des lectures courtes : moins d'une minute chacune, avec une action à faire tout de suite.", 'Короткие тексты. Каждый — меньше минуты, а в конце — одно дело, которое можно сделать сразу.', 'شروح قصيرة. كلٌّ منها يستغرق أقل من دقيقة، وينتهي بشيء يمكنك فعله الآن.'),
'ls.ex':         ('בחיים האמיתיים', 'In real life', 'Dans la vraie vie', 'В реальной жизни', 'في الحياة الواقعية'),
'ls.do':         ('{תעשה|תעשי} את זה עכשיו', 'Do this now', 'Fais ça maintenant', 'Сделай это сейчас', '{افعل|افعلي} هذا الآن'),
'ls.read':       ('30 שניות', '30 seconds', '30 secondes', '30 секунд', '30 ثانية'),
'ls.read2':      ('דקה', '1 minute', '1 minute', '1 минута', 'دقيقة'),
'ls.mk': ('קראתי', 'Mark as read', 'Marquer comme lu', 'Отметить как прочитанное', 'وضع علامة كمقروء'),
'ls.done':       ('נקרא', 'Read', 'Lu', 'Прочитано', 'مقروء'),

'ls.1.t': ('מה זה פרואקטיבי?', 'What does proactive mean?', "C'est quoi, être proactif ?", 'Что такое проактивность?', 'ما معنى المبادرة؟'),
'ls.1.b': ('פרואקטיבי זה לא להיות {עסוק|עסוקה} כל היום. זה פשוט לשים לב שיש לך בחירה — ולעשות משהו איתה, במקום לחכות שמישהו יחליט במקומך.', 'Being proactive is not being busy all day. It is noticing that you have a choice — and doing something with it, instead of waiting for someone to decide for you.', "Être proacti{f|ve}, ce n'est pas être occupé{|e} toute la journée. C'est remarquer que tu as le choix — et en faire quelque chose, au lieu d'attendre qu'on décide pour toi.", 'Быть проактивным — не значит быть занятым весь день. Это значит заметить, что у тебя есть выбор, и что-то с ним сделать, вместо того чтобы ждать, пока решат за тебя.', 'أن {تكون مبادراً|تكوني مبادرة} لا يعني أن {تكون مشغولاً|تكوني مشغولة} طوال اليوم. يعني أن {تلاحظ|تلاحظي} أن لديك خياراً — وأن {تفعل|تفعلي} به شيئاً بدل انتظار من يقرر عنك.'),
'ls.1.e': ('המורה אמרה שיהיה מבחן "בקרוב". התגובה הרגילה: לחכות לתאריך. הפרואקטיבית: לשאול מתי, ולפתוח את החומר היום.', 'The teacher said there will be a test "soon". The usual move: wait for a date. The proactive one: ask when, and open the material today.', "La prof a dit qu'il y aurait un contrôle « bientôt ». Réflexe habituel : attendre la date. Réflexe proactif : demander quand, et ouvrir le cours aujourd'hui.", 'Учитель сказал, что скоро контрольная. Обычная реакция — ждать даты. Проактивная — спросить когда и открыть материал сегодня.', 'قالت المعلّمة إن هناك امتحاناً «قريباً». التصرّف المعتاد: انتظار الموعد. التصرّف المبادر: السؤال عن الموعد، وفتح المادة اليوم.'),
'ls.1.d': ('{חשוב|חשבי} על דבר אחד {שאתה מחכה|שאת מחכה} לו כרגע. איזה צעד {אתה יכול|את יכולה} לעשות בלי לחכות?', 'Think of one thing you are waiting on right now. What step could you take without waiting?', 'Pense à une chose que tu attends en ce moment. Quel pas peux-tu faire sans attendre ?', 'Подумай о чём-то, чего ты сейчас ждёшь. Какой шаг можно сделать, не дожидаясь?', '{فكّر|فكّري} بشيء {تنتظره|تنتظرينه} الآن. ما الخطوة التي يمكنك اتخاذها دون انتظار؟'),

'ls.2.t': ('פרואקטיבי מול ריאקטיבי', 'Proactive vs reactive', 'Proactif ou réactif', 'Проактивный или реактивный', 'المبادرة أم ردّ الفعل'),
'ls.2.b': ('ריאקטיבי = החיים קורים לך {ואתה מגיב|ואת מגיבה}. פרואקטיבי = {אתה מחליט|את מחליטה} מראש ואז {פועל|פועלת}. שני האנשים האלה עושים בערך אותם דברים — רק בסדר הפוך.', 'Reactive = life happens to you and you respond. Proactive = you decide first and then act. Both people do roughly the same things — just in the opposite order.', "Réactif = la vie t'arrive dessus et tu réagis. Proactif = tu décides d'abord, puis tu agis. Les deux font à peu près les mêmes choses — dans l'ordre inverse.", 'Реактивный — события происходят с тобой, а ты реагируешь. Проактивный — ты сначала решаешь, потом действуешь. Оба делают примерно одно и то же, только в обратном порядке.', 'ردّ الفعل: تحدث لك الأمور {فتستجيب|فتستجيبين}. المبادرة: {تقرّر|تقرّرين} أولاً ثم {تتصرّف|تتصرّفين}. في الحالتين الأفعال نفسها تقريباً — لكن بترتيب معكوس.'),
'ls.2.e': ('נגמר לך המקום בטלפון בדיוק כשצריך לצלם. ריאקטיבי: למחוק בפאניקה. פרואקטיבי: לפנות מקום כבר בשבוע שעבר.', 'Your phone runs out of space exactly when you need to film. Reactive: you delete things in a panic. Proactive: you cleared space last week.', "Ton téléphone est plein pile au moment où tu dois filmer. Réactif : tu supprimes en panique. Proactif : tu avais fait de la place la semaine d'avant.", 'Память в телефоне кончилась ровно тогда, когда надо снимать. Реактивно — в панике удалять файлы. Проактивно — освободить место ещё на прошлой неделе.', 'تمتلئ ذاكرة هاتفك تماماً حين {تحتاج|تحتاجين} إلى التصوير. ردّ الفعل: الحذف في ذعر. المبادرة: إفراغ مساحة في الأسبوع الماضي.'),
'ls.2.d': ('{מצא|מצאי} דבר אחד {שאתה יודע|שאת יודעת} שיתפוצץ עליך בעוד שבוע. {טפל|טפלי} בו חמש דקות היום.', 'Find one thing you know will blow up on you in a week. Give it five minutes today.', "Trouve un truc qui va te retomber dessus dans une semaine. Donne-lui cinq minutes aujourd'hui.", 'Найди одно дело, которое рванёт через неделю. Дай ему пять минут сегодня.', '{ابحث|ابحثي} عن شيء {تعرف|تعرفين} أنه سيتحوّل إلى مشكلة بعد أسبوع. {امنحه|امنحيه} خمس دقائق اليوم.'),

'ls.3.t': ('איך מפסיקים לחכות למוטיבציה', 'How to stop waiting for motivation', "Arrêter d'attendre la motivation", 'Как перестать ждать мотивацию', 'كيف {تتوقّف|تتوقّفين} عن انتظار الحماس'),
'ls.3.b': ('מוטיבציה כמעט אף פעם לא מגיעה לפני הפעולה. היא מגיעה אחריה. {אתה|את} לא {צריך|צריכה} לחכות שיתחשק לך — {אתה מתחיל|את מתחילה} בקטן, והחשק מגיע תוך כדי.', 'Motivation almost never shows up before the action. It shows up after. You do not need to wait until you feel like it — you start small, and the feeling catches up.', "La motivation n'arrive presque jamais avant l'action. Elle arrive après. Tu n'as pas besoin d'attendre l'envie — commence petit, et l'envie suit.", 'Мотивация почти никогда не приходит до действия. Она приходит после. Не нужно ждать желания — начни с малого, и желание догонит.', 'نادراً ما يأتي الحماس قبل الفعل. إنه يأتي بعده. لست بحاجة إلى انتظار الرغبة — {ابدأ|ابدئي} بخطوة صغيرة، وستلحق بك الرغبة.'),
'ls.3.e': ('אף אחד לא מרגיש מוטיבציה לצאת לריצה בגשם. אבל אחרי שתי דקות ריצה, כבר לא בא לך לעצור.', 'Nobody feels motivated to run in the rain. But two minutes into the run, stopping is the last thing you want.', "Personne n'a envie de courir sous la pluie. Mais deux minutes après le départ, tu n'as plus envie de t'arrêter.", 'Никто не хочет бежать под дождём. Но через две минуты бега остановиться уже не хочется.', 'لا أحد يشعر بالحماس للركض تحت المطر. لكن بعد دقيقتين من الركض، آخر ما {تريده|تريدينه} هو التوقّف.'),
'ls.3.d': ('{בחר|בחרי} משימה. {עשה|עשי} ממנה שתי דקות בלי לחשוב אם בא לך.', 'Pick a task. Do two minutes of it without asking whether you feel like it.', 'Choisis une tâche. Fais-en deux minutes sans te demander si tu en as envie.', 'Выбери задачу. Позанимайся ею две минуты, не спрашивая себя, хочется ли.', '{اختر|اختاري} مهمة. {افعل|افعلي} منها دقيقتين دون أن {تسأل|تسألي} إن كنت {ترغب|ترغبين}.'),

'ls.4.t': ('איך מתחילים כשאין כוח', 'How to start with no energy', 'Démarrer sans énergie', 'Как начать без сил', 'كيف {تبدأ وأنت|تبدئين وأنتِ} بلا طاقة'),
'ls.4.b': ('כשאין כוח, הבעיה כמעט תמיד היא הגודל של המשימה, לא הכוח שלך. {תקטין|תקטיני} אותה עד שהיא נראית מגוחכת: לא "לסדר את החדר" אלא "לאסוף חמישה דברים מהרצפה".', 'When you have no energy, the problem is almost always the size of the task, not your energy. Shrink it until it looks ridiculous: not "tidy my room" but "pick five things off the floor".', "Quand tu n'as plus d'énergie, le problème est presque toujours la taille de la tâche, pas ton énergie. Réduis-la jusqu'à ce qu'elle paraisse ridicule : pas « ranger ma chambre » mais « ramasser cinq trucs par terre ».", 'Когда нет сил, проблема почти всегда в размере задачи, а не в твоих силах. Уменьши её до смешного: не «убрать комнату», а «поднять пять вещей с пола».', 'حين لا {تملك|تملكين} طاقة، فالمشكلة غالباً في حجم المهمة لا في طاقتك. {صغّرها|صغّريها} حتى تبدو سخيفة: ليس «أرتّب غرفتي» بل «ألتقط خمسة أشياء عن الأرض».'),
'ls.4.e': ('שיעורי בית שנראים כמו שעתיים. {תפתח|תפתחי} רק את המחברת {ותכתוב|ותכתבי} את התאריך. בדרך כלל לא {תעצור|תעצרי} שם.', 'Homework that looks like two hours. Just open the notebook and write the date. You usually will not stop there.', "Des devoirs qui ont l'air de prendre deux heures. Ouvre juste le cahier et écris la date. En général, tu ne t'arrêtes pas là.", 'Домашка, на которую, кажется, уйдёт два часа. Просто открой тетрадь и напиши дату. Обычно на этом ты не остановишься.', 'واجب يبدو وكأنه ساعتان. {افتح|افتحي} الدفتر {واكتب|واكتبي} التاريخ فقط. غالباً لن {تتوقّف|تتوقّفي} عند هذا.'),
'ls.4.d':        ('{קח|קחי} משימה גדולה שדחית {וכתוב|וכתבי} את הגרסה הכי קטנה שלה. ואז {עשה|עשי} אותה.',
                  'Take a big task you have postponed and write its smallest possible version. Then do that.',
                  'Prends une grosse tâche repoussée et écris sa plus petite version. Puis fais-la.',
                  'Возьми большую отложенную задачу и запиши её минимальную версию. И сделай именно её.',
                  '{خذ|خذي} مهمة كبيرة أجّلتها {واكتب|واكتبي} أصغر نسخة منها. ثم {افعلها|افعليها}.'),

'ls.5.t': ('איך מתמודדים עם דחיינות', 'How to deal with procrastination', 'Gérer la procrastination', 'Что делать с прокрастинацией', 'كيف {تتعامل|تتعاملين} مع التسويف'),
'ls.5.b': ('דחיינות היא כמעט תמיד בריחה מרגש, ולא עצלנות: פחד להיכשל, שעמום, או שפשוט לא ברור מאיפה מתחילים. ברגע שהצעד הראשון ברור וקטן, אין ממה לברוח.', 'Procrastination is almost always escaping a feeling, not laziness: fear of failing, boredom, or simply not knowing where to start. Once the first step is small and clear, there is nothing to escape from.', "La procrastination, c'est presque toujours fuir une émotion, pas de la paresse : peur d'échouer, ennui, ou juste ne pas savoir par où commencer. Dès que la première étape est petite et claire, il n'y a plus rien à fuir.", 'Прокрастинация — почти всегда бегство от чувства, а не лень: страх провала, скука или просто непонятно, с чего начать. Когда первый шаг маленький и понятный, бежать не от чего.', 'التسويف غالباً هروب من شعور لا كسل: الخوف من الفشل، أو الملل، أو ببساطة عدم وضوح البداية. حين تكون الخطوة الأولى صغيرة وواضحة، لا يبقى ما {تهرب|تهربين} منه.'),
'ls.5.e': ('עבודה שצריך להגיש. {אתה נמנע|את נמנעת} ממנה שבוע — לא כי היא קשה, אלא כי אין לך מושג במה מתחילים.', 'An assignment you have to hand in. You avoid it for a week — not because it is hard, but because you have no idea where to start.', "Un devoir à rendre. Tu l'évites une semaine — pas parce que c'est dur, mais parce que tu ne sais pas par où commencer.", 'Работа, которую надо сдать. Ты избегаешь её неделю — не потому, что сложно, а потому что непонятно, с чего начать.', 'مهمة عليك تسليمها. {تتجنّبها|تتجنّبينها} أسبوعاً — لا لأنها صعبة، بل لأنك لا {تعرف|تعرفين} من أين {تبدأ|تبدئين}.'),
'ls.5.d': ('{כתוב|כתבי} את המשימה {שאתה|שאת} הכי דוחה, ואז {כתוב|כתבי} לידה מה השורה הראשונה שאפשר לכתוב בה.', 'Write down the task you avoid most, then write next to it the very first line you could put in it.', 'Note la tâche que tu évites le plus, puis, à côté, la toute première ligne que tu pourrais y écrire.', 'Запиши задачу, которую избегаешь больше всего, а рядом — самую первую строчку, которую в ней можно написать.', '{اكتب|اكتبي} المهمة التي {تتجنّبها|تتجنّبينها} أكثر، ثم {اكتب|اكتبي} بجانبها أول سطر يمكنك كتابته فيها.'),

'ls.6.t': ('איך מציבים מטרה שבאמת קורית', 'How to set a goal that actually happens', 'Fixer un objectif qui se réalise', 'Как поставить цель, которая сбудется', 'كيف {تضع|تضعين} هدفاً يتحقّق فعلاً'),
'ls.6.b': ('מטרה טובה עונה על שלוש שאלות: מה בדיוק, עד מתי, ומה הצעד הראשון. "להשתפר בכדורסל" זו לא מטרה. "לזרוק 50 זריקות עונשין שלוש פעמים בשבוע עד סוף החודש" זו כן.', 'A good goal answers three questions: what exactly, by when, and what is the first step. "Get better at basketball" is not a goal. "Shoot 50 free throws three times a week until the end of the month" is.', "Un bon objectif répond à trois questions : quoi exactement, pour quand, et quelle est la première étape. « Progresser au basket » n'est pas un objectif. « Tirer 50 lancers francs trois fois par semaine jusqu'à la fin du mois », si.", 'Хорошая цель отвечает на три вопроса: что именно, к какому сроку и какой первый шаг. «Стать лучше в баскетболе» — не цель. «Бросать 50 штрафных три раза в неделю до конца месяца» — цель.', 'الهدف الجيد يجيب على ثلاثة أسئلة: ماذا بالضبط، ومتى، وما الخطوة الأولى. «أتحسّن في كرة السلة» ليس هدفاً. «أسدّد 50 رمية حرة ثلاث مرات أسبوعياً حتى نهاية الشهر» هدف.'),
'ls.6.e':        ('"אני רוצה להיות בכושר" נשאר שנה באוויר. "לרוץ 20 דקות בשלישי וחמישי" מתחיל ביום שלישי.',
                  '"I want to get fit" floats around for a year. "Run 20 minutes on Tuesday and Thursday" starts on Tuesday.',
                  '« Je veux me remettre en forme » traîne un an. « Courir 20 minutes mardi et jeudi » commence mardi.',
                  '«Хочу быть в форме» висит в воздухе год. «Бегать 20 минут во вторник и четверг» начинается во вторник.',
                  '«أريد أن أصبح لائقاً» يبقى معلّقاً سنة. «أركض 20 دقيقة الثلاثاء والخميس» يبدأ يوم الثلاثاء.'),
'ls.6.d': ('{קח|קחי} מטרה שיש לך בראש {והוסף|והוסיפי} לה מספר ותאריך.', 'Take a goal you have in your head and add a number and a date to it.', 'Prends un objectif que tu as en tête et ajoute-lui un chiffre et une date.', 'Возьми цель, которая у тебя в голове, и добавь к ней число и дату.', '{خذ|خذي} هدفاً في رأسك {وأضف|وأضيفي} إليه رقماً وتاريخاً.'),

'ls.7.t':        ('איך מטרה הופכת להרגל', 'How a goal turns into a habit', 'Transformer un objectif en habitude', 'Как цель становится привычкой', 'كيف يتحوّل الهدف إلى عادة'),
'ls.7.b': ('הרגל נבנה כשהפעולה מקבלת מקום קבוע — אותה שעה, אותו מקום, אחרי אותו דבר. {אתה|את} כבר לא {צריך|צריכה} להחליט כל יום מחדש, וזה בדיוק מה שחוסך את הכוח.', 'A habit forms when the action gets a fixed slot — same time, same place, right after the same thing. You stop having to decide every day, and that is exactly what saves the energy.', "Une habitude se crée quand l'action a une place fixe — même heure, même endroit, juste après la même chose. Tu n'as plus à décider chaque jour, et c'est ça qui économise l'énergie.", 'Привычка складывается, когда у действия есть постоянное место — то же время, то же место, сразу после того же события. Не нужно решать заново каждый день — именно это и экономит силы.', 'تتكوّن العادة حين يحصل الفعل على مكان ثابت — الوقت نفسه، المكان نفسه، بعد الشيء نفسه. لن {تضطر|تضطري} إلى اتخاذ القرار كل يوم، وهذا بالضبط ما يوفّر الطاقة.'),
'ls.7.e': ('"אקרא כשיהיה לי זמן" לא קורה. "אקרא עשר דקות אחרי שאני {מצחצח|מצחצחת} שיניים" קורה כמעט מעצמו.', '"I will read when I have time" does not happen. "I read ten minutes right after brushing my teeth" almost runs itself.', "« Je lirai quand j'aurai le temps » ne se fait jamais. « Je lis dix minutes après m'être brossé les dents » se fait presque tout seul.", '«Почитаю, когда будет время» так и остаётся словами. «Читаю десять минут сразу после чистки зубов» работает почти само.', '«سأقرأ حين يتوفّر الوقت» لا يحدث. «أقرأ عشر دقائق بعد تنظيف أسناني» يحدث تقريباً من تلقاء نفسه.'),
'ls.7.d':        ('{בחר|בחרי} פעולה אחת {והצמד|והצמידי} אותה למשהו {שאתה|שאת} כבר עושה כל יום.',
                  'Pick one action and attach it to something you already do every day.',
                  'Choisis une action et accroche-la à un truc que tu fais déjà chaque jour.',
                  'Выбери одно действие и привяжи его к тому, что ты и так делаешь каждый день.',
                  '{اختر|اختاري} فعلاً واحداً {واربطه|واربطيه} بشيء {تفعله|تفعلينه} يومياً أصلاً.'),

'ls.8.t':        ('כשמשהו לא מצליח', 'When something does not work out', 'Quand ça ne marche pas', 'Когда что-то не получается', 'حين لا ينجح شيء'),
'ls.8.b': ('כישלון הוא מידע, לא פסק דין. השאלה היחידה ששווה לשאול היא "מה בדיוק לא עבד?" — כי לזה יש תשובה, ולשאלה "למה אני {כזה|כזאת}" אין.', 'Failing is information, not a verdict. The only question worth asking is "what exactly did not work?" — because that has an answer, and "why am I like this" does not.', "Échouer, c'est une info, pas un verdict. La seule question qui vaille : « qu'est-ce qui n'a pas marché, exactement ? » — parce qu'elle a une réponse, contrairement à « pourquoi je suis comme ça ».", 'Провал — это информация, а не приговор. Единственный стоящий вопрос: «что именно не сработало?» — на него есть ответ, а на «почему я такой» — нет.', 'الإخفاق معلومة لا حكم. السؤال الوحيد الذي يستحق أن يُطرح: «ما الذي لم ينجح بالضبط؟» — لأن له إجابة، بخلاف «لماذا أنا هكذا».'),
'ls.8.e': ('נכשלת במבחן. "אני {גרוע|גרועה} במתמטיקה" לא עוזר. "למדתי רק בערב שלפני ורק את הדף האחרון" — זה כבר משהו שאפשר לשנות.', 'You failed a test. "I am bad at maths" helps nobody. "I studied only the night before and only the last page" — that is something you can change.', "Tu as raté un contrôle. « Je suis nul{|le} en maths » n'aide pas. « J'ai révisé seulement la veille, et seulement la dernière page » — ça, tu peux le changer.", 'Ты завалил{|а} контрольную. «У меня плохо с математикой» никому не помогает. «Я готовил{ся|ась} только накануне и только по последней странице» — вот это можно изменить.', 'أخفقت في امتحان. «أنا سيئ في الرياضيات» لا يفيد. «ذاكرت في الليلة السابقة فقط والصفحة الأخيرة فقط» — هذا شيء يمكن تغييره.'),
'ls.8.d':        ('{חשוב|חשבי} על משהו שלא הצליח לך לאחרונה, {וכתוב|וכתבי} משפט אחד: מה {תעשה|תעשי} אחרת בפעם הבאה.',
                  'Think of something that recently did not work, and write one sentence: what you will do differently next time.',
                  'Pense à un truc récemment raté et écris une phrase : ce que tu feras autrement.',
                  'Вспомни то, что недавно не вышло, и напиши одно предложение: что сделаешь иначе.',
                  '{فكّر|فكّري} بشيء لم ينجح مؤخراً، {واكتب|واكتبي} جملة واحدة: ما الذي {ستفعله|ستفعلينه} بشكل مختلف.'),

# ---------- achievements ----------
'ls.9.t':        ('הרגע שבין מה שקרה לבין מה שאני עושה', 'The moment between what happens and what I do',
                  'Le moment entre ce qui arrive et ce que je fais', 'Момент между тем, что случилось, и тем, что я делаю',
                  'اللحظة بين ما يحدث وما أفعله'),
'ls.9.b': ('בין מה שקורה לך לבין מה {שאתה עושה|שאת עושה} יש רגע קטן. ריאקטיבי מדלג עליו ומגיב אוטומטית. פרואקטיבי משתמש בו כדי לבחור. את מה שקרה לא תמיד אפשר לשנות. את התגובה שלך כן.', 'Between what happens to you and what you do, there is a small moment. A reactive person skips it and acts on autopilot. A proactive person uses it to choose. You cannot always change what happened. Your response, you can.', "Entre ce qui t'arrive et ce que tu fais, il y a un petit moment. Le réactif le saute et répond en pilote automatique. Le proactif s'en sert pour choisir. Tu ne peux pas toujours changer ce qui est arrivé. Ta réponse, si.", 'Между тем, что с тобой происходит, и тем, что ты делаешь, есть маленький момент. Реактивный его пропускает и отвечает на автомате. Проактивный использует его, чтобы выбрать. Случившееся не всегда можно изменить. Свою реакцию — можно.', 'بين ما يحدث لك وما {تفعله|تفعلينه} لحظة صغيرة. صاحب ردّ الفعل يتخطّاها ويستجيب تلقائياً، والمبادر يستخدمها ليختار. لا يمكن دائماً تغيير ما حدث، لكن ردّك بيدك.'),
'ls.9.e': ('מישהו כתב עליך משהו מעליב בקבוצה. תגובה אוטומטית: לענות מיד בעצבים. בחירה: לעצור, לנשום, ולהחליט אם לענות, מתי ואיך.', 'Someone posts something insulting about you in the group chat. Autopilot: fire back angry, right away. Choice: stop, breathe, and decide whether to answer, when and how.', "Quelqu'un écrit un truc vexant sur toi dans le groupe. Pilote automatique : répondre tout de suite, énervé. Choix : s'arrêter, respirer, et décider si on répond, quand et comment.", 'Кто-то написал о тебе что-то обидное в общем чате. На автомате: сразу зло ответить. Выбор: остановиться, вдохнуть и решить, отвечать ли, когда и как.', 'كتب أحدهم عنك شيئاً مسيئاً في مجموعة الدردشة. الردّ التلقائي: الردّ فوراً بغضب. الاختيار: التوقّف، والتنفّس، ثم تقرير ما إذا كنت {ستردّ|ستردّين}، ومتى وكيف.'),
'ls.9.d': ('בפעם הבאה שמשהו מעצבן אותך, {עצור|עצרי} לשלוש נשימות {ושאל|ושאלי}: "מה אני {בוחר|בוחרת} לעשות עכשיו?"', 'Next time something annoys you, stop for three breaths and ask: "What do I choose to do now?"', "La prochaine fois que quelque chose t'agace, arrête-toi le temps de trois respirations et demande-toi : « Qu'est-ce que je choisis de faire maintenant ? »", 'В следующий раз, когда что-то разозлит, остановись на три вдоха и спроси себя: «Что я сейчас выберу?»', 'في المرة القادمة التي يزعجك فيها شيء، {توقّف|توقّفي} ثلاثة أنفاس {واسأل|واسألي}: "ماذا أختار أن أفعل الآن؟"'),
'ac.t':          ('הישגים', 'Achievements', 'Réussites', 'Достижения', 'الإنجازات'),
'ac.s': ('נפתחים תוך כדי, וכל אחד הוא חגיגה קטנה.', 'They unlock as you go, and each one is a small celebration.', 'Elles se débloquent au fil du temps, et chacune est une petite fête.', 'Открываются по ходу — и каждое — маленький праздник.', 'تُفتح أثناء تقدّمك، وكلٌّ منها احتفال صغير.'),
'ac.got':        ('נפתחו {n} מתוך {t}', '{n} of {t} unlocked', '{n} sur {t} débloquées', 'Открыто {n} из {t}', 'فُتح {n} من {t}'),
'ac.locked': ('בדרך', 'On the way', 'En route', 'Впереди', 'في الطريق'),
'ac.new':        ('הישג חדש: {x}', 'New achievement: {x}', 'Nouvelle réussite : {x}', 'Новое достижение: {x}', 'إنجاز جديد: {x}'),

'ac.1.t':        ('הצעד הראשון', 'First step', 'Premier pas', 'Первый шаг', 'الخطوة الأولى'),
'ac.1.d': ('סגרת משימה אחת', 'You finished a task', 'Tu as bouclé une tâche', 'Ты закрыл{|а} одну задачу', 'أنهيت مهمة واحدة'),
'ac.2.t':        ('שלושה ימים ברצף', 'Three days running', 'Trois jours d\'affilée', 'Три дня подряд', 'ثلاثة أيام متتالية'),
'ac.2.d': ('חזרת שלושה ימים ברצף', 'You came back three days in a row', 'Tu es revenu{|e} trois jours de suite', 'Ты возвращал{ся|ась} три дня подряд', 'عدت ثلاثة أيام متتالية'),
'ac.3.t':        ('מטרה ראשונה', 'First goal', 'Premier objectif', 'Первая цель', 'الهدف الأول'),
'ac.3.d': ('הגדרת מטרה משלך', 'You set a goal of your own', 'Tu as fixé ton propre objectif', 'Ты поставил{|а} свою цель', 'وضعت هدفاً خاصاً بك'),
'ac.4.t': ('יזמת משהו', 'You took initiative', "Tu as pris l'initiative", 'Ты проявил{|а} инициативу', 'بادرت بشيء'),
'ac.4.d': ('סגרת אתגר יומי', 'You completed a daily challenge', 'Tu as relevé un défi du jour', 'Ты закрыл{|а} вызов дня', 'أنهيت تحدي اليوم'),
'ac.5.t': ('תכננת מראש', 'You planned ahead', 'Tu as anticipé', 'Ты спланировал{|а} заранее', 'خطّطت مسبقاً'),
'ac.5.d': ('עמדת ביעד שבועי בטבלה', 'You hit a weekly target on the grid', 'Tu as atteint un objectif hebdo', 'Ты закрыл{|а} недельную цель', 'حققت هدفاً أسبوعياً في الجدول'),
'ac.6.t': ('חזרת!', 'You came back!', 'Tu es revenu{|e} !', 'Ты вернул{ся|ась}!', 'عدت!'),
'ac.6.d': ('חזרת והמשכת אחרי הפסקה ברצף', 'You came back and kept going after a break in the streak', 'Tu es revenu{|e} et tu as continué après une pause dans ta série', 'Ты вернул{ся|ась} и продолжил{|а} после перерыва в серии', 'عدت وأكملت بعد توقّف في السلسلة'),
'ac.7.t': ('סקרן{|ית}', 'Curious', '{Curieux|Curieuse}', 'Любознательн{ый|ая}', '{فضولي|فضولية}'),
'ac.7.d': ('קראת שלושה שיעורים', 'You read three lessons', 'Tu as lu trois leçons', 'Ты прочитал{|а} три урока', 'قرأت ثلاثة دروس'),
'ac.8.t': ('{מכיר|מכירה} את עצמך', 'You know yourself', 'Tu te connais', 'Знаешь себя', '{تعرف|تعرفين} نفسك'),
'ac.8.d': ('השלמת את השאלון', 'You completed the check-in', 'Tu as fait le point', 'Ты прош{ёл|ла} опрос', 'أكملت الاستبيان'),
'ac.9.t':        ('שבוע שלם', 'A full week', 'Une semaine entière', 'Целая неделя', 'أسبوع كامل'),
'ac.9.d':        ('שבעה ימים ברצף', 'Seven days in a row', 'Sept jours de suite', 'Семь дней подряд', 'سبعة أيام متتالية'),
'ac.10.t':       ('עשר משימות', 'Ten tasks', 'Dix tâches', 'Десять задач', 'عشر مهام'),
'ac.10.d': ('סגרת עשר משימות', 'You finished ten tasks', 'Tu as bouclé dix tâches', 'Ты закрыл{|а} десять задач', 'أنهيت عشر مهام'),
}
