# -*- coding: utf-8 -*-
"""Tools for deciding, the new difficulties (fear of failure, distraction,
sadness or self-criticism, forgetting, deciding), and their groups.
Order of tuple values: he, en, fr, ru, ar
"""

DEC = {
# ---- the difficulties, grouped by the four steps ----
'hd.decide': ('🤔 קשה לי להחליט', '🤔 I find it hard to decide', "🤔 J'ai du mal à me décider", '🤔 Мне трудно решить', '🤔 يصعب عليّ أن أقرّر'),
'hd.fear': ('😟 פחד מכישלון', '😟 Fear of failure', "😟 Peur d'échouer", '😟 Страх неудачи', '😟 الخوف من الفشل'),
'hd.sad':    ('😔 עצב או ביקורת עצמית', '😔 Sadness or self-criticism', '😔 Tristesse ou autocritique', '😔 Грусть или самокритика', '😔 حزن أو نقد ذاتي'),
'hd.phone': ('📱 מתפזר{|ת}, הטלפון גונב לי זמן', '📱 Distracted: my phone eats up my time', '📱 Dispersé{|e}\xa0: mon téléphone dévore mon temps', '📱 Отвлекаюсь, телефон крадёт время', '📱 {مشتّت|مشتّتة}، الهاتف يسرق وقتي'),
'hd.forget': ('🧠 אני שוכח{|ת} דברים', '🧠 I forget things', '🧠 J\'oublie des choses', '🧠 Я всё забываю', '🧠 أنسى الأشياء'),

# ---- shared by the decision tools ----
'dc.a': ('אפשרות ראשונה', 'First choice', 'Premier choix', 'Вариант А', 'الخيار الأول'),
'dc.b': ('אפשרות שנייה', 'Second choice', 'Deuxième choix', 'Вариант Б', 'الخيار الثاني'),
'dc.what': ('על מה ההחלטה?', "What's the decision about?", 'Sur quoi porte la décision\xa0?', 'О чём решение?', 'ما موضوع القرار؟'),
'dc.step':   ('הצעד הראשון אחרי ההחלטה', 'The first step after deciding', 'Le premier pas après la décision', 'Первый шаг после решения', 'الخطوة الأولى بعد القرار'),
'dc.lean': ('כרגע הכף נוטה לטובת: {o}', 'Right now leaning toward: {o}', "Pour l'instant, je penche pour\xa0: {o}", 'Сейчас склоняюсь к: {o}', 'أميل الآن إلى: {o}'),
'dc.even': ('תיקו. אולי שווה לנסות כלי נוסף.', "It's a tie. Maybe try another tool.", 'Égalité parfaite. Pourquoi ne pas essayer un autre outil\xa0?', 'Поровну. Может, попробуешь другой инструмент?', 'تعادل. ربما {تجرّب|تجرّبين} أداة أخرى.'),
'dc.done':   ('סיימתי', 'Done', 'Terminé', 'Готово', 'انتهيت'),
'dc.ok': ('יפה! בחרת, וזה כבר צעד.', "Well done! You chose, and that's already a step.", "Bravo\xa0! Tu as choisi\xa0: c'est déjà un pas en avant.", 'Отлично! Ты выбрал{|а} — это уже шаг.', 'أحسنت! اخترت، وهذه خطوة بحدّ ذاتها.'),
'dc.ex.k': ('לדוגמה: באיזה חוג לבחור, כדורגל או ציור?', 'For example: which club, soccer or art?', 'Par exemple\xa0: quelle activité, foot ou dessin\xa0?', 'Например: какой кружок выбрать, футбол или рисование?', 'مثلاً: أيّ نشاط أختار، كرة القدم أم الرسم؟'),
'dc.ex.t': ('לדוגמה: איזו מגמה לבחור?', 'For example: which subject track to choose?', 'Par exemple\xa0: quelle spécialité choisir\xa0?', 'Например: какой профиль выбрать?', 'مثلاً: أيّ تخصّص أختار؟'),
'dc.ex.a': ('לדוגמה: להחליף עבודה, או להישאר?', 'For example: change jobs, or stay?', 'Par exemple\xa0: changer de travail, ou rester\xa0?', 'Например: сменить работу или остаться?', 'مثلاً: أغيّر العمل أم أبقى؟'),

# ---- pros and cons, with weight ----
'tl2.pros.t': ('שקילת יתרונות וחסרונות', 'Weighted pros and cons', 'Pour et contre pondérés', 'Взвешенные «за» и «против»', 'الموازنة بين الإيجابيات والسلبيات'),
'tl2.pros.s': ('לראות איזו אפשרות שוקלת יותר', 'See which option weighs more', "Voir quel choix l'emporte", 'Увидеть, какой вариант весомее', '{انظر|انظري} أيّ خيار يرجح'),
'tl2.pros.w': ('כשהכל רק בראש, הכל נראה באותו גודל. כשכותבים ונותנים משקל, רואים מה באמת חשוב.', "When it's all in your head, everything looks the same size. Writing it down with a weight shows what really matters.", 'En tête, toutes nos idées se valent. Sur le papier, elles prennent leur vraie dimension.', 'Когда всё в голове, всё кажется одинаково важным. Если записать и взвесить, видно, что действительно важно.', 'ما يبقى في الرأس يبدو كله بالحجم نفسه. الكتابة وإعطاء وزن لكل بند تُظهر ما يهمّ حقاً.'),
'tl2.pros.1': ('לכתוב את שתי האפשרויות', 'Write the two options', "Écrire les deux choix entre lesquels j'hésite", 'Записать два варианта', '{اكتب|اكتبي} الخيارين'),
'tl2.pros.2': ('לכל אחת: מה בעד ומה נגד', 'For each: the pros and the cons', 'Pour chacune, lister les pour et les contre', 'Для каждого: что за и что против', 'لكلٍّ منهما: ما له وما عليه'),
'tl2.pros.3': ('ללחוץ על המשקל כדי לשנות: 1, 2 או 3', 'Tap the weight to change it: 1, 2 or 3', 'Appuie sur le poids pour le changer\xa0: 1, 2 ou 3', 'Нажми на вес, чтобы изменить: 1, 2 или 3', '{اضغط|اضغطي} على الوزن لتغييره: 1 أو 2 أو 3'),
'tl2.pros.pro': ('בעד…', 'For…', 'Pour…', 'За…', 'إيجابية…'),
'tl2.pros.con': ('נגד…', 'Against…', 'Contre…', 'Против…', 'سلبية…'),

# ---- 10, 10, 10 ----
'tl2.ten.t': ('10, 10, 10 (סוזי וולש)', '10-10-10 (Suzy Welch)', '10-10-10 (Suzy Welch)', '10-10-10 (Сьюзи Уэлч)', '10-10-10 (سوزي ويلش)'),
'tl2.ten.s': ('איך ארגיש בעוד 10 דקות, 10 חודשים, 10 שנים', 'How will I feel in 10 minutes, 10 months, 10 years', 'Ce que je ressentirai dans 10 minutes, 10 mois, 10 ans', 'Что я почувствую через 10 минут, 10 месяцев, 10 лет', 'كيف سأشعر بعد 10 دقائق، 10 أشهر، 10 سنوات'),
'tl2.ten.w': ('הלחץ של הרגע נראה ענק. כשמסתכלים רחוק יותר, רואים מה באמת ישפיע.', 'The pressure of the moment looks huge. Looking further ahead shows what will really matter.', 'Sur le moment, la pression paraît énorme. Avec du recul, on voit ce qui comptera vraiment.', 'Давление момента кажется огромным. Если смотреть дальше, видно, что действительно важно.', 'ضغط اللحظة يبدو هائلاً. حين {تنظر|تنظرين} أبعد {ترى|ترين} ما سيهمّ حقاً.'),
'tl2.ten.1': ('לכתוב על מה ההחלטה ומה נוטים לבחור', 'Write the decision and what you lean toward', 'Écrire la décision et le choix vers lequel je penche', 'Записать решение и то, к чему склоняешься', '{اكتب|اكتبي} القرار وما {تميل|تميلين} إليه'),
'tl2.ten.2': ('לדמיין: איך ארגיש עם זה בעוד 10 דקות? 10 חודשים? 10 שנים?', 'Imagine: how will I feel about it in 10 minutes? 10 months? 10 years?', 'Imaginer\xa0: que ressentirai-je dans 10 minutes\xa0? 10 mois\xa0? 10 ans\xa0?', 'Представить: что я почувствую через 10 минут? 10 месяцев? 10 лет?', '{تخيّل|تخيّلي}: كيف سأشعر حيال ذلك بعد 10 دقائق؟ 10 أشهر؟ 10 سنوات؟'),
'tl2.ten.3': ('לשים לב מה מתבהר', 'Notice what becomes clearer', "Remarquer ce qui s'éclaircit", 'Заметить, что прояснилось', '{لاحظ|لاحظي} ما يتّضح'),
'tl2.ten.m': ('בעוד 10 דקות', 'In 10 minutes', 'Dans 10 minutes', 'Через 10 минут', 'بعد 10 دقائق'),
'tl2.ten.mo':('בעוד 10 חודשים', 'In 10 months', 'Dans 10 mois', 'Через 10 месяцев', 'بعد 10 أشهر'),
'tl2.ten.y': ('בעוד 10 שנים', 'In 10 years', 'Dans 10 ans', 'Через 10 лет', 'بعد 10 سنوات'),
'tl2.ten.lean': ('מה נוטים לבחור?', 'What are you leaning toward?', 'Vers quoi penches-tu\xa0?', 'К чему склоняешься?', 'إلى ماذا {تميل|تميلين}؟'),

# ---- what would I tell a friend ----
'tl2.friend.t': ('מה הייתי אומר{|ת} לחבר?', 'What would I tell a friend?', 'Que dirais-je à un ami\xa0?', 'Что я сказал{|а} бы другу?', 'ماذا كنت سأقول لصديق؟'),
'tl2.friend.s': ('לראות את המצב מבחוץ', 'See the situation from the outside', 'Prendre du recul sur la situation', 'Посмотреть со стороны', '{انظر|انظري} إلى الموقف من الخارج'),
'tl2.friend.w': ('קל לנו לתת לאחרים עצה ברורה וחמה. כשמסתכלים על עצמנו מבחוץ, העצה הזו מגיעה גם אלינו.', "It's easy to give others clear, warm advice. When we look at ourselves from the outside, that advice reaches us too.", "Pour les autres, on trouve sans peine un conseil clair et bienveillant. En prenant du recul sur sa propre situation, on peut enfin se l'offrir.", 'Другим легко дать ясный и тёплый совет. Когда смотришь на себя со стороны, этот совет доходит и до тебя.', 'من السهل أن نعطي الآخرين نصيحة واضحة ودافئة. حين ننظر إلى أنفسنا من الخارج تصلنا هذه النصيحة أيضاً.'),
'tl2.friend.1': ('לתאר את המצב כאילו הוא של חבר טוב', "Describe the situation as if it were a good friend's", "Décrire la situation comme si c'était celle d'un bon ami", 'Описать ситуацию так, будто это случилось с хорошим другом', '{صِف|صِفي} الموقف كأنه لصديق عزيز'),
'tl2.friend.2': ('לכתוב: מה הייתי אומר{|ת} לו?', 'Write: what would I tell them?', 'Écrire\xa0: que lui dirais-je\xa0?', 'Написать: что бы я ему сказал{|а}?', '{اكتب|اكتبي}: ماذا كنت سأقول له؟'),
'tl2.friend.3': ('לקרוא את זה לעצמי', 'Read it to myself', 'Me relire ce conseil', 'Прочитать это себе', '{اقرأه|اقرئيه} لنفسك'),
'tl2.friend.sit': ('החבר שלי מתלבט אם…', 'My friend is unsure whether…', 'Mon ami hésite à…', 'Мой друг сомневается, стоит ли…', 'صديقي متردّد إن كان…'),
'tl2.friend.say': ('הייתי אומר{|ת} לו…', 'I would tell them…', 'Je lui dirais…', 'Я бы сказал{|а} ему…', 'كنت سأقول له…'),

# ---- by my values ----
'tl2.vfit.t': ('לפי הערכים שלי', 'Values-based choice', 'Décider selon mes valeurs', 'Выбор по ценностям', 'حسب قيمي'),
'tl2.vfit.s': ('בין שתי אפשרויות: מה מתאים יותר לערכים שלי', 'Between two choices, the one that best honors my values', "J'hésite entre deux choix\xa0: lequel est le plus en accord avec mes valeurs\xa0?", 'Какой вариант соответствует тому, что для меня важно', 'أيّ خيار ينسجم مع قيمي'),
'tl2.vfit.w': ('החלטה שמתאימה לערכים שלי היא החלטה שאפשר לעמוד מאחוריה, גם כשקשה.', "A decision that fits my values is one I can stand behind, even when it's hard.", "Une décision en accord avec mes valeurs, je peux l'assumer, même quand c'est difficile.", 'Решение, которое соответствует моим ценностям, можно отстаивать, даже когда трудно.', 'القرار المنسجم مع قيمي قرار أستطيع التمسّك به حتى حين يصعب.'),
'tl2.vfit.1': ('לכתוב את שתי האפשרויות שאני מתלבט{|ת} ביניהן', "Write the two choices I'm torn between", "Écrire les deux choix entre lesquels j'hésite", 'Записать два варианта', '{اكتب|اكتبي} الخيارين'),
'tl2.vfit.2': ('לכל ערך שלי: איזו אפשרות מתאימה לו?', 'For each of my values: which choice honors it best?', 'Pour chaque valeur, cocher le choix le plus en accord avec elle', 'Для каждой моей ценности: какой вариант ей подходит?', 'لكل قيمة من قيمي: أيّ خيار يناسبها؟'),
'tl2.vfit.3': ('לראות לאן רוב הערכים מצביעים', 'See which choice honors most of my values', 'Le choix qui rejoint le plus de valeurs est le plus cohérent pour moi', 'Посмотреть, куда указывает большинство ценностей', '{انظر|انظري} إلى أين تشير معظم القيم'),
'tl2.vfit.q': ('לכל ערך שלי: איזו אפשרות מכבדת אותו יותר?', 'For each of my values: which choice honors it best?', 'Pour chaque valeur\xa0: quel choix est le plus en accord avec elle\xa0?', 'Для каждой моей ценности: какой вариант ей лучше соответствует?', 'لكل قيمة من قيمي: أيّ خيار يحترمها أكثر؟'),
'tl2.vfit.none': ('עוד לא בחרת ערכים. אפשר לבחור אותם ב„הערכים והחוזקות שלי”.', "You haven't chosen values yet. You can choose them in My values and strengths.", "Tu n'as pas encore choisi de valeurs\xa0: rendez-vous dans Mes valeurs et mes forces.", 'Ты ещё не выбрал{|а} ценности. Их можно выбрать в разделе «Мои ценности и сильные стороны».', 'لم {تختر|تختاري} قيماً بعد. يمكنك اختيارها في «قيمي ونقاط قوّتي».'),

# ---- the coin ----
'tl2.coin.t': ('🪙 הטלת מטבע', '🪙 Toss a coin', '🪙 Pile ou face', '🪙 Монетка', '🪙 رمي عملة'),
'tl2.coin.s': ('לא התוצאה חשובה, אלא מה הרגשת', 'What matters is how you feel, not the result', "Ce n'est pas la réponse qui compte, mais ce que tu ressens", 'Важен не ответ, а то, что ты почувствовал{|а}', 'ليس الجواب المهم، بل ما شعرت به'),
'tl2.coin.w': ('ברגע שהמטבע נופל, הלב כבר יודע אם הוא שמח או מאוכזב. זו התשובה האמיתית.', "The moment the coin lands, your heart already knows if it's glad or disappointed. That's the real answer.", "Dès que la pièce retombe, ton cœur sait déjà s'il est content ou déçu. Voilà la vraie réponse.", 'Как только монетка падает, сердце уже знает, радо оно или разочаровано. Это и есть ответ.', 'لحظة سقوط العملة يعرف القلب إن كان مسروراً أو خائب الأمل. هذا هو الجواب الحقيقي.'),
'tl2.coin.1': ('לכתוב את שתי האפשרויות', 'Write the two options', "Écrire les deux choix entre lesquels j'hésite", 'Записать два варианта', '{اكتب|اكتبي} الخيارين'),
'tl2.coin.2': ('להטיל את המטבע', 'Toss the coin', 'Lancer la pièce', 'Подбросить монетку', '{ارمِ|ارمي} العملة'),
'tl2.coin.3': ('לשים לב: הקלה או אכזבה?', 'Notice: relief or disappointment?', 'Remarquer\xa0: soulagement ou déception\xa0?', 'Заметить: облегчение или разочарование?', '{لاحظ|لاحظي}: ارتياح أم خيبة؟'),
'tl2.coin.go': ('להטיל', 'Toss', 'Lancer', 'Подбросить', '{ارمِ|ارمي}'),
'tl2.coin.res': ('יצא: {o}', 'It landed on: {o}', 'Résultat\xa0: {o}', 'Выпало: {o}', 'النتيجة: {o}'),
'tl2.coin.feel': ('מה הרגשת?', 'What did you feel?', "Qu'as-tu ressenti\xa0?", 'Что ты почувствовал{|а}?', 'بماذا شعرت؟'),
'tl2.coin.rel':  ('😌 הקלה', '😌 Relief', '😌 Soulagement', '😌 Облегчение', '😌 ارتياح'),
'tl2.coin.dis':  ('😕 אכזבה', '😕 Disappointment', '😕 Déception', '😕 Разочарование', '😕 خيبة'),
'tl2.coin.rel.t': ('כנראה זו הבחירה שלך: {o}.', "That's probably your choice: {o}.", "C'est sans doute ton choix\xa0: {o}.", 'Похоже, это твой выбор: {o}.', 'على الأرجح هذا اختيارك: {o}.'),
'tl2.coin.dis.t': ('כנראה בלב רצית את השנייה: {o}.', 'Deep down you probably wanted the other one: {o}.', "Au fond, tu voulais sans doute l'autre\xa0: {o}.", 'В глубине души ты, наверное, хотел{|а} другое: {o}.', 'في أعماقك، على الأرجح أردت الخيار الآخر: {o}.'),

# ---- good enough ----
'tl2.enough.t': ('מספיק טוב', 'Good enough (satisficing)', 'Le choix «\xa0suffisamment bon\xa0»', '«Достаточно хороший» выбор', 'جيد بما يكفي'),
'tl2.enough.s': ('לקבוע מה חייב להיות, ולבחור בלי לחפש מושלם', 'Decide your must-haves, and choose without chasing perfect', "Définir l'indispensable, puis choisir sans viser la perfection", 'Определить обязательное и выбрать, не ища идеала', '{حدّد|حدّدي} ما لا بدّ منه، {واختر|واختاري} دون البحث عن الكمال'),
'tl2.enough.w': ('בארי שוורץ („פרדוקס הבחירה”) הראה: מי שמחפש את האפשרות המושלמת מתלבט עוד ועוד, ופחות מרוצה בסוף. בחירה „מספיק טובה” משחררת.', 'Barry Schwartz (“The Paradox of Choice”) showed that hunting for the perfect option, “maximizing”, means endless doubt and less satisfaction. Settling for “good enough” sets you free.', "Barry Schwartz («\xa0Le paradoxe du choix\xa0») le montre\xa0: chercher l'option parfaite («\xa0maximiser\xa0») nourrit un doute sans fin et réduit la satisfaction. Se contenter d'une option «\xa0suffisamment bonne\xa0» libère.", 'Барри Шварц («Парадокс выбора») показал: поиск идеального варианта ведёт к бесконечным сомнениям и меньшему удовлетворению. Выбор «достаточно хорошего» освобождает.', 'بيّن باري شوارتز («مفارقة الاختيار») أن البحث عن الخيار المثالي يقود إلى تردّد لا ينتهي ورضا أقل. أمّا الاكتفاء بـ«الجيد بما يكفي» فيحرّرك.'),
'tl2.enough.1': ('לכתוב עד שלושה דברים שחייבים להיות', 'Write up to three must-haves', "Noter jusqu'à trois critères indispensables", 'Записать до трёх обязательных условий', '{اكتب|اكتبي} حتى ثلاثة أمور لا بدّ منها'),
'tl2.enough.2': ('לקבוע עד מתי מחליטים', 'Set a date to decide by', 'Se fixer une date limite pour décider', 'Назначить срок решения', '{حدّد|حدّدي} موعداً للقرار'),
'tl2.enough.3': ('לבחור את האפשרות הראשונה שעומדת בהם', 'Choose the first option that meets them', 'Retenir le premier choix qui remplit ces critères', 'Выбрать первый вариант, который им соответствует', '{اختر|اختاري} أول خيار يستوفيها'),
'tl2.enough.must': ('תנאי חובה {n}', 'Must-have {n}', 'Indispensable {n}', 'Условие {n}', 'شرط أساسي {n}'),
'tl2.enough.by':  ('להחליט עד', 'Decide by', 'Décider avant le', 'Решить до', 'أقرّر قبل'),
'tl2.enough.note': ('להחליט: {d} (עד {by})', 'Decide: {d} (by {by})', 'Décider\xa0: {d} (avant le {by})', 'Решить: {d} (до {by})', 'أقرّر: {d} (قبل {by})'),
'tl2.enough.ok':  ('נשמר ב„הפתקים שלי” ✓', 'Saved in My notes ✓', 'Enregistré dans Mes notes ✓', 'Сохранено в «Моих заметках» ✓', 'حُفظ في «ملاحظاتي» ✓'),

# ---- phone aside ----
'tl2.phone.t': ('הטלפון בצד', 'Put the phone away', 'Le téléphone de côté', 'Телефон в сторону', 'الهاتف جانباً'),
'tl2.phone.s': ('זמן ממוקד, בלי הסחות דעת', 'Focused time, no distractions', 'Un temps de concentration, sans distraction', 'Сосредоточенное время без отвлечений', 'وقت مركّز بلا مشتّتات'),
'tl2.phone.w': ('כל התראה גונבת ריכוז, ולוקח זמן לחזור. טלפון מחוץ להישג יד הוא הדרך הכי פשוטה להתרכז.', 'Every notification steals focus, and coming back takes time. A phone out of reach is the simplest way to concentrate.', "Chaque notification brise l'attention, et la retrouver prend du temps. Un téléphone hors de portée\xa0: voilà le moyen le plus simple de se concentrer.", 'Каждое уведомление крадёт внимание, а чтобы вернуться, нужно время. Телефон вне досягаемости — самый простой способ сосредоточиться.', 'كل إشعار يسرق التركيز، والعودة تستغرق وقتاً. إبعاد الهاتف عن متناول يدك أبسط طريقة للتركيز.'),
'tl2.phone.1': ('להשתיק התראות, ולשים את הטלפון בחדר אחר או הפוך', 'Silence notifications, and put the phone in another room or face down', 'Couper les notifications, puis poser le téléphone dans une autre pièce, ou écran contre la table', 'Выключить уведомления и положить телефон в другую комнату или экраном вниз', '{أوقف|أوقفي} الإشعارات {وضع|وضعي} الهاتف في غرفة أخرى أو مقلوباً'),
'tl2.phone.2': ('להפעיל את הטיימר ולעבוד על דבר אחד', 'Start the timer and work on one thing', 'Lancer le minuteur et travailler sur une seule tâche', 'Запустить таймер и заниматься одним делом', '{شغّل|شغّلي} المؤقّت {واعمل|واعملي} على شيء واحد'),
'tl2.phone.3': ('בסוף, מותר להציץ בטלפון 5 דקות', 'At the end, you may check the phone for 5 minutes', "À la fin, s'accorder 5 minutes de téléphone", 'В конце можно заглянуть в телефон на 5 минут', 'في النهاية يمكنك تفقّد الهاتف 5 دقائق'),

# ---- a first draft is enough ----
'tl2.draft.t': ('גרסה ראשונה מספיקה', 'A first draft is enough', 'Un premier jet suffit', 'Хватит черновика', 'تكفي نسخة أولى'),
'tl2.draft.s': ('לעשות גרסה „לא מושלמת” בכוונה', 'Make an “imperfect” version on purpose', 'Produire volontairement une version «\xa0imparfaite\xa0»', 'Нарочно сделать «неидеальную» версию', '{اصنع|اصنعي} نسخة «غير مثالية» عن قصد'),
'tl2.draft.w': ('מתוך פחד מכישלון מחכים לגרסה מושלמת, ולכן לא מתחילים. גרסה ראשונה רק צריכה להיות קיימת. משפרים אחר כך.', 'Fear of failure makes us wait for a perfect version, so we never start. A first draft only has to exist. You improve it later.', "Par peur d'échouer, on attend la version parfaite… et on ne commence jamais. Un premier jet n'a qu'à exister\xa0: on l'améliorera ensuite.", 'Из страха неудачи мы ждём идеальной версии — и так и не начинаем. Черновику достаточно просто быть. Улучшать — потом.', 'خوفاً من الفشل ننتظر النسخة المثالية، فلا نبدأ أبداً. النسخة الأولى يكفي أن توجد، ونحسّنها لاحقاً.'),
'tl2.draft.1': ('לבחור את הדבר שמפחיד להתחיל', "Pick the thing you're scared to start", "Choisir la tâche qu'on redoute de commencer", 'Выбрать дело, которое страшно начинать', '{اختر|اختاري} الشيء الذي {تخاف|تخافين} أن {تبدأه|تبدئيه}'),
'tl2.draft.2': ('10 דקות: לעשות גרסה ראשונה, גם אם היא לא טובה', "10 minutes: make a first version, even if it isn't good", '10 minutes\xa0: faire une première version, même mauvaise', '10 минут: сделать первую версию, даже если она плохая', '10 دقائق: {اصنع|اصنعي} نسخة أولى ولو لم تكن جيدة'),
'tl2.draft.3': ('לומר לעצמי: „התחלתי. זה מה שחשוב.”', "Tell yourself: “I started. That's what counts.”", "Me dire\xa0: «\xa0J'ai commencé. C'est ça qui compte.\xa0»", 'Сказать себе: «Я начал{|а}. Это главное».', '{قل|قولي} لنفسك: «بدأت. هذا هو المهم.»'),
}
