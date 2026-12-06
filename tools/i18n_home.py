# -*- coding: utf-8 -*-
"""Landing rebuild, the reactive/proactive explainer, the new onboarding,
the dashboard, the goal ladder and the streak copy.
Order of tuple values: he, en, fr, ru, ar
"""

HOME = {

# ================= LANDING: hero =================
# The first screen is the one word, two questions, the answer, and the button.
# The questions are not a form - there is nothing to press on them. They are
# asked in the second person plural, the way you would ask a room.
# The quote and the definition used to sit here; they are now in the "so what
# is it, actually?" section, where someone who scrolled for an explanation is.
# The sentence carries two nested quoted phrases, and a straight " is
# direction-neutral in RTL, so it is split around <q> elements and the browser
# supplies typographic quotes per language.
'n.hero.q1':     ('ההבדל בין הצלחה לכישלון הוא המרחק בין ',
                  'The difference between success and failure is the distance between ',
                  'La différence entre réussir et échouer, c\'est la distance entre ',
                  'Разница между успехом и провалом — это расстояние между ',
                  'الفرق بين النجاح والفشل هو المسافة بين '),
'n.hero.q2':     ('מישהו צריך לעשות את זה', 'somebody should do this', 'quelqu\'un devrait le faire', 'кто-то должен это сделать', 'يجب على أحدهم أن يفعل هذا'),
'n.hero.q3':     (' לבין ', ' and ', ' et ', ' и ', ' و'),
'n.hero.q4': ('אני עושה את זה', "I'm doing this", 'je le fais', 'я это делаю', 'أنا أفعل هذا'),
'n.hero.q5':     ('.', '.', '.', '.', '.'),
'n.hero.lead': ('הזמן שלך להתחיל.', 'Your time to start.', "C'est le moment de te lancer.", 'Пора начинать.', 'حان وقتك {لتبدأ|لتبدئي}.'),
'n.hero.sub2': ('כמה דקות ביום. צעד אחד קרוב יותר למי שרוצים להיות באמת.', 'A few minutes a day. One step closer to who you truly want to be.', 'Quelques minutes par jour. Un pas de plus vers la personne que tu veux vraiment être.', 'Несколько минут в день. На шаг ближе к тому, кем хочется быть на самом деле.', 'دقائق قليلة في اليوم. خطوة أقرب إلى من {تريد|تريدين} أن {تكون|تكوني} حقاً.'),
'n.hero.who':    ('למבוגרים, לנוער ולילדים.', 'For adults, teens and children.', 'Pour les adultes, les ados et les enfants.', 'Для взрослых, подростков и детей.', 'للكبار والمراهقين والأطفال.'),
'n.hero.s1': ('דקה של שאלות — לדעת איפה עומדים', 'A minute of questions: see where you stand', 'Une minute de questions pour faire le point', 'Минута вопросов — понять, где ты сейчас', 'دقيقة من الأسئلة: {لتعرف|لتعرفي} أين {تقف|تقفين}'),
'n.hero.s2':     ('בוחרים מטרה אחת', 'Pick one goal', 'Choisir un objectif', 'Выбрать одну цель',
                   'اختيار هدف واحد'),
'n.hero.s3': ('כל יום — צעד אחד קטן', 'Every day: one small step', 'Chaque jour\xa0: un petit pas', 'Каждый день — один маленький шаг', 'كل يوم: خطوة صغيرة واحدة'),
'n.hero.go': ('מתחילים — דקה אחת', 'Start — one minute', 'Commencer — une minute', 'Начать — одна минута', '{ابدأ|ابدئي} — دقيقة واحدة'),
'n.hero.cta': ('{בוא|בואי} נתחיל', "Let's start", 'On commence', 'Начнём', 'لنبدأ'),
'n.hero.note':   ('בלי הרשמה · בלי מייל · הכל נשמר אצלך במכשיר',
                  'No sign-up · No email · Everything stays on your device',
                  'Sans inscription · Sans e-mail · Tout reste sur ton appareil',
                  'Без регистрации · Без почты · Всё остаётся на твоём устройстве',
                  'بلا تسجيل · بلا بريد · كل شيء يبقى على جهازك'),

# ================= LANDING: the one-line definition =================
'n.def.t': ('אז מה זה בעצם?', 'So what is it, actually?', "Concrètement, c'est quoi\xa0?", 'Так что это, если по-простому?', 'إذاً، ما هي المبادرة بالضبط؟'),
'n.def.b': ('פרואקטיביות זה לשים לב מה אפשר לעשות — ולעשות את זה, ביוזמה שלך.', 'Being proactive means noticing what you can do — and doing it, on your own initiative.', "Être proactif, c'est voir ce que tu peux faire — et le faire, de ta propre initiative.", 'Проактивность — это заметить, что ты можешь сделать, — и сделать это по своей инициативе.', 'المبادرة أن {تلاحظ|تلاحظي} ما يمكنك فعله — {وتفعله|وتفعليه} من تلقاء نفسك.'),
'n.def.re':      ('ריאקטיבי', 'Reactive', 'Réactif', 'Реактивно', 'ردّ فعل'),
'n.def.pro':     ('פרואקטיבי', 'Proactive', 'Proactif', 'Проактивно', 'مبادرة'),

# ---- eight real teen scenarios ----
'n.sc.1.t':      ('דדליין בעוד שבוע', 'A deadline in a week', 'Une échéance dans une semaine', 'Дедлайн через неделю', 'موعد نهائي بعد أسبوع'),
'n.sc.1.r': ('"יש עוד המון זמן."', '"There\'s loads of time."', "«\xa0J'ai plein de temps.\xa0»", '«Времени ещё полно».', '«ما زال هناك وقت طويل.»'),
'n.sc.1.p': ('"20 דקות היום, ואין לחץ בסוף."', '"20 minutes today, and no last-minute panic."', "«\xa020 minutes aujourd'hui, et pas de panique la veille.\xa0»", '«Сегодня 20 минут — и в конце никакой паники».', '«20 دقيقة اليوم، ولن أتوتّر في اللحظة الأخيرة.»'),

'n.sc.2.t': ('אימון', 'Training', 'Entraînement', 'Тренировка', 'الرياضة'),
'n.sc.2.r': ('"אלך כשיהיה לי חשק."', '"I\'ll go when I feel like it."', "«\xa0J'irai quand j'en aurai envie.\xa0»", '«Пойду, когда захочется».', '«سأذهب حين أرغب.»'),
'n.sc.2.p': ('"שלישי וחמישי בשש. זה כבר סגור."', '"Tuesday and Thursday at six. Already decided."', "«\xa0Mardi et jeudi à six heures. C'est décidé.\xa0»", '«Вторник и четверг в шесть. Уже решено».', '«الثلاثاء والخميس في السادسة. الأمر محسوم.»'),





'n.sc.7.t':      ('לדבר עם מישהו', 'Talking to someone', 'Parler à quelqu\'un', 'Поговорить с кем-то', 'التحدّث مع أحد'),
'n.sc.7.r': ('"אולי הוא יכתוב לי ראשון."', '"Maybe they will message me first."', "«\xa0Peut-être qu'il m'écrira en premier.\xa0»", '«Может, он напишет первым».', '«ربما يراسلني هو أولاً.»'),
'n.sc.7.p': ('"כותבים ושולחים עכשיו."', '"I\'ll write it and send it now."', "«\xa0Je l'écris et je l'envoie tout de suite.\xa0»", '«Пишу сообщение и сразу отправляю».', '«أكتب الرسالة الآن وأرسلها.»'),

'n.sc.8.t':      ('מטרה אישית', 'A personal goal', 'Un objectif perso', 'Личная цель', 'هدف شخصي'),
'n.sc.8.r': ('"יום אחד זה יקרה."', '"One day it will happen."', '«\xa0Un jour ça arrivera.\xa0»', '«Однажды это случится».', '«يوماً ما سيحدث.»'),
'n.sc.8.p': ('"כתבתי אותה, שמתי תאריך, התחלתי."', '"Wrote it down, set a date, started."', '«\xa0Noté, daté, commencé.\xa0»', '«Записал{|а}, поставил{|а} дату, начал{|а}».', '«كتبته، حدّدت تاريخاً، وبدأت.»'),

'n.def.close': ('מספיק להזיז תחום אחד, ומשם זה מתפשט.', 'Change one area, and it spreads from there.', 'Fais bouger un domaine, et le reste suivra.', 'Достаточно сдвинуть одну сферу — дальше это перекинется на остальные.', 'يكفي أن {تحرّك|تحرّكي} مجالاً واحداً — ومنه ينتشر الأثر.'),

# ================= LANDING: how it works =================


'n.fin.t': ('אז מה הצעד הראשון שלך?', "So what's your first step?", 'Alors, quel sera ton premier pas\xa0?', 'Так какой твой первый шаг?', 'إذاً ما خطوتك الأولى؟'),
'n.fin.sub': ('דקה אחת, וברור איפה הדברים עומדים.', 'One minute, and you know where you stand.', 'Une minute, et tu sais où tu en es.', 'Одна минута — и ты поймёшь, где ты сейчас.', 'دقيقة واحدة، {وتعرف|وتعرفين} أين {تقف|تقفين}.'),

# ================= ONBOARDING =================
'n.o.1.t':       ('{ברוך הבא|ברוכה הבאה}. מכאן מתחילים.', 'Welcome. This is where it starts.', 'Bienvenue. C\'est ici que ça commence.', 'Добро пожаловать. Отсюда всё начинается.', '{أهلاً بك|أهلاً بكِ}. من هنا نبدأ.'),
'n.o.1.s': ('שלושים שניות של הסבר, ואז מתחילים.', 'Thirty seconds of explanation, then we start.', "Trente secondes d'explications, et c'est parti.", 'Тридцать секунд объяснений — и начинаем.', 'ثلاثون ثانية من الشرح، ثم نبدأ.'),
'n.o.1.p1': ('נבדוק איך הדברים מתנהלים אצלך היום — 12 שאלות קצרות.', 'First we look at how you handle things now: 12 short questions.', "D'abord, on regarde comment tu t'y prends aujourd'hui\xa0: 12 questions courtes.", 'Посмотрим, как ты справляешься сейчас — 12 коротких вопросов.', 'سنرى كيف {تتصرّف|تتصرّفين} اليوم — 12 سؤالاً قصيراً.'),
'n.o.1.p2': ('{תקבל|תקבלי} תמונת מצב אישית, ברורה ומעודדת.', "You'll get a personal snapshot, clear and encouraging.", 'Tu reçois un portrait personnalisé, clair et encourageant.', 'Получишь личную картину — ясную и ободряющую.', '{ستحصل|ستحصلين} على لمحة عنك، واضحة ومشجّعة.'),
'n.o.1.p3': ('ואז נתחיל בצעד אחד קטן. באמת אחד.', 'Then we start with one small step. Just one.', 'Ensuite, on commence par un petit pas. Un seul.', 'А потом начнём с одного маленького шага. Правда одного.', 'ثم نبدأ بخطوة صغيرة واحدة. واحدة فعلاً.'),
'n.o.1.go': ('יוצאים לדרך', "Let's go", "C'est parti", 'Поехали', 'لننطلق'),

'n.o.2.t': ('קצת עליך', 'A bit about you', 'Faisons connaissance', 'Немного о тебе', 'لنتعارف'),
'n.o.2.s': ('רק מה שבאמת עוזר להתאים לך את התוכן. אין הרשמה ואין מייל.', 'Only what helps us tailor the app to you. No sign-up, no email.', "Juste ce qu'il faut pour adapter l'appli à toi. Pas d'inscription, pas d'e-mail.", 'Только то, что поможет подстроить приложение под тебя. Без регистрации и почты.', 'فقط ما يساعد فعلاً على التخصيص. بلا تسجيل ولا بريد.'),
'n.o.2.name': ('איך לקרוא לך?', 'What should we call you?', "On t'appelle comment\xa0?", 'Как к тебе обращаться?', 'بماذا نناديك؟'),
'n.o.2.nameph':  ('שם או כינוי (לא חובה)', 'Name or nickname (optional)', 'Prénom ou surnom (facultatif)', 'Имя или ник (необязательно)', 'اسم أو لقب (اختياري)'),
'n.o.2.age': ('{בן|בת} כמה {אתה|את}?', 'How old are you?', 'Tu as quel âge\xa0?', 'Сколько тебе лет?', 'كم عمرك؟'),
'n.o.2.color': ('איזה צבע מתאים לך?', 'Which color suits you?', 'Quelle couleur te plaît\xa0?', 'Какой цвет тебе подходит?', 'أي لون يناسبك؟'),
'n.o.2.colorn': ('אפשר להחליף בכל רגע למעלה.', 'You can switch it any time up top.', "Tu peux en changer à tout moment, en haut de l'écran.", 'Можно поменять в любой момент наверху.', 'يمكنك تغييره في أي وقت من الأعلى.'),
'n.o.2.privacy': ('לא מבקשים מייל, טלפון או כתובת. הכל נשמר במכשיר שלך בלבד.', "We don't ask for email, phone or address. Everything stays in your browser only.", 'On ne demande ni e-mail, ni téléphone, ni adresse. Tout reste dans ton navigateur.', 'Мы не просим почту, телефон или адрес. Всё хранится только в твоём браузере.', 'لا نطلب بريداً ولا هاتفاً ولا عنواناً. كل شيء يبقى في متصفحك فقط.'),

'n.o.3.t': ('מה {אתה רוצה|את רוצה} לקדם?', 'What would you like to work on?', "Qu'est-ce que tu veux faire avancer\xa0?", 'В чём хочешь продвинуться?', 'في أي مجال {تريد|تريدين} أن {تتقدّم|تتقدّمي}؟'),
'n.o.3.s': ('{בחר|בחרי} כמה {שתרצה|שתרצי}. אפשר לשנות אחר כך.', 'Pick as many as you like. You can change this later.', 'Choisis-en autant que tu veux. Tu pourras changer plus tard.', 'Выбери сколько хочешь. Потом можно изменить.', '{اختر|اختاري} ما {تشاء|تشائين}. يمكنك التغيير لاحقاً.'),
'n.o.3.time': ('כמה זמן ריאלי יש לך ביום?', 'How much time do you realistically have a day?', 'Honnêtement, combien de temps as-tu par jour\xa0?', 'Сколько времени у тебя реально есть в день?', 'كم من الوقت لديك فعلياً كل يوم؟'),

'n.o.5.t':       ('היעד הראשון שלך', 'Your first target', 'Ton premier objectif', 'Твоя первая цель', 'هدفك الأول'),
'n.o.5.s': ('{בחר|בחרי} תחום, {ענה|עני} על שלוש שאלות, {וקבל|וקבלי} יעד שנובע ממה שאמרת.', 'Pick an area, answer three questions, and get a target that follows from what you said.', 'Choisis un domaine, réponds à trois questions\xa0: ton objectif découlera de tes réponses.', 'Выбери область, ответь на три вопроса — и получи цель, которая следует из твоих ответов.', '{اختر|اختاري} مجالاً، {أجب|أجيبي} على ثلاثة أسئلة، {واحصل|واحصلي} على هدف ينبع ممّا قلته.'),
'n.o.5.ph': ('למשל: להשתפר בכדורסל', 'e.g. get better at basketball', 'ex.\xa0: progresser au basket', 'например: лучше играть в баскетбол', 'مثلاً: التحسّن في كرة السلة'),
'n.o.5.skip':    ('נמשיך, ונחזור לזה אחר כך',
                  'Carry on — we can come back to it',
                  'On continue — on y reviendra',
                  'Дальше — вернёмся к этому позже',
                  'لنكمل — ونعود إليه لاحقاً'),

'n.o.6.t': ('רוצה גם תוכנית לגוף?', 'Want a body plan too?', 'Tu veux aussi un programme pour ton corps\xa0?', 'Хочешь ещё план для тела?', '{تريد|تريدين} خطة للجسم أيضاً؟'),
'n.o.6.s': ('לא חובה. אפשר לדלג ולהגדיר את זה אחר כך בלשונית "גוף".', 'Optional. You can skip and set it later in the Body tab.', "Facultatif. Tu peux passer et y revenir plus tard dans l'onglet Corps.", 'Необязательно. Можно пропустить и настроить позже во вкладке «Тело».', 'اختياري. يمكنك التخطي وضبطها لاحقاً في تبويب الجسم.'),
'n.o.6.skip': ('לדלג', 'Skip', 'Passer', 'Пропустить', 'تخطّي'),
'n.o.6.finish': ('סיימנו — נכנסים', "Done — let's go in", 'Terminé — on y va', 'Готово — заходим', 'انتهينا — لندخل'),

# ================= NAV =================
'n.tab.home':    ('היום', 'Today', 'Aujourd\'hui', 'Сегодня', 'اليوم'),
'n.tab.trk': ('טבלאות', 'Trackers', 'Tableaux', 'Таблицы', 'الجداول'),
'n.tab.tasks':   ('משימות', 'Tasks', 'Tâches', 'Задачи', 'المهام'),
'n.tab.prog':    ('התקדמות', 'Progress', 'Progrès', 'Прогресс', 'التقدّم'),
'n.tab.learn': ('ללמוד', 'Learn', 'Apprendre', 'Обучение', 'تعلّم'),
'n.nav.label':   ('ניווט ראשי', 'Main navigation', 'Navigation principale', 'Основная навигация', 'التنقل الرئيسي'),

# ================= DASHBOARD =================
'd.hi':          ('שלום, {name}', 'Hello, {name}', 'Bonjour, {name}', 'Здравствуй, {name}', 'مرحباً، {name}'),
'd.progress':    ('ההתקדמות שלי', 'My progress', 'Mes progrès', 'Мой прогресс', 'تقدّمي'),
'd.streak':      ('רצף', 'Streak', 'Série', 'Серия', 'سلسلة'),
'd.goals':       ('מטרות פעילות', 'Active goals', 'Objectifs actifs', 'Активные цели', 'أهداف نشطة'),
'ho.btn':  ('לסדר את המסך לפי מה שחשוב לי', 'Arrange my screen by what matters to me', 'Organiser mon écran selon mes priorités', 'Расставить экран по моим приоритетам', 'ترتيب شاشتي حسب أولوياتي'),
'ho.t':    ('המסך שלי, לפי הסדר שלי', 'My screen, in my order', 'Mon écran, dans mon ordre', 'Мой экран, в моём порядке', 'شاشتي، بترتيبي'),
'ho.s': ('מה הכי חשוב לך? מזיזים למעלה או למטה, והמסך מסתדר בהתאם.', 'What matters most to you? Move things up or down, and the screen follows.', "Qu'est-ce qui compte le plus pour toi\xa0? Déplace les éléments vers le haut ou vers le bas\xa0: l'écran suit.", 'Что для тебя важнее всего? Перемещай вверх или вниз, и экран подстроится.', 'ما الأهم بالنسبة لك؟ {حرّك|حرّكي} العناصر للأعلى أو للأسفل، وستترتّب الشاشة وفقاً لذلك.'),
'ho.up': ('למעלה', 'Up', 'Vers le haut', 'Вверх', 'لأعلى'),
'ho.down': ('למטה', 'Down', 'Vers le bas', 'Вниз', 'لأسفل'),
'ho.reset': ('הסדר המומלץ', 'Suggested order', "Revenir à l'ordre conseillé", 'Рекомендуемый порядок', 'الترتيب المقترح'),
't3.t':          ('היום שלי', 'My day', 'Ma journée', 'Мой день', 'يومي'),
't3.s': ('מה {אתה בוחר|את בוחרת} להיום? אחד מספיק כדי להתחיל.', 'What do you choose for today? One is enough to start.', "Que choisis-tu pour aujourd'hui\xa0? Une seule tâche suffit pour commencer.", 'Что ты выбираешь на сегодня? Для начала хватит одного.', 'ماذا {تختار|تختارين} لليوم؟ واحد يكفي للبدء.'),
't3.tab.today':  ('להיום', 'Today', 'Aujourd\'hui', 'Сегодня', 'لليوم'),
't3.empty': ('עוד לא בחרת מה לעשות היום.', 'Nothing chosen for today yet.', "Rien n'est encore choisi pour aujourd'hui.", 'На сегодня пока ничего не выбрано.', 'لم {تختر|تختاري} شيئاً لليوم بعد.'),
't3.gopick': ('לבחור עכשיו', 'Choose now', 'Choisir maintenant', 'Выбрать сейчас', '{اختر|اختاري} الآن'),
't3.added': ('נוסף להיום ✓', 'Added to today ✓', 'Ajouté à ta journée ✓', 'Добавлено на сегодня ✓', 'أُضيف لليوم ✓'),
't3.fromgoals':  ('לבחור גם מהמטרות שלי', 'Also choose from my goals', 'Choisir aussi parmi mes objectifs', 'Выбрать и из моих целей', 'الاختيار من أهدافي أيضاً'),
't3.todo.h': ('רשימה קצרה של מה שעושים היום: כותבים, עושים ומסמנים. ככה לא שוכחים, ורואים שמתקדמים.', 'A short list of what you do today: write it, do it, check it off ✓. That way nothing slips, and you can see your progress.', "Une courte liste pour ta journée\xa0: tu notes, tu fais, tu coches ✓. Rien ne t'échappe, et tu vois tes progrès.", 'Короткий список дел на сегодня: пишешь, делаешь, отмечаешь ✓. Так ничего не забывается, и видно, что ты движешься.', 'قائمة قصيرة بما {تفعله|تفعلينه} اليوم: {تكتب|تكتبين}، {تفعل|تفعلين}، {وتضع|وتضعين} علامة. هكذا لا يُنسى شيء، {وترى|وترين} أنك {تتقدّم|تتقدّمين}.'),
't3.goal.h': ('מטרה היא יעד שחשוב לך לאורך זמן. כל צעד קטן בדרך נחשב.', 'A goal is a target that matters to you over time. Every small step on the way counts.', "Un objectif, c'est un cap qui te tient à cœur, dans la durée. Chaque petit pas vers lui compte.", 'Цель — это ориентир, важный для тебя надолго. Каждый маленький шаг на пути важен.', 'الهدف غاية تهمّك على المدى الطويل. كل خطوة صغيرة في الطريق تُحسب.'),
'ws.t': ('איך השבוע הולך', 'How the week is going', 'Où en est ta semaine', 'Как идёт неделя', 'كيف يسير الأسبوع'),
'ws.start': ('השבוע רק מתחיל. הסימון הראשון הוא התחלה טובה.', 'The week is just starting. The first check mark is a good start.', "La semaine commence à peine. Une première coche, et c'est parti.", 'Неделя только началась. Первая отметка — хорошее начало.', 'الأسبوع بدأ للتوّ. العلامة الأولى بداية جيدة.'),
'ws.all': ('כל היעדים של השבוע הושגו. שבוע מדהים!', "All this week's targets reached. An amazing week!", 'Tous les objectifs de la semaine sont atteints. Quelle semaine\xa0!', 'Все цели недели достигнуты. Потрясающая неделя!', 'تحقّقت كل أهداف الأسبوع. أسبوع رائع!'),
'ws.met': ('יעד הושג: {list}. כל הכבוד!', 'Target reached: {list}. Well done!', 'Objectif atteint\xa0: {list}. Bravo\xa0!', 'Цель достигнута: {list}. Молодец!', 'تحقّق الهدف: {list}. أحسنت!'),
'ws.marks': ('סימונים השבוע: {n}. כל אחד מהם הוא צעד אמיתי.', 'Check marks this week: {n}. Each one is a real step.', '{n} coches cette semaine. Chacune est un vrai pas.', 'Отметок за неделю: {n}. Каждая — настоящий шаг.', 'علامات هذا الأسبوع: {n}. كل واحدة خطوة حقيقية.'),
'ws.close': ('{m}: עוד {k} ליעד. כמעט שם!', '{m}: {k} more to the target. Almost there!', "{m}\xa0: encore {k} avant l'objectif. Tu y es presque\xa0!", '{m}: до цели осталось {k}. Почти получилось!', '{m}: بقي {k} للوصول إلى الهدف. اقتربت!'),
'ws.best': ('היום הכי טוב שלך: {d}, עם {n} סימונים.', 'Your strongest day: {d}, with {n} check marks.', 'Ta meilleure journée\xa0: {d}, avec {n} coches.', 'Твой самый сильный день: {d}, отметок: {n}.', 'أفضل أيامك: {d}، بـ{n} علامات.'),
'ws.today': ('היום כבר סימנת {n}. יופי!', 'You have already checked off {n} today. Nice!', "Déjà {n} coche(s) aujourd'hui. Super\xa0!", 'Сегодня уже отмечено: {n}. Отлично!', 'اليوم {وضعت|وضعتِ} {n} علامات بالفعل. رائع!'),
'ws.today0': ('היום עוד פתוח. גם סימון אחד הוא התקדמות.', 'Today is still open. Even one check mark is progress.', "La journée n'est pas finie. Même une coche, c'est un progrès.", 'День ещё не закончился. Даже одна отметка — это шаг вперёд.', 'لم ينتهِ اليوم بعد. حتى علامة واحدة تُعدّ تقدّماً.'),
't3.addgoals': ('להוסיף מהמטרות והרעיונות שלי', 'Add from my goals and ideas', 'Ajouter depuis mes objectifs ou des idées', 'Добавить из целей и идей', 'إضافة من أهدافي ومن الأفكار'),
't3.moreideas':  ('עוד רעיונות', 'More ideas', 'Plus d\'idées', 'Ещё идеи', 'أفكار أخرى'),
't3.pick.goals': ('המטרות שלי', 'My goals', 'Mes objectifs', 'Мои цели', 'أهدافي'),
't3.pick.sug':   ('מטרות שאולי יתאימו לך', 'Goals that may suit you', 'Des objectifs qui pourraient te convenir', 'Цели, которые могут тебе подойти', 'أهداف قد تناسبك'),
't3.other.ph':   ('משהו אחר, במילים שלך', 'Something else, in your own words', 'Autre chose, avec tes mots', 'Что-то другое, своими словами', 'شيء آخر، بكلماتك'),
't3.chosen': ('בחרתי להיום', 'Chosen for today', "Choisi pour aujourd'hui", 'Выбрано на сегодня', 'مُختار لليوم'),
't3.pickmore': ('לבחור עוד להיום', 'Choose more for today', "Choisir d'autres tâches pour aujourd'hui", 'Выбрать ещё на сегодня', 'اختيار المزيد لليوم'),
't3.full': ('עד 5 דברים ביום. אחד מספיק.', 'Up to 5 things a day. One is enough.', "Jusqu'à 5 tâches par jour. Une suffit.", 'До 5 дел в день. Хватит и одного.', 'حتى 5 أشياء في اليوم. واحد يكفي.'),
't3.forgoals':   ('בשביל המטרות', 'For my goals', 'Pour mes objectifs', 'Для моих целей', 'من أجل أهدافي'),
't3.more': ('עוד דברים חשובים', 'Other things that matter', 'Autres priorités', 'Другие важные дела', 'أشياء مهمة أخرى'),
't3.nogoal':     ('להוסיף מטרה', 'Add a goal', 'Ajouter un objectif', 'Добавить цель', 'إضافة هدف'),
't3.ph': ('דבר {n} לעשות היום', 'Something to do today {n}', "À faire aujourd'hui {n}", 'Дело на сегодня {n}', 'شيء لأفعله اليوم {n}'),
't3.mark': ('לסמן כבוצע', 'Mark as done', 'Marquer comme fait', 'Отметить как сделанное', 'تحديد كمُنجَز'),
't3.all': ('כל מה שבחרת להיום בוצע. יום פרואקטיבי!', 'Everything you chose for today is done. A proactive day!', 'Tout ce que tu avais choisi est fait. Une vraie journée proactive\xa0!', 'Всё, что ты выбрал{|а} на сегодня, сделано. Проактивный день!', 'كل ما {اخترته|اخترتِه} لليوم أُنجز. يوم مبادر!'),
'ev.t': ('איך היה היום?', 'How was today?', "Comment s'est passée ta journée\xa0?", 'Как прошёл день?', 'كيف كان اليوم؟'),
'ev.s': ('רגע קטן לעצור, לפני שהיום נגמר.', 'A small moment to pause before the day ends.', "Un petit temps d'arrêt avant de clore la journée.", 'Короткая пауза, пока день не закончился.', 'لحظة صغيرة للتوقّف قبل أن ينتهي اليوم.'),
'ev.f.energy': ('{מלא|מלאה} אנרגיה', 'Energized', "Plein{|e} d'énergie", 'Пол{он|на} сил', '{مليء|مليئة} بالطاقة'),
'ev.f.calm': ('{רגוע|רגועה}', 'Calm', 'Serein{|e}', 'Спокойно', '{هادئ|هادئة}'),
'ev.f.proud': ('גאה בעצמי', 'Proud of myself', 'Fi{er|ère} de moi', 'Горжусь собой', '{فخور|فخورة} بنفسي'),
'ev.f.tired': ('{צריך|צריכה} מנוחה', 'Need a rest', 'Besoin de repos', 'Нужен отдых', 'بحاجة لراحة'),
'ev.q': ('מה למדת על עצמך היום?', 'What did you learn about yourself today?', "Qu'as-tu appris sur toi aujourd'hui\xa0?", 'Что ты узнал{|а} о себе сегодня?', 'ماذا {تعلّمت|تعلّمتِ} عن نفسك اليوم؟'),
'ev.ph':         ('משפט אחד, אם בא לך', 'One line, if you like', 'Une phrase, si tu veux', 'Одна фраза, если хочешь', 'جملة واحدة إن {شئت|شئتِ}'),
'ev.thanks': ('נשמר. תודה שעצרת לרגע.', 'Saved. Thanks for pausing.', "Enregistré. Merci d'avoir pris ce temps.", 'Сохранено. Спасибо за паузу.', 'تم الحفظ. شكراً لأنك {توقّفت|توقّفتِ}.'),
'ev.week':       ('השבוע מסתיים — זה הזמן לסיכום קצר.', 'The week is ending — time for a short reflection.',
                  'La semaine se termine — c\'est le moment d\'un petit bilan.', 'Неделя заканчивается — время для короткого итога.',
                  'الأسبوع ينتهي — حان وقت مراجعة قصيرة.'),
'ev.week.go': ('לסיכום השבוע', 'Go to weekly reflection', 'Faire le bilan', 'К итогу недели', 'إلى مراجعة الأسبوع'),
'wr.t': ('סיכום השבוע', 'Weekly reflection', 'Le bilan de la semaine', 'Итог недели', 'مراجعة الأسبوع'),
'wr.q1': ('מה עבד השבוע?', 'What worked this week?', "Qu'est-ce qui a marché cette semaine\xa0?", 'Что сработало на этой неделе?', 'ما الذي نجح هذا الأسبوع؟'),
'wr.ph1': ('גם דבר קטן נחשב', 'Small things count too', 'Les petites victoires comptent aussi', 'Мелочи тоже считаются', 'النجاحات الصغيرة لها قيمتها أيضاً'),
'wr.q2': ('מה {תשנה|תשני} בשבוע הבא?', 'What will you change next week?', 'Que vas-tu changer la semaine prochaine\xa0?', 'Что изменишь на следующей неделе?', 'ماذا {ستغيّر|ستغيّرين} الأسبوع القادم؟'),
'wr.ph2': ('דבר אחד מספיק', 'One thing is enough', 'Un seul changement suffit', 'Достаточно одного', 'شيء واحد يكفي'),
'wr.saved': ('סיכום השבוע נשמר. יפה שעצרת להסתכל.', 'Weekly reflection saved. Nice work taking time to look back.', "Bilan enregistré. Bravo d'avoir pris le temps de regarder en arrière.", 'Итог недели сохранён. Здорово, что ты наш{ёл|ла} время оглянуться назад.', 'حُفظت مراجعة الأسبوع. جميل أنك {توقّفت|توقّفتِ} لتتأمّل أسبوعك.'),
'wr.past':       ('סיכומים קודמים', 'Earlier reflections', 'Bilans précédents', 'Прошлые итоги', 'مراجعات سابقة'),
'wr.of':         ('השבוע של {d}', 'Week of {d}', 'Semaine du {d}', 'Неделя с {d}', 'أسبوع {d}'),
'gnd.s': ('כדי שהאפליקציה תדבר אליך כמו שצריך — בלי "מתחיל/ה".', 'So the app talks to you the right way.', "Pour que l'appli s'adresse à toi comme il faut.", 'Чтобы приложение обращалось к тебе правильно.', 'ليخاطبك التطبيق بالشكل الصحيح.'),
'sh.btn':        ('שיתוף השבוע', 'Share my week', 'Partager ma semaine', 'Поделиться неделей', 'مشاركة أسبوعي'),
'sh.title':      ('השבוע שלי', 'My week', 'Ma semaine', 'Моя неделя', 'أسبوعي'),
'sh.done': ('דברים חשובים שעשיתי', 'important things done', 'tâches importantes accomplies', 'важных дел сделано', 'أشياء مهمة أنجزتها'),
'sh.steps':      ('צעדים לעבר המטרות', 'steps toward my goals', 'pas vers mes objectifs', 'шагов к целям', 'خطوات نحو أهدافي'),
'sh.text':       ('השבוע שלי ב-Proacty', 'My week on Proacty', 'Ma semaine sur Proacty', 'Моя неделя в Proacty', 'أسبوعي في Proacty'),
'sh.saved':      ('התמונה נשמרה. אפשר לשתף אותה מהגלריה.', 'Image saved. You can share it from your gallery.',
                  'Image enregistrée. Tu peux la partager depuis ta galerie.', 'Картинка сохранена. Можно поделиться из галереи.',
                  'تم حفظ الصورة. يمكنك مشاركتها من المعرض.'),
'wk3.t':         ('השבוע שלי', 'My week', 'Ma semaine', 'Моя неделя', 'أسبوعي'),
'wk3.none': ('כאן ייבנה השבוע שלך, יום אחרי יום, מתוך "היום שלי" בעמוד הבית.', 'Your week builds up here, day by day, from "My day" on Home.', "Ta semaine se construit ici, jour après jour, à partir de «\xa0Ma journée\xa0» sur l'Accueil.", 'Здесь день за днём соберётся твоя неделя — из «Моего дня» на главной.', 'هنا يُبنى أسبوعك يوماً بعد يوم، من "يومي" في الصفحة الرئيسية.'),
'wk3.fix': ('לדייק את המטרה', 'Sharpen the goal', "Préciser l'objectif", 'Уточнить цель', 'ضبط الهدف'),
'wk3.idea': ('"{x}" חוזר אצלך שוב ושוב. אולי זו מטרה?', '"{x}" keeps coming back. Maybe it\'s a goal?', "«\xa0{x}\xa0» revient sans cesse. Et si c'était un objectif\xa0?", '«{x}» повторяется снова и снова. Может, это цель?', '"{x}" يتكرّر لديك مراراً. ربما هو هدف؟'),
'wk.this':       ('השבוע', 'This week', 'Cette semaine', 'Эта неделя', 'هذا الأسبوع'),
'wk.prev':       ('השבוע הקודם', 'Previous week', 'Semaine précédente', 'Прошлая неделя', 'الأسبوع السابق'),
'wk.next':       ('השבוע הבא', 'Next week', 'Semaine suivante', 'Следующая неделя', 'الأسبوع التالي'),
'wk.active':     ('ימים פעילים', 'active days', 'jours actifs', 'активных дней', 'أيام نشطة'),
'wk.feel':       ('איך הרגשתי', 'How I felt', 'Comment je me sentais', 'Как я себя чувствовал{|а}', 'كيف شعرتُ'),
'wk.tap': ('{לחץ|לחצי} על יום כדי לראות מה היה בו.', 'Tap a day to see what happened.', 'Appuie sur un jour pour en voir le détail.', 'Нажми на день, чтобы увидеть, что в нём было.', '{اضغط|اضغطي} على يوم {لترى|لتري} ما كان فيه.'),
'wk.d.today': ('היום עוד פתוח. כל צעד קטן נכנס לכאן.', 'Today is still open. Every small step lands here.', "La journée n'est pas finie. Chaque petit pas viendra s'inscrire ici.", 'День ещё не закончился. Каждый маленький шаг появится здесь.', 'لم ينتهِ اليوم بعد. كل خطوة صغيرة ستظهر هنا.'),
'wk.d.rest': ('יום של מנוחה. גם זה חלק מהדרך.', "A day of rest. That's part of the journey too.", 'Un jour de repos. Ça fait aussi partie du chemin.', 'День отдыха. Это тоже часть пути.', 'يوم راحة. هذا أيضاً جزء من الطريق.'),
'wk3.mk':        ('להפוך למטרה', 'Make it a goal', 'En faire un objectif', 'Сделать целью', 'اجعله هدفاً'),
'mg.t':          ('המטרה שלי', 'My goal', 'Mon objectif', 'Моя цель', 'هدفي'),
'mg.s':          ('בחר{|י} תחום, או {כתוב|כתבי} מטרה במילים שלך.',
                  'Pick an area, or write a goal in your own words.',
                  'Choisis un domaine, ou écris un objectif avec tes mots.',
                  'Выбери область или напиши цель своими словами.',
                  '{اختر|اختاري} مجالاً، أو {اكتب|اكتبي} هدفاً بكلماتك.'),
'mg.ph': ('למשל: לקרוא ספר בחודש', 'e.g. read a book a month', 'ex.\xa0: lire un livre par mois', 'напр.: читать книгу в месяц', 'مثلاً: قراءة كتاب كل شهر'),
'mg.tn':         ('המטרות שלי', 'My goals', 'Mes objectifs', 'Мои цели', 'أهدافي'),
'mg.add':        ('מטרה נוספת', 'Another goal', 'Un autre objectif', 'Ещё одна цель', 'هدف آخر'),
'mg.s2': ('מה עוד חשוב לך? {בחר|בחרי} תחום, או {כתוב|כתבי} במילים שלך.', 'What else matters to you? Pick an area, or write it in your own words.', "Qu'est-ce qui compte encore pour toi\xa0? Choisis un domaine, ou écris-le avec tes mots.", 'Что ещё для тебя важно? Выбери область или напиши своими словами.', 'ما الذي يهمّك أيضاً؟ {اختر|اختاري} مجالاً، أو {اكتب|اكتبي} بكلماتك.'),
'mg.all':        ('כל המטרות', 'All goals', 'Tous les objectifs', 'Все цели', 'كل الأهداف'),
'ge.btn': ('עריכה', 'Edit', 'Modifier', 'Изменить', 'تعديل'),
'ge.now.ph': ('הצעד הכי קטן שאפשר לעשות עכשיו', 'The smallest step you can take right now', 'Le plus petit pas que tu peux faire tout de suite', 'Самый маленький шаг, который можно сделать сейчас', 'أصغر خطوة يمكن القيام بها الآن'),
'mg.today':      ('הצעד של היום', 'Today\'s step', 'Le pas du jour', 'Шаг на сегодня', 'خطوة اليوم'),
'mg.done': ('הצעד של היום בוצע. כל הכבוד!', "Today's step is done. Well done!", 'Le pas du jour est fait. Bravo\xa0!', 'Шаг на сегодня сделан. Молодец!', 'خطوة اليوم أُنجزت. أحسنت!'),
'mg.nostep': ('{לחץ|לחצי} על „עריכה” {וכתוב|וכתבי} את הצעד הקטן של היום.', 'Tap "Edit" and write today\'s small step.', 'Appuie sur «\xa0Modifier\xa0» et écris le petit pas du jour.', 'Нажми «Изменить» и запиши маленький шаг на сегодня.', '{اضغط|اضغطي} "تعديل" {واكتب|واكتبي} خطوة اليوم الصغيرة.'),
'd.start5': ('אני {מתחיל|מתחילה} עכשיו — 5 דקות', "I'll start with 5 minutes now", "Je m'y mets 5 minutes maintenant", 'Начинаю 5 минут прямо сейчас', 'سأبدأ الآن لمدة 5 دقائق'),
'd.mark': ('עשיתי את זה', 'Did it', "C'est fait", 'Сделал{|а}', 'فعلتها'),
'd.running':     ('רץ · {t}', 'Running · {t}', 'En cours · {t}', 'Идёт · {t}', 'جارٍ · {t}'),
'd.timeup': ('עברו חמש דקות. עשית את זה.', 'Five minutes are up. You did it.', "Les cinq minutes sont passées. Tu l'as fait\xa0!", 'Пять минут прошло. Получилось!', 'انتهت الخمس دقائق. لقد فعلتها.'),

# ---- streak, the forgiving version ----
'd.sk.0':        ('היום מתחיל רצף חדש.', 'Today starts a new streak.', 'Aujourd\'hui commence une nouvelle série.', 'Сегодня начинается новая серия.', 'اليوم تبدأ سلسلة جديدة.'),
'd.sk.1': ('יום ראשון ברצף. יפה.', 'One day in. Nice.', 'Premier jour. Bien joué.', 'Первый день. Хорошо.', 'اليوم الأول. أحسنت.'),
'd.sk.n': ('{n} ימים ברצף. זו כבר תנופה.', "{n} days in a row. That's momentum.", "{n} jours d'affilée. Tu prends de l'élan.", 'Дней подряд: {n}. Это уже разгон.', '{n} أيام متتالية. هذا زخم حقيقي.'),
'd.sk.miss': ('היום הוא יום חדש. ממשיכים מכאן.', 'Today is a new day. Carry on from here.', 'Nouveau jour, nouveau départ.', 'Сегодня новый день. Продолжаем!', 'اليوم يوم جديد. نكمل من هنا.'),

# ================= TASKS PAGE =================
'n.tk.t':        ('המשימות שלי', 'My tasks', 'Mes tâches', 'Мои задачи', 'مهامي'),
'n.tk.s': ('הכל אופציונלי. {תסמן|תסמני} מה שבאמת עשית.', 'All optional. Check off what you actually did.', 'Tout est facultatif. Coche ce que tu as vraiment fait.', 'Всё по желанию. Отмечай то, что реально сделал{|а}.', 'كل شيء اختياري. {علّم|علّمي} ما {أنجزته|أنجزتِه} فعلاً.'),

# ================= GOAL LADDER =================
'gl.goal':       ('מטרה', 'Goal', 'Objectif', 'Цель', 'الهدف'),
'gl.week':       ('השבוע', 'This week', 'Cette semaine', 'На этой неделе', 'هذا الأسبوع'),
'gl.today':      ('היום', 'Today', 'Aujourd\'hui', 'Сегодня', 'اليوم'),
'gl.now':        ('עכשיו', 'Right now', 'Maintenant', 'Прямо сейчас', 'الآن'),
'gl.now.btn': ('להתחיל עכשיו', 'Start now', 'Commencer maintenant', 'Начать сейчас', '{ابدأ|ابدئي} الآن'),
'gl.wk.ph': ('מה {תעשה|תעשי} השבוע?', 'What will you do this week?', 'Que vas-tu faire cette semaine\xa0?', 'Что сделаешь на этой неделе?', 'ماذا {ستفعل|ستفعلين} هذا الأسبوع؟'),
'gl.td.ph': ('ומה היום?', 'And today?', "Et aujourd'hui\xa0?", 'А сегодня?', 'وماذا اليوم؟'),
'gl.steps':      ('צעדים מוצעים', 'Suggested steps', 'Étapes suggérées', 'Предложенные шаги', 'خطوات مقترحة'),
'gl.saved':      ('נשמר', 'Saved', 'Enregistré', 'Сохранено', 'تم الحفظ'),

# ================= PROGRESS PAGE =================
'n.pg.t':        ('ההתקדמות שלי', 'My progress', 'Mes progrès', 'Мой прогресс', 'تقدّمي'),
'n.pg.s': ('כאן רואים איך זה זז ומתקדם.', 'Here you can see how things are moving forward.', 'Ici, tu suis tes progrès.', 'Здесь видно, как всё движется вперёд.', 'هنا {ترى|ترين} كيف {تتقدّم|تتقدّمين}.'),
'n.pg.week': ('לוח המעקב השבועי', 'Weekly tracking board', 'Tableau de suivi hebdo', 'Недельный трекер', 'لوحة المتابعة الأسبوعية'),

# ================= misc =================
'n.empty.goals': ('כאן תופיע המטרה הראשונה שלך. {כתוב|כתבי} אחת ונפרק אותה ביחד.', "Your first goal will appear here. Write one and we'll break it down together.", 'Ton premier objectif apparaîtra ici. Écris-en un, on le découpera ensemble.', 'Здесь появится твоя первая цель. Напиши её — разберём вместе.', 'سيظهر هدفك الأول هنا. {اكتب|اكتبي} واحداً وسنقسّمه معاً.'),

# ================= SEO (title + meta description per language) =================
'seo.title': ('Proacty — להפסיק לדחות ולהתחיל לעשות', 'Proacty — stop putting things off and start doing', "Proacty — arrête de remettre à plus tard, passe à l'action", 'Proacty — хватит откладывать, начни делать', 'Proacty — توقّف عن التأجيل وابدأ بالفعل'),
'seo.desc': ('מה זה פרואקטיביות ואיך נהיים פרואקטיביים? שאלון קצר שמראה איפה הדברים עומדים ביוזמה, במטרות, בניהול זמן ובתכנון — ואז יעד שנבנה ממה שאמרת, צעדים קטנים והרגלים שנשארים. בלי הרשמה.', 'What does proactive mean and how do you become proactive? A short check-in shows where things stand on initiative, goals, time and planning — then a target built from what you said, small steps, and habits that stick. No sign-up.', "Être proactif, qu'est-ce que ça veut dire, et comment le devenir\xa0? Un court questionnaire fait le point sur ton initiative, tes objectifs, ton temps et ta planification — puis te propose un objectif sur mesure, des petits pas et des habitudes qui durent. Sans inscription.", 'Что значит быть проактивным и как этому научиться? Короткий опрос покажет, как обстоят дела с инициативой, целями, временем и планированием, а затем предложит цель по твоим ответам, небольшие шаги и привычки, которые приживаются. Без регистрации.', 'ما معنى المبادرة وكيف تصبح مبادراً؟ استبيان قصير يريك أين تقف الأمور في المبادرة والأهداف والوقت والتخطيط — ثم هدف مبني ممّا قلته، وخطوات صغيرة، وعادات تدوم. بلا تسجيل.'),

# ================= age + gender =================
# The four check-in bands. Shown under the age field so the user can see the
# questionnaire adapting to what they typed.

'pf.t':          ('הפרטים שלי', 'My details', 'Mes infos', 'Мои данные', 'بياناتي'),
'pf.s': ('מה שמופיע כאן קובע אילו שאלות ואילו תוכניות {תקבל|תקבלי}, ואיך האפליקציה מדברת אליך.', 'What you put here decides which questions and which plans you get, and how the app speaks to you.', "Ce que tu mets ici détermine les questions et les plans que tu reçois, et la façon dont l'appli te parle.", 'То, что здесь указано, определяет, какие вопросы и какие планы ты получишь и как приложение к тебе обращается.', 'ما {تكتبه|تكتبينه} هنا يحدّد الأسئلة والخطط التي {تحصل|تحصلين} عليها، وكيف يخاطبك التطبيق.'),
'n.o.2.gender': ('איך לפנות אליך?', 'How should we address you?', "Comment s'adresser à toi\xa0?", 'В каком роде к тебе обращаться?', 'كيف نخاطبك؟'),
'n.o.2.gendern': ('זה רק קובע איך האפליקציה מדברת אליך. אפשר לשנות מתי שבא לך.', 'This only sets how the app talks to you. Change it whenever you like.', "Cela change seulement la façon dont l'appli s'adresse à toi. Modifiable à tout moment.", 'Это влияет только на то, как приложение к тебе обращается. Меняй когда захочешь.', 'هذا يحدد فقط كيف يخاطبك التطبيق. يمكنك تغييره متى شئت.'),
}
