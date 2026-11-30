# -*- coding: utf-8 -*-
"""What the app is for, said plainly; tools as tiles with their minutes;
"I have 2 / 5 / 10 minutes"; the tool of the day; a minute of attention.
Order of tuple values: he, en, fr, ru, ar
"""

TILES = {
'pu.how':   ('איך? ארבעה צעדים קטנים ביום, וכלים לרגעים שקשה בהם.', 'How? Four small steps a day, and tools for the hard moments.',
             'Comment ? Quatre petits pas par jour, et des outils pour les moments difficiles.', 'Как? Четыре маленьких шага в день и инструменты для трудных минут.',
             'كيف؟ أربع خطوات صغيرة يومياً، وأدوات للحظات الصعبة.'),
'tr.0.t':   ('מה זה Proacty?', 'What is Proacty?', 'Qu\'est-ce que Proacty ?', 'Что такое Proacty?', 'ما هو Proacty؟'),
'tr.0.b': ('כמה דקות ביום, כדי להוביל את עצמי במקום להיגרר. ארבעה צעדים קטנים ביום, וכלים קצרים לרגעים שקשה בהם.', 'A few minutes a day to lead myself, instead of being dragged along. Four small steps a day, and short tools for the hard moments.', 'Quelques minutes pour diriger ma vie plutôt que de la subir. Quatre petits pas par jour, et de courts outils pour les moments difficiles.', 'Несколько минут в день, чтобы вести себя самому, а не плыть по течению. Четыре маленьких шага в день и короткие инструменты для трудных минут.', 'دقائق قليلة في اليوم لأقود نفسي بدل أن أنجرّ. أربع خطوات صغيرة يومياً، وأدوات قصيرة للحظات الصعبة.'),

# ---- I have … minutes ----
'tm.have':  ('יש לי:', 'I have:', 'J\'ai :', 'У меня есть:', 'لديّ:'),
'tm.m':     ('{n} דקות', '{n} minutes', '{n} minutes', '{n} минут', '{n} دقائق'),
'tm.res':   ('כלים שלוקחים עד {n} דקות:', 'Tools that take up to {n} minutes:', 'Outils de {n} minutes maximum :', 'Инструменты до {n} минут:', 'أدوات تستغرق حتى {n} دقائق:'),

# ---- the tool of the day ----
'tod.t':     ('הכלי של היום', 'Tool of the day', 'L\'outil du jour', 'Инструмент дня', 'أداة اليوم'),
'tod.try':   ('לנסות עכשיו', 'Try it now', 'Essayer maintenant', 'Попробовать', 'جرّبها الآن'),
'tod.other': ('כלי אחר', 'Another tool', 'Un autre outil', 'Другой', 'أداة أخرى'),
'tod.liked': ('עזר לך בעבר 👍', 'Helped you before 👍', 'T\'a déjà aidé 👍', 'Уже помогал тебе 👍', 'ساعدك من قبل 👍'),

# ---- a minute of attention ----
'tl2.mind.t': ('דקה של קשיבות', 'A mindful minute', 'Une minute de pleine conscience', 'Минута осознанности', 'دقيقة يقظة ذهنية'),
'tl2.mind.s': ('חוש אחד, דקה אחת, כאן ועכשיו', 'One sense, one minute, here and now', 'Un sens, une minute, ici et maintenant', 'Одно чувство, одна минута, здесь и сейчас', 'حاسّة واحدة، دقيقة واحدة، هنا والآن'),
'tl2.mind.w': ('כשמתמקדים בחוש אחד, המחשבות שרצות נרגעות, והגוף חוזר להווה. דקה מספיקה כדי להרגיש את ההבדל.',
               'Focusing on one sense calms racing thoughts and brings the body back to the present. One minute is enough to feel the difference.',
               'Se concentrer sur un seul sens calme les pensées qui courent et ramène le corps au présent. Une minute suffit pour sentir la différence.',
               'Когда сосредотачиваешься на одном чувстве, бегущие мысли успокаиваются, и тело возвращается в настоящее. Минуты хватит, чтобы почувствовать разницу.',
               'حين تركّز على حاسّة واحدة تهدأ الأفكار المتسارعة ويعود الجسم إلى الحاضر. دقيقة تكفي لتشعر بالفرق.'),
'tl2.mind.1': ('לבחור חוש אחד', 'Choose one sense', 'Choisir un sens', 'Выбрать одно чувство', 'اختر حاسّة واحدة'),
'tl2.mind.2': ('להפעיל את הטיימר ולהתמקד רק בו', 'Start the timer and focus only on it', 'Lancer le minuteur et ne se concentrer que sur lui', 'Запустить таймер и сосредоточиться только на нём', 'شغّل المؤقّت وركّز عليها فقط'),
'tl2.mind.3': ('כשהמחשבות בורחות, לחזור בעדינות לחוש', 'When thoughts wander, gently come back to the sense', 'Quand les pensées s\'échappent, revenir doucement au sens', 'Когда мысли убегают, мягко вернуться к ощущению', 'حين تشرد الأفكار، عُد بلطف إلى الحاسّة'),
'tl2.mind.pick': ('באיזה חוש?', 'Which sense?', 'Quel sens ?', 'Какое чувство?', 'أيّ حاسّة؟'),
'ms.ear':   ('👂 שמיעה', '👂 Hearing', '👂 L\'ouïe', '👂 Слух', '👂 السمع'),
'ms.feet':  ('🦶 מגע', '🦶 Touch', '🦶 Le toucher', '🦶 Осязание', '🦶 اللمس'),
'ms.taste': ('🍵 טעם', '🍵 Taste', '🍵 Le goût', '🍵 Вкус', '🍵 التذوّق'),
'ms.eye':   ('👀 ראייה', '👀 Sight', '👀 La vue', '👀 Зрение', '👀 النظر'),
'ms.ear.i': ('לעצום עיניים ולהקשיב לכל הצלילים, מהרחוק ביותר ועד הקרוב ביותר. רק לשמוע, בלי לשפוט.',
             'Close your eyes and listen to every sound, from the farthest to the nearest. Just hear, without judging.',
             'Fermer les yeux et écouter tous les sons, du plus lointain au plus proche. Juste entendre, sans juger.',
             'Закрыть глаза и слушать все звуки, от самого далёкого до самого близкого. Просто слышать, не оценивая.',
             'أغمض عينيك واستمع إلى كل الأصوات، من الأبعد إلى الأقرب. استمع فقط دون حكم.'),
'ms.feet.i':('להרגיש את כפות הרגליים על הרצפה: החום, הלחץ, המגע. אחר כך את הידיים, ואת הגב על הכיסא.',
             'Feel your feet on the floor: the warmth, the pressure, the contact. Then your hands, and your back against the chair.',
             'Sentir tes pieds sur le sol : la chaleur, la pression, le contact. Puis tes mains, et ton dos contre la chaise.',
             'Почувствовать стопы на полу: тепло, давление, касание. Потом ладони и спину на стуле.',
             'اشعر بقدميك على الأرض: الدفء، الضغط، اللمس. ثم يديك، وظهرك على الكرسي.'),
'ms.taste.i':('לקחת ביס קטן או לגימה, ולטעום לאט מאוד: הטעם, המרקם, החום. כאילו טועמים בפעם הראשונה.',
             'Take a small bite or sip, and taste very slowly: the flavour, the texture, the temperature. As if tasting it for the first time.',
             'Prendre une petite bouchée ou une gorgée, et goûter très lentement : la saveur, la texture, la température. Comme pour la première fois.',
             'Взять маленький кусочек или глоток и пробовать очень медленно: вкус, текстуру, температуру. Как будто в первый раз.',
             'خذ قضمة صغيرة أو رشفة، وتذوّق ببطء شديد: الطعم، القوام، الحرارة. كأنك تتذوّق للمرة الأولى.'),
'ms.eye.i': ('לבחור חפץ אחד ולהתבונן בו כאילו רואים אותו בפעם הראשונה: הצבעים, הצורה, האור, הצל.',
             'Pick one object and look at it as if seeing it for the first time: the colours, the shape, the light, the shadow.',
             'Choisir un objet et le regarder comme pour la première fois : les couleurs, la forme, la lumière, l\'ombre.',
             'Выбрать один предмет и смотреть на него, будто видишь впервые: цвета, форма, свет, тень.',
             'اختر شيئاً واحداً وتأمّله كأنك تراه أول مرة: الألوان، الشكل، الضوء، الظل.'),
'tm.min': ('דקות', 'min', 'min', 'мин', 'دقائق'),
'pr.tools': ('כלים', 'Tools', 'Outils', 'Инструменты', 'أدوات'),
'pr.games.s': ('משחקים קצרים לתרגול הצעד, בכיף', 'Short games to practise this step, for fun', 'De petits jeux pour pratiquer ce pas, en s\'amusant', 'Короткие игры для этого шага, в удовольствие', 'ألعاب قصيرة لتمرين هذه الخطوة بمتعة'),
'pr.game':  ('משחק', 'Game', 'Jeu', 'Игра', 'لعبة'),

# ---- tables: building and ticking ----
'trk.mode.build': ('בנייה', 'Build', 'Construire', 'Создать', 'بناء'),
'trk.mode.mark':  ('סימון', 'Tick', 'Cocher', 'Отмечать', 'تعليم'),
'trk.b.title':    ('מה בניתי עד עכשיו:', 'What I have built so far:', 'Ce que j\'ai construit jusqu\'ici :', 'Что я уже построил:', 'ما بنيته حتى الآن:'),
'trk.b.empty':    ('עוד אין כלום. מתחילים במטרה ראשית, ומתחתיה כותבים יעדים קטנים שמסמנים כל יום.', 'Nothing yet. Start with a main goal, then write small targets under it to tick every day.',
                   'Rien pour l\'instant. Commence par un objectif principal, puis écris dessous de petites cibles à cocher chaque jour.',
                   'Пока пусто. Начни с главной цели, а под ней запиши маленькие шаги, которые отмечаешь каждый день.',
                   'لا شيء بعد. ابدأ بهدف رئيسي، ثم اكتب تحته أهدافاً صغيرة تعلّمها كل يوم.'),
'trk.b.head':     ('מטרה ראשית', 'Main goal', 'Objectif principal', 'Главная цель', 'الهدف الرئيسي'),
'trk.b.head.ph':  ('למשל: יותר תנועה', 'For example: more movement', 'Par exemple : bouger plus', 'Например: больше движения', 'مثلاً: حركة أكثر'),
'trk.b.sub':      ('יעד קונקרטי מתחתיה: מה, כמה, מתי', 'A concrete target under it: what, how much, when', 'Une cible concrète dessous : quoi, combien, quand', 'Конкретный шаг под ней: что, сколько, когда', 'هدف ملموس تحته: ماذا، كم، متى'),
'trk.b.done':     ('סיימתי, לטבלה', 'Done, to the table', 'Terminé, vers le tableau', 'Готово, к таблице', 'انتهيت، إلى الجدول'),
'trk.b.edit':     ('לערוך את הטבלה', 'Edit the table', 'Modifier le tableau', 'Изменить таблицу', 'عدّل الجدول'),
'trk.b.head2': ('מטרה ראשית נוספת', 'Another main goal', 'Un autre objectif principal', 'Ещё одна главная цель', 'هدف رئيسي آخر'),
'trk.b.prev': ('ככה תיראה הטבלה:', 'This is how the table will look:', 'Voici à quoi ressemblera le tableau :', 'Так будет выглядеть таблица:', 'هكذا سيبدو الجدول:'),
'rk.liked': ('👍 עזר לך', '👍 Helped you', '👍 T\'a aidé', '👍 Помогло тебе', '👍 ساعدك'),

# ---- the app's colours ----
'th.acc.ocean': ('ים', 'Ocean', 'Océan', 'Океан', 'محيط'),
'th.acc.plum':  ('שזיף', 'Plum', 'Prune', 'Слива', 'برقوق'),
'col.t':     ('צבעי האפליקציה', 'App colours', 'Couleurs de l\'appli', 'Цвета приложения', 'ألوان التطبيق'),
'col.s':     ('בוחרים צבע ומצב תצוגה. השינוי מיידי.', 'Pick a colour and a display mode. It changes at once.', 'Choisis une couleur et un mode d\'affichage. Le changement est immédiat.',
              'Выбери цвет и тему. Всё меняется сразу.', 'اختر لوناً ووضع عرض. يتغيّر فوراً.'),
'col.light': ('בהיר', 'Light', 'Clair', 'Светлая', 'فاتح'),
'col.dark':  ('כהה', 'Dark', 'Sombre', 'Тёмная', 'داكن'),
'hd.for':    ('כלים בשבילך:', 'Tools for you:', 'Des outils pour toi :', 'Инструменты для тебя:', 'أدوات لك:'),
}
