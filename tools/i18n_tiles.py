# -*- coding: utf-8 -*-
"""What the app is for, said plainly; tools as tiles with their minutes;
"I have 2 / 5 / 10 minutes"; the tool of the day; a minute of attention.
Order of tuple values: he, en, fr, ru, ar
"""

TILES = {
'pu.how': ('איך? ארבעה צעדים קטנים ביום, וכלים לנהל את היומיום מראש.', 'How? Four small steps a day, and tools to manage your day ahead of time.', 'Comment\xa0? Quatre petites étapes par jour, et des outils pour gérer le quotidien en amont.', 'Как? Четыре маленьких шага в день и инструменты, чтобы заранее выстраивать свой день.', 'كيف؟ أربع خطوات صغيرة يومياً، وأدوات لإدارة يومك مسبقاً.'),
'tr.0.t': ('מה זה Proacty?', "What's Proacty?", "Qu'est-ce que Proacty\xa0?", 'Что такое Proacty?', 'ما هو Proacty؟'),
'tr.0.b': ('כמה דקות ביום, כדי להוביל את עצמי במקום להיגרר. ארבעה צעדים קטנים ביום, וכלים קצרים לנהל את היומיום מראש.', 'A few minutes a day to lead myself, instead of being dragged along. Four small steps a day, and short tools to manage your day ahead of time.', 'Quelques minutes pour diriger ma vie plutôt que de la subir. Quatre petites étapes par jour, et de courts outils pour gérer le quotidien en amont.', 'Несколько минут в день, чтобы управлять собой, а не плыть по течению. Четыре маленьких шага в день и короткие инструменты, чтобы заранее выстраивать свой день.', 'دقائق قليلة في اليوم لأقود نفسي بدل أن أنجرف مع التيار. أربع خطوات صغيرة يومياً، وأدوات قصيرة لإدارة يومك مسبقاً.'),

# ---- I have … minutes ----
'tm.have': ('יש לי:', 'I have:', "J'ai devant moi\xa0:", 'У меня есть:', 'لديّ:'),
'tm.m':     ('{n} דקות', '{n} minutes', '{n} minutes', '{n} минут', '{n} دقائق'),
'tm.res': ('כלים שלוקחים עד {n} דקות:', 'Tools that take up to {n} minutes:', 'Outils de {n} minutes maximum\xa0:', 'Инструменты до {n} минут:', 'أدوات تستغرق حتى {n} دقائق:'),

# ---- the tool of the day ----
'tod.t':     ('הכלי של היום', 'Tool of the day', 'L\'outil du jour', 'Инструмент дня', 'أداة اليوم'),
'tod.try':   ('לנסות עכשיו', 'Try it now', 'Essayer maintenant', 'Попробовать', 'جرّبها الآن'),
'tod.other': ('כלי אחר', 'Another tool', 'Un autre outil', 'Другой', 'أداة أخرى'),
'tod.liked': ('עזר לך בעבר 👍', 'Helped you before 👍', 'T\'a déjà aidé 👍', 'Уже помогал тебе 👍', 'ساعدك من قبل 👍'),

# ---- a minute of attention ----
'tl2.mind.t': ('דקה של קשיבות', 'A mindful minute', 'Une minute de pleine conscience', 'Минута осознанности', 'دقيقة يقظة ذهنية'),
'tl2.mind.s': ('חוש אחד, דקה אחת, נוכחות ברגע', 'One sense, one minute, here and now', 'Un sens, une minute, dans le moment présent', 'Одно ощущение, одна минута, в настоящем моменте', 'حاسّة واحدة، دقيقة واحدة، في اللحظة الراهنة'),
'tl2.mind.w': ('כשמתמקדים בחוש אחד, המחשבות שרצות נרגעות, והקשב חוזר לרגע הנוכחי. דקה מספיקה כדי להרגיש את ההבדל.', 'Focusing on one sense calms racing thoughts and brings your attention back to the present moment. One minute is enough to feel the difference.', "Se concentrer sur un seul sens apaise les pensées qui s'emballent et ramène l'attention au moment présent. Une minute suffit pour sentir la différence.", 'Когда сосредотачиваешься на одном ощущении, мысли перестают метаться, а внимание возвращается в настоящий момент. Минуты хватит, чтобы почувствовать разницу.', 'حين تركّز على حاسّة واحدة تهدأ الأفكار المتسارعة ويعود الانتباه إلى اللحظة الراهنة. دقيقة تكفي لتشعر بالفرق.'),
'tl2.mind.1': ('לבחור חוש אחד', 'Choose one sense', 'Choisir un sens', 'Выбрать один орган чувств', 'اختر حاسّة واحدة'),
'tl2.mind.2': ('להפעיל את הטיימר ולהתמקד רק בו', 'Start the timer and focus only on it', 'Lancer le minuteur et se concentrer uniquement sur ce sens', 'Запустить таймер и сосредоточиться только на нём', 'شغّل المؤقّت وركّز عليها فقط'),
'tl2.mind.3': ('כשהמחשבות נודדות, לחזור בעדינות לחוש', 'When thoughts wander, gently come back to the sense', "Quand l'esprit vagabonde, revenir doucement à ce sens", 'Когда мысли убегают, мягко вернуться к ощущению', 'حين تشرد الأفكار، عُد بلطف إلى الحاسّة'),
'tl2.mind.pick': ('באיזה חוש?', 'Which sense?', 'Quel sens\xa0?', 'Какой орган чувств?', 'أيّ حاسّة؟'),
'ms.ear':   ('👂 שמיעה', '👂 Hearing', '👂 L\'ouïe', '👂 Слух', '👂 السمع'),
'ms.feet':  ('🦶 מגע', '🦶 Touch', '🦶 Le toucher', '🦶 Осязание', '🦶 اللمس'),
'ms.taste': ('🍵 טעם', '🍵 Taste', '🍵 Le goût', '🍵 Вкус', '🍵 التذوّق'),
'ms.eye':   ('👀 ראייה', '👀 Sight', '👀 La vue', '👀 Зрение', '👀 النظر'),
'ms.ear.i': ('לעצום עיניים ולהקשיב לכל הצלילים, מהרחוק ביותר ועד הקרוב ביותר. רק לשמוע, בלי לשפוט.', 'Close your eyes and listen to every sound, from the farthest to the nearest. Just listen, without judging.', 'Fermer les yeux et écouter tous les sons, du plus lointain au plus proche. Juste entendre, sans juger.', 'Закрыть глаза и слушать все звуки, от самого далёкого до самого близкого. Просто слышать, не оценивая.', '{أغمض|أغمضي} عينيك {واستمع|واستمعي} إلى كل الأصوات، من الأبعد إلى الأقرب. {استمع|استمعي} فقط دون إصدار أحكام.'),
'ms.feet.i': ('להרגיש את כפות הרגליים על הרצפה: החום, הלחץ, המגע. אחר כך את הידיים, ואת הגב על הכיסא.', 'Feel your feet on the floor: the warmth, the pressure, the contact. Then your hands, and your back against the chair.', 'Sentir les pieds sur le sol\xa0: la chaleur, la pression, le contact. Puis les mains, et le dos contre la chaise.', 'Почувствовать стопы на полу: тепло, давление, касание. Потом — ладони и то, как спина касается стула.', 'اشعر بقدميك على الأرض: الدفء، الضغط، التلامس. ثم بيديك، وبظهرك على الكرسي.'),
'ms.taste.i': ('לקחת ביס קטן או לגימה, ולטעום לאט מאוד: הטעם, המרקם, החום. כאילו טועמים בפעם הראשונה.', 'Take a small bite or sip, and taste very slowly: the flavor, the texture, the temperature. As if tasting it for the first time.', 'Prendre une petite bouchée ou une gorgée, et goûter très lentement\xa0: la saveur, la texture, la température. Comme pour la première fois.', 'Взять маленький кусочек или глоток и пробовать очень медленно: вкус, текстуру, температуру. Как будто в первый раз.', 'خذ قضمة صغيرة أو رشفة، وتذوّق ببطء شديد: الطعم، القوام، الحرارة. كأنك تتذوّق للمرة الأولى.'),
'ms.eye.i': ('לבחור חפץ אחד ולהתבונן בו כאילו רואים אותו בפעם הראשונה: הצבעים, הצורה, האור, הצל.', 'Pick one object and look at it as if seeing it for the first time: the colors, the shape, the light, the shadow.', "Choisir un objet et le regarder comme pour la première fois\xa0: les couleurs, la forme, la lumière, l'ombre.", 'Выбрать один предмет и смотреть на него, будто видишь впервые: цвета, форму, свет, тень.', 'اختر شيئاً واحداً وتأمّله كأنك تراه أول مرة: الألوان، الشكل، الضوء، الظل.'),
'tm.min': ('דקות', 'min', 'min', 'мин', 'دقائق'),
'pr.tools': ('כלים', 'Tools', 'Outils', 'Инструменты', 'أدوات'),
'pr.games.s': ('משחקים קצרים לתרגול הצעד, בכיף', 'Short, fun games to practice this step', "De petits jeux pour travailler cette étape en s'amusant", 'Короткие игры, чтобы тренировать этот шаг играючи', 'ألعاب قصيرة لتمرين هذه الخطوة بمتعة'),
'pr.game':  ('משחק', 'Game', 'Jeu', 'Игра', 'لعبة'),

# ---- tables: building and ticking ----
'trk.mode.build': ('בנייה', 'Build', 'Construire', 'Создание', 'بناء'),
'trk.mode.mark': ('סימון', 'Tick', 'Cocher', 'Отметки', 'تأشير'),
'trk.b.title': ('מה בניתי עד עכשיו:', 'What I have built so far:', "Ce que j'ai construit jusqu'ici\xa0:", 'Что я уже составил{|а}:', 'ما بنيته حتى الآن:'),
'trk.b.empty': ('עוד אין כלום. מתחילים במטרה ראשית, ומתחתיה כותבים יעדים קטנים שמסמנים כל יום.', 'Nothing yet. Start with a main goal, then write small targets under it to tick every day.', "Rien pour l'instant. Commence par un objectif principal, puis ajoute en dessous de petites cibles à cocher chaque jour.", 'Пока пусто. Начни с главной цели, а под ней запиши маленькие шаги, которые будешь отмечать каждый день.', 'لا شيء بعد. ابدأ بهدف رئيسي، ثم اكتب تحته أهدافاً صغيرة تضع عليها ✓ كل يوم.'),
'trk.b.head':     ('מטרה ראשית', 'Main goal', 'Objectif principal', 'Главная цель', 'الهدف الرئيسي'),
'trk.b.head.ph': ('למשל: יותר תנועה', 'For example: more movement', 'Par exemple\xa0: bouger plus', 'Например: больше движения', 'مثلاً: حركة أكثر'),
'trk.b.sub': ('יעד קונקרטי מתחתיה: מה, כמה, מתי', 'A concrete target under it: what, how much, when', 'En dessous, une cible concrète\xa0: quoi, combien, quand', 'Конкретный шаг под ней: что, сколько, когда', 'هدف ملموس تحته: ماذا، كم، متى'),
'trk.b.done': ('סיימתי, לטבלה', 'Done, go to the tracker', 'Terminé, voir le tableau', 'Готово, к таблице', 'انتهيت، إلى الجدول'),
'trk.b.edit': ('לערוך את הטבלה', 'Edit the tracker', 'Modifier le tableau', 'Изменить таблицу', 'عدّل الجدول'),
'trk.b.head2': ('מטרה ראשית נוספת', 'Another main goal', 'Un autre objectif principal', 'Ещё одна главная цель', 'هدف رئيسي آخر'),
'trk.b.prev': ('ככה תיראה הטבלה:', 'This is how the tracker will look:', 'Voici à quoi ressemblera le tableau\xa0:', 'Так будет выглядеть таблица:', 'هكذا سيبدو الجدول:'),
'rk.liked': ('👍 עזר לך', '👍 Helped you', '👍 T\'a aidé', '👍 Помогло тебе', '👍 ساعدك'),

# ---- the app's colours ----
'th.acc.ocean': ('ים', 'Ocean', 'Océan', 'Океан', 'محيط'),
'th.acc.plum':  ('שזיף', 'Plum', 'Prune', 'Слива', 'برقوق'),
'col.t': ('צבעי האפליקציה', 'App colors', "Couleurs de l'appli", 'Цвета приложения', 'ألوان التطبيق'),
'col.s': ('בוחרים צבע ומצב תצוגה. השינוי מיידי.', 'Pick a color and a display mode. It changes at once.', "Choisis une couleur et un mode d'affichage. Le changement est immédiat.", 'Выбери цвет и тему. Всё меняется сразу.', 'اختر لوناً ووضع عرض. يتغيّر فوراً.'),
'col.light': ('בהיר', 'Light', 'Clair', 'Светлая', 'فاتح'),
'col.dark':  ('כהה', 'Dark', 'Sombre', 'Тёмная', 'داكن'),
'hd.for': ('כלים בשבילך:', 'Tools for you:', 'Des outils pour toi\xa0:', 'Инструменты для тебя:', 'أدوات لك:'),
}
