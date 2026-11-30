# -*- coding: utf-8 -*-
"""Onboarding, paywall, app shell, tabs, toasts. Order: he, en, fr, ru, ar"""

APP = {

# ---------- onboarding ----------
'o.step':        ('שלב {n} מתוך {t}', 'Step {n} of {t}', 'Étape {n} sur {t}', 'Шаг {n} из {t}', 'الخطوة {n} من {t}'),
'o.1.t':         ('נעים להכיר', 'Nice to meet you', 'Enchanté', 'Приятно познакомиться', 'تشرفنا'),
'o.1.s': ('רק שם, כדי שהאפליקציה תדע איך לפנות אליך.', 'Just a name, so the app knows what to call you.', "Juste un prénom, pour savoir comment t'appeler.", 'Только имя, чтобы приложение знало, как к тебе обращаться.', 'الاسم فقط، ليعرف التطبيق كيف يخاطبك.'),
'o.age':         ('גיל', 'Age', 'Âge', 'Возраст', 'العمر'),
'o.age.ph':      ('הגיל שלך', 'Your age', 'Ton âge', 'Твой возраст', 'عمرك'),
'o.iam':        ('אני', 'I am', 'Je suis', 'Я', 'أنا'),
't.pickgnd': ('{בחר|בחרי} איך לפנות אליך — זה לוקח שנייה', 'Choose how the app should address you — it only takes a second', "Choisis comment s'adresser à toi — ça prend une seconde", 'Выбери, как к тебе обращаться, — это займёт секунду', '{اختر|اختاري} كيف نخاطبك — الأمر لا يستغرق سوى ثانية'),
'o.iam.boy':    ('בלשון זכר', 'Masculine form', 'Au masculin', 'В мужском роде', 'بصيغة المذكّر'),
'o.iam.girl':   ('בלשון נקבה', 'Feminine form', 'Au féminin', 'В женском роде', 'بصيغة المؤنّث'),
'o.iam.na':     ('ללא העדפה', 'No preference', 'Sans préférence', 'Без предпочтений', 'بلا تفضيل'),
'o.iam.note':   ('זה רק קובע את צבע ברירת המחדל. אפשר לשנות אותו בכל רגע למעלה.',
                 'This only sets your default colour. You can change it any time up top.',
                 'Cela ne fixe que ta couleur par défaut. Modifiable à tout moment en haut.',
                 'Это задаёт только цвет по умолчанию. Его можно сменить в любой момент сверху.',
                 'هذا يحدد لونك الافتراضي فقط. يمكنك تغييره في أي وقت من الأعلى.'),

'th.light':     ('מצב בהיר', 'Light mode', 'Mode clair', 'Светлая тема', 'الوضع الفاتح'),
'th.dark':      ('מצב כהה', 'Dark mode', 'Mode sombre', 'Тёмная тема', 'الوضع الداكن'),
'th.acc.sage':  ('מרווה', 'Sage', 'Sauge', 'Шалфей', 'مريمية'),
'th.acc.flame': ('להבה', 'Flame', 'Flamme', 'Пламя', 'لهب'),
'th.acc.bloom': ('פריחה', 'Bloom', 'Éclat', 'Цветение', 'إزهار'),
'th.acc.mint':  ('מנטה', 'Mint', 'Menthe', 'Мята', 'نعناع'),

'o.2.t':         ('מה מעניין אותך?', 'What are you into?', 'Qu\'est-ce qui t\'intéresse ?', 'Что тебе интересно?', 'ما الذي يهمك؟'),
'o.2.s':         ('{בחר|בחרי} תחומים, {והוסף|והוסיפי} משלך אם חסר משהו.',
                  'Pick your areas, and add your own if something is missing.',
                  'Choisis tes domaines, et ajoute les tiens si besoin.',
                  'Выбери направления и добавь свои, если чего-то не хватает.',
                  '{اختر|اختاري} مجالاتك، {وأضف|وأضيفي} ما ينقص.'),
'o.2.custom':    ('תחום משלך', 'Your own area', 'Ton propre domaine', 'Своё направление', 'مجال خاص بك'),
'o.2.custom.ph': ('משהו שלא ברשימה...', 'Something not on the list…', "Quelque chose qui n'y est pas…", 'Что-то, чего нет в списке…', 'شيء ليس في القائمة…'),

'o.3.t':         ('מה קל ומה קשה?', 'What is easy, what is hard?', 'Facile ou difficile ?', 'Что легко, что трудно?', 'ما السهل وما الصعب؟'),

'o.time.15':     ('15 דקות', '15 minutes', '15 minutes', '15 минут', '15 دقيقة'),
'o.time.30':     ('30 דקות', '30 minutes', '30 minutes', '30 минут', '30 دقيقة'),
'o.time.45': ('45+ דקות', '45+ minutes', '45 minutes ou plus', '45+ минут', '45+ دقيقة'),

'o.5.t':         ('ספורט', 'Training', 'Sport', 'Спорт', 'الرياضة'),
'o.5.goal':      ('המטרה שלך באימון', 'What you train for', 'Ton objectif sportif', 'Твоя цель в тренировках', 'هدفك من التمرين'),
'o.5.exp':       ('הניסיון שלך', 'Your experience', 'Ton expérience', 'Твой опыт', 'خبرتك'),

'o.6.t': ('טיפוח', 'Skincare', 'Soins de la peau', 'Уход за кожей', 'العناية بالبشرة'),
'o.6.skin':      ('סוג העור שלך', 'Your skin type', 'Ton type de peau', 'Тип твоей кожи', 'نوع بشرتك'),

# ---------- paywall (onboarding step 9) ----------
'o.9.t':         ('התוכנית שלך מוכנה', 'Your plan is ready', 'Ton plan est prêt', 'Твой план готов', 'خطتك جاهزة'),
'o.9.s': ('בנינו אותה לפי מה שאמרת על הזמן והמטרות שלך. 14 הימים הראשונים חינם.', 'Built from what you said about your time and your goals. The first 14 days are free.', 'Construit à partir de ce que tu as dit sur ton temps et tes objectifs. Les 14 premiers jours sont gratuits.', 'Составлен с учётом того, что ты рассказал{|а} о своём времени и целях. Первые 14 дней — бесплатно.', 'بُنيت بناءً على ما {قلته|قلتِه} عن وقتك وأهدافك. أول 14 يوماً مجاناً.'),
'o.9.built1': ('{n} קטגוריות יומיות', '{n} daily categories', '{n} catégories quotidiennes', 'Ежедневных категорий: {n}', '{n} فئات يومية'),
'o.9.built2': ('תוכנית אימונים ל-7 ימים', 'A 7-day training plan', 'Un programme sportif de 7 jours', 'План тренировок на 7 дней', 'خطة تمارين لسبعة أيام'),
'o.9.built3': ('{n} מטרות מפורקות לצעדים', '{n} goals broken into steps', '{n} objectifs découpés en étapes', 'Целей, разбитых на шаги: {n}', '{n} أهداف مقسّمة إلى خطوات'),
'o.9.later':     ('אולי אחר כך', 'Maybe later', 'Plus tard', 'Может быть, позже', 'ربما لاحقاً'),
'o.9.laternote': ('תקופת הניסיון שלך התחילה. אפשר לשדרג מתי שתרצה{|י}.', 'You are on the free trial. Upgrade whenever you like.', "Ta période d'essai est en cours. Tu pourras passer à l'offre payante quand tu veux.", 'Ты на пробном периоде. Перейти на полную версию можно в любой момент.', 'أنت الآن في الفترة التجريبية. يمكنك الترقية متى شئت.'),

# ---------- checkout stub ----------

# ---------- trial strip ----------
'trial.left': ('נשארו {n} ימי ניסיון', '{n} trial days left', "Il reste {n} jours d'essai", 'Пробный период: осталось {n} дн.', 'بقي {n} يوماً من الفترة التجريبية'),
'trial.last': ('היום האחרון של תקופת הניסיון', 'Last day of your trial', "Dernier jour d'essai", 'Последний день пробного периода', 'آخر يوم في الفترة التجريبية'),
'trial.over': ('תקופת הניסיון הסתיימה', 'Your trial has ended', 'Ton essai est terminé', 'Пробный период закончился', 'انتهت الفترة التجريبية'),
'trial.cta': ('לשדרג', 'Upgrade', 'Passer à Pro', 'Полная версия', 'ترقية'),

# ---------- app shell ----------
'a.greet':       ('היי {name}', 'Hi {name}', 'Salut {name}', 'Привет, {name}', 'أهلاً {name}'),
'pf.look':       ('צבע ומצב תצוגה', 'Colour and display', 'Couleur et affichage', 'Цвет и тема', 'اللون والعرض'),
'a.greet.anon': ('{שותף|שותפה} למסע', 'partner', 'toi', '{напарник|напарница}', '{شريك|شريكة} الرحلة'),
'a.level':       ('רמה', 'Level', 'Niveau', 'Уровень', 'المستوى'),
'a.tab.goals':   ('מטרות', 'Goals', 'Objectifs', 'Цели', 'الأهداف'),
'a.tab.body':    ('גוף', 'Body', 'Corps', 'Тело', 'الجسم'),

# ---------- home ----------
'h.ring.t': ('המעגל של היום', "Today's ring", "L'anneau du jour", 'Круг дня', 'دائرة اليوم'),
'h.ring.s': ('כל משימה נסגרת בתמונה, וכל תמונה היא הוכחה שעשית. ממשיכים צעד אחר צעד.', 'Every task ends with a photo — proof that you did it. Keep going, step by step.', "Chaque tâche se valide par une photo — la preuve que tu l'as faite. Pas à pas.", 'Каждая задача закрывается фото — доказательством, что ты это сделал{|а}. Шаг за шагом.', 'كل مهمة تُغلق بصورة — دليل على أنك {فعلتها|فعلتِها}. خطوة بخطوة.'),
'h.done':        ('הושלם', 'Done', 'Fait', 'Готово', 'مكتمل'),
'h.streak':      ('רצף', 'Streak', 'Série', 'Серия', 'سلسلة'),
'h.points':      ('XP', 'XP', 'XP', 'XP', 'XP'),
'h.tasks':       ('משימות', 'Tasks', 'Tâches', 'Задачи', 'المهام'),
'h.insight':     ('תובנה', 'Insight', 'Éclairage', 'Инсайт', 'ملاحظة'),
'h.empty':       ('כאן יופיעו המשימות שלך. {הוסף|הוסיפי} את הראשונה.',
                  'Your tasks will appear here. Add the first one.',
                  'Tes tâches apparaîtront ici. Ajoute la première.',
                  'Здесь появятся твои задачи. Добавь первую.',
                  'ستظهر مهامك هنا. {أضف|أضيفي} الأولى.'),
'h.add.ph':      ('משימה משלך', 'Your own task', 'Ta propre tâche', 'Своя задача', 'مهمتك الخاصة'),
'h.add.min':     ('דק׳', 'min', 'min', 'мин', 'د'),

# ---------- goals ----------
'g.t':           ('המטרות שלי', 'My goals', 'Mes objectifs', 'Мои цели', 'أهدافي'),
'g.s': ('מטרה היא יעד שחשוב לך לאורך זמן. כל צעד קטן בדרך נחשב.', 'A goal is a target that matters to you over time. Every small step on the way counts.', "Un objectif, c'est un cap important pour toi, sur la durée. Chaque petit pas sur le chemin compte.", 'Цель — это то, что важно для тебя в долгосрочной перспективе. Каждый маленький шаг на пути к ней имеет значение.', 'الهدف غاية تهمّك على المدى الطويل، وكل خطوة صغيرة في الطريق إليه تُحتسب.'),
'g.new.ph':      ('מטרה חדשה', 'A new goal', 'Nouvel objectif', 'Новая цель', 'هدف جديد'),
'g.step.ph':     ('צעד משלך', 'Your own step', 'Ton étape', 'Свой шаг', 'خطوة خاصة بك'),

# ---------- week ----------
'w.t':           ('הטבלה השבועית', 'The weekly grid', 'Le tableau de la semaine', 'Недельная таблица', 'الجدول الأسبوعي'),
'w.s': ('{סמן|סמני} כל יום שבו עשית את זה. היעד הוא מספר ימים בשבוע, לא כל יום — וכל סימון מוסיף XP.', 'Mark every day you did it. The target is a number of days a week, not every day — and every mark adds XP.', "Coche chaque jour où tu l'as fait. L'objectif est un nombre de jours par semaine, pas tous les jours — et chaque coche rapporte des XP.", 'Отмечай каждый день, когда получилось. Цель — определённое число дней в неделю, а не каждый день, и каждая отметка даёт XP.', '{ضع|ضعي} علامة على كل يوم {نفّذتها|نفّذتِها} فيه. الهدف عدد أيام في الأسبوع، لا كل يوم — وكل علامة تضيف XP.'),
'w.met':         ('הושגו', 'Met', 'Atteints', 'Достигнуто', 'تحقق'),
'w.reset':       ('שבוע חדש', 'New week', 'Nouvelle semaine', 'Новая неделя', 'أسبوع جديد'),
'w.col.mission': ('משימה', 'Mission', 'Mission', 'Задача', 'مهمة'),
'w.col.status':  ('סטטוס', 'Status', 'Statut', 'Статус', 'الحالة'),
'w.empty':       ('כאן יופיעו המשימות השבועיות שלך. {הוסף|הוסיפי} את הראשונה למטה.',
                  'Your weekly missions will appear here. Add the first one below.',
                  'Tes missions de la semaine apparaîtront ici. Ajoute la première ci-dessous.',
                  'Здесь появятся твои недельные задачи. Добавь первую ниже.',
                  'ستظهر مهامك الأسبوعية هنا. {أضف|أضيفي} الأولى بالأسفل.'),
'w.new.ph':      ('משימה שבועית', 'Weekly mission', 'Mission hebdomadaire', 'Недельная задача', 'مهمة أسبوعية'),
'w.target':      ('יעד', 'Target', 'Objectif', 'Цель', 'الهدف'),
'w.st.win':      ('הושג', 'Met', 'Atteint', 'Достигнуто', 'تحقق'),
'w.st.close': ('כמעט', 'Close', 'Presque', 'Почти', 'قريب'),
'w.st.going':    ('בתהליך', 'In progress', 'En cours', 'В процессе', 'قيد التنفيذ'),
'w.st.none': ('מוכן להתחלה', 'Ready to start', 'À démarrer', 'Готово к старту', 'جاهزة للبدء'),
'w.rev.t':       ('סיכום שבוע', 'Week review', 'Bilan de la semaine', 'Итоги недели', 'مراجعة الأسبوع'),
'w.rev.s': ('כמה יעדים נסגרו השבוע? בדיקה אחת, ותמונה ברורה.', 'How many targets did you hit this week? One quick check, a clear picture.', "Combien d'objectifs atteints cette semaine ? Un coup d'œil, et tout est clair.", 'Сколько целей выполнено за неделю? Один взгляд — и картина ясна.', 'كم هدفاً تحقّق هذا الأسبوع؟ نظرة واحدة، وصورة واضحة.'),
'w.rev.btn': ('לסכם את השבוע', 'Review the week', 'Faire le bilan', 'Подвести итоги', '{راجع|راجعي} الأسبوع'),
'w.rev.perfect': ('שבוע מושלם.', 'A perfect week.', 'Une semaine parfaite.', 'Идеальная неделя.', 'أسبوع مثالي.'),
'w.rev.strong':  ('שבוע חזק.', 'A strong week.', 'Une bonne semaine.', 'Сильная неделя.', 'أسبوع قوي.'),
'w.rev.start':   ('כל התחלה נחשבת.', 'Every start counts.', 'Chaque début compte.', 'Любое начало важно.', 'كل بداية تُحتسب.'),

# ---------- body ----------
'bd.hy.t':       ('בריאות והיגיינה', 'Health and hygiene', 'Santé et hygiène', 'Здоровье и гигиена', 'الصحة والنظافة'),
'bd.hy.s':       ('הרגלים יומיים שקל לשכוח.', 'Daily habits that are easy to forget.', 'Des habitudes quotidiennes vite oubliées.', 'Ежедневные привычки, о которых легко забыть.', 'عادات يومية يسهل نسيانها.'),

# ---------- why it works ----------
'y.t':           ('למה זה עובד', 'Why this works', 'Pourquoi ça marche', 'Почему это работает', 'لماذا ينجح هذا'),
'y.s': ('כל מנגנון באפליקציה נשען על מחקר קיים. הנה הפירוט.', 'Every mechanism in the app is based on research. Here is each one and what it rests on.', 'Chaque mécanisme repose sur la recherche. Voici lesquels, et sur quelles études.', 'Каждый механизм здесь опирается на научные исследования. Вот что на чём основано.', 'كل آلية هنا تستند إلى بحث قائم. إليك الآليات والأبحاث التي تستند إليها.'),
'y.where': ('איפה באפליקציה', 'Where in the app', "Où dans l'appli", 'Где в приложении', 'أين في التطبيق'),

# ---------- camera ----------
'cam.t': ('צילום הוכחה', 'Capture proof', 'Prends ta preuve en photo', 'Сфотографируй доказательство', '{التقط|التقطي} صورة الإثبات'),

# ---------- toasts ----------
't.agerange': ('{כתוב|כתבי} גיל כדי להמשיך', 'Enter an age to continue', 'Indique ton âge pour continuer', 'Укажи возраст, чтобы продолжить', '{أدخل|أدخلي} العمر للمتابعة'),
't.pickarea':    ('{בחר|בחרי} לפחות תחום אחד', 'Pick at least one area', 'Choisis au moins un domaine', 'Выбери хотя бы одно направление', '{اختر|اختاري} مجالاً واحداً على الأقل'),
't.added':       ('נוסף: {x}', 'Added: {x}', 'Ajouté : {x}', 'Добавлено: {x}', 'أُضيف: {x}'),
't.goaladded': ('המטרה נוספה ופורקה לצעדים', 'Goal added and broken into steps', 'Objectif ajouté et découpé en étapes', 'Цель добавлена и разбита на шаги', 'أُضيف الهدف وقُسّم إلى خطوات'),
't.writegoal':   ('{כתוב|כתבי} מטרה קודם', 'Write a goal first', 'Écris d\'abord un objectif', 'Сначала напиши цель', '{اكتب|اكتبي} هدفاً أولاً'),
't.newweek':     ('שבוע חדש התחיל', 'A new week has started', 'Nouvelle semaine lancée', 'Началась новая неделя', 'بدأ أسبوع جديد'),
't.timerdone':   ('הטיימר נגמר', 'Timer finished', 'Minuteur terminé', 'Таймер закончился', 'انتهى المؤقت'),
't.pts':         ('+{n} XP', '+{n} XP', '+{n} XP', '+{n} XP', '+{n} XP'),
't.step':        ('צעד קדימה', 'A step forward', 'Un pas en avant', 'Шаг вперёд', 'خطوة إلى الأمام'),
't.proof': ('ההוכחה נשמרה', 'Proof saved', 'Preuve enregistrée', 'Доказательство сохранено', 'حُفظ الإثبات'),

# ---------- praise (random on completion) ----------
'p.1': ('זה נחשב.', 'That counts.', 'Ça compte.', 'Засчитано.', 'هذا يُحتسب.'),
'p.2': ('עוד אחד בכיס.', 'One more in the bag.', 'Un de plus.', 'Ещё один в копилку.', 'واحدة أخرى أُنجزت.'),
'p.3': ('ככה בונים רצף.', 'This is how a streak gets built.', "C'est comme ça qu'on bâtit une série.", 'Так и строится серия.', 'هكذا تُبنى السلسلة.'),
'p.4': ('החלטת, ועשית.', 'You decided, and you did it.', "Tu as décidé, et tu l'as fait.", 'Решил{|а} — и сделал{|а}.', '{قررت|قررتِ}، {وفعلت|وفعلتِ}.'),
'p.5': ('קטן, אבל אמיתי.', 'Small, but real.', 'Petit, mais réel.', 'Маленький, но настоящий шаг.', 'صغير، لكنه حقيقي.'),
}
