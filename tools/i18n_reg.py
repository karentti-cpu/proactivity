# -*- coding: utf-8 -*-
"""Emotional regulation, made visible: the Pause step's name, and six short
tools for a stormy moment (grounding, STOP, naming the feeling, moving, the
feelings thermometer, a calm box).
Order of tuple values: he, en, fr, ru, ar
"""

REG = {
'vb.pause.t': ('לעצור · ויסות רגשי', 'Pause · emotional regulation', 'Pause · régulation émotionnelle', 'Пауза · саморегуляция', 'توقّف · تنظيم المشاعر'),
'hd.strong': ('🌋 רגש חזק מדי', "🌋 A feeling that's too strong", '🌋 Une émotion trop forte', '🌋 Слишком сильное чувство', '🌋 شعور قويّ جداً'),

# ---- \u20665\u20114\u20113\u20112\u20111\u2069 ----
'tl2.ground.t': ('חיבור להווה דרך החושים', 'Grounding through the senses (\u20665‑4‑3‑2‑1\u2069)', 'Ancrage par les sens (\u20665‑4‑3‑2‑1\u2069)', 'Заземление через органы чувств (\u20665‑4‑3‑2‑1\u2069)', 'التأريض عبر الحواس (\u20665‑4‑3‑2‑1\u2069)'),
'tl2.ground.s': ('\u20665‑4‑3‑2‑1\u2069: חוש אחרי חוש, לכאן ועכשיו', '\u20665‑4‑3‑2‑1\u2069: sense by sense, back to the here and now', '\u20665‑4‑3‑2‑1\u2069\xa0: sens après sens, revenir ici et maintenant', '\u20665‑4‑3‑2‑1\u2069: по органам чувств — в «здесь и сейчас»', '\u20665‑4‑3‑2‑1\u2069: حاسّة بعد حاسّة، عودة إلى هنا والآن'),
'tl2.ground.w': ('תרגיל קרקוע מוכר: כשהרגש סוחף, הראש רץ קדימה או אחורה. החושים מחזירים אותו להווה, והגוף נרגע.', 'When a feeling sweeps you away, your mind races ahead or back. The senses bring it back to the present, and the body calms down.', "Quand une émotion t'emporte, ton esprit s'échappe vers le passé ou l'avenir. Les sens le ramènent au présent, et le corps s'apaise.", 'Когда чувство захлёстывает, мысли бегут вперёд или назад. Ощущения возвращают в настоящее, и тело успокаивается.', 'حين يجرفك الشعور، يسبقك ذهنك إلى ما سيأتي أو يعود إلى ما مضى. الحواس تعيده إلى الحاضر، فيهدأ الجسم.'),
'tl2.ground.1': ('לעבור חוש אחרי חוש, לאט', 'Go sense by sense, slowly', "Passer d'un sens à l'autre, lentement", 'Медленно, по одному органу чувств за раз', '{انتقل|انتقلي} من حاسّة إلى أخرى ببطء'),
'tl2.ground.2': ('לומר בלב, או בקול, כל דבר שמוצאים', 'Name each thing you find, silently or out loud', 'Nommer chaque chose trouvée, dans ta tête ou à voix haute', 'Называть каждую найденную вещь — про себя или вслух', '{سمِّ|سمّي} كل شيء {تجده|تجدينه}، في سرّك أو بصوت عالٍ'),
'tl2.ground.3': ('בסוף, נשימה אחת עמוקה', 'At the end, one deep breath', 'À la fin, une grande respiration', 'В конце — один глубокий вдох', 'في النهاية، نفَس عميق واحد'),
'tl2.g.5': ('5 דברים שאני רואה', '5 things I can see', '5 choses que je vois', '5 вещей, которые я вижу', '5 أشياء أراها'),
'tl2.g.4': ('4 דברים שאני יכול{|ה} לגעת בהם', '4 things I can touch', '4 choses que je peux toucher', '4 вещи, которых я могу коснуться', '4 أشياء أستطيع لمسها'),
'tl2.g.3': ('3 דברים שאני שומע{|ת}', '3 things I can hear', '3 choses que j\'entends', '3 звука, которые я слышу', '3 أشياء أسمعها'),
'tl2.g.2': ('2 דברים שאני מריח{|ה}', '2 things I can smell', '2 choses que je sens', '2 запаха, которые я чувствую', 'شيئان أشمّهما'),
'tl2.g.1': ('דבר אחד שאני טועם{|ת}, או נשימה עמוקה', '1 thing I can taste, or one deep breath', '1 chose que je goûte, ou une grande respiration', '1 вкус, который я чувствую, или один глубокий вдох', 'شيء واحد أتذوّقه، أو نفَس عميق'),
'tl2.g.h': ('להרגיש את האוויר, את הבגד, את הכיסא. אין תשובה לא נכונה.', "You can touch the air, your clothes, the chair. There's no wrong answer.", "Touche l'air, tes vêtements, la chaise\xa0: il n'y a pas de mauvaise réponse.", 'Воздух, одежда, стул — неправильных ответов нет.', 'الهواء، الملابس، الكرسي: لا توجد إجابة خاطئة.'),

# ---- STOP ----
'tl2.stop.t': ('עצור (STOP, קשיבות)', 'STOP (mindfulness)', 'STOP (pleine conscience)', 'СТОП (осознанность)', 'قِف (STOP، اليقظة الذهنية)'),
'tl2.stop.s': ('ארבעה צעדים לפני שמגיבים', 'Four steps before you react', 'Quatre étapes avant de réagir', 'Четыре шага перед реакцией', 'أربع خطوات قبل أن {تردّ|تردّي}'),
'tl2.stop.w': ('בין מה שקרה לבין התגובה יש רווח קטן. ארבעת הצעדים מגדילים אותו, ובתוכו אפשר לבחור.', "Between what happens and how you react there's a small gap. These four steps widen it, and inside it you can choose.", "Entre ce qui arrive et notre réaction, il y a un espace, celui dont parlait Viktor Frankl. Ces quatre étapes l'élargissent\xa0: c'est dans cet espace que l'on choisit.", 'Между событием и реакцией есть маленький промежуток. Эти четыре шага расширяют его, и в нём можно выбрать.', 'بين ما حدث وردّ الفعل مساحة صغيرة. هذه الخطوات الأربع توسّعها، وفيها يمكنك أن تختار.'),
'tl2.stop.1': ('לעצור את מה שעושים', "Stop what you're doing", "Interrompre ce qu'on fait", 'Остановить то, что делаешь', '{أوقف|أوقفي} ما {تفعله|تفعلينه}'),
'tl2.stop.2': ('לנשום ולשים לב לגוף, לרגש ולמחשבה', 'Breathe, and notice body, feeling and thought', "Respirer, et remarquer le corps, l'émotion et la pensée", 'Дышать и замечать тело, чувство и мысль', '{تنفّس|تنفّسي} {ولاحظ|ولاحظي} الجسم والشعور والفكرة'),
'tl2.stop.3': ('להמשיך, הפעם מבחירה', 'Carry on, this time by choice', 'Reprendre, cette fois par choix', 'Продолжить — на этот раз осознанно', '{تابع|تابعي}، هذه المرة باختيارك'),
'tl2.stop.p1': ('עוצרים', 'Stop', 'Stop', 'Стоп', '{قِف|قِفي}'),
'tl2.stop.b1': ('לעצור הכל לרגע. לא לענות, לא לכתוב, לא לזוז.', "Stop everything for a moment. Don't answer, write or move.", 'Tout arrêter un instant. Ne pas répondre, ne pas écrire, ne pas bouger.', 'Остановить всё на миг. Не отвечать, не писать, не двигаться.', '{أوقف|أوقفي} كل شيء لحظة. لا {تردّ|تردّي}، لا {تكتب|تكتبي}، لا {تتحرّك|تتحرّكي}.'),
'tl2.stop.p2': ('נושמים', 'Take a breath', 'Respire', 'Вдох', '{تنفّس|تنفّسي}'),
'tl2.stop.b2': ('שאיפה מהאף, ונשיפה ארוכה ואיטית מהפה.', 'Breathe in through your nose, then out long and slow through your mouth.', 'Inspirer par le nez, puis expirer longuement par la bouche.', 'Вдох носом и длинный медленный выдох ртом.', 'شهيق من الأنف، وزفير طويل وبطيء من الفم.'),
'tl2.stop.p3': ('שמים לב', 'Observe', 'Observe', 'Замечаем', '{لاحِظ|لاحِظي}'),
'tl2.stop.b3': ('מה קורה בגוף? איזה רגש יש פה? מה המחשבה שרצה בראש?', "What's happening in your body? What feeling is there? What thought is running through your head?", "Que se passe-t-il dans ton corps\xa0? Quelle émotion est là\xa0? Quelle pensée te traverse l'esprit\xa0?", 'Что происходит в теле? Какое это чувство? Какая мысль крутится?', 'ماذا يحدث في جسمك؟ أيّ شعور حاضر الآن؟ أيّ فكرة تتسارع في رأسك؟'),
'tl2.stop.p4': ('ממשיכים מבחירה', 'Proceed by choice', 'Poursuis par choix', 'Действуем осознанно', '{تابع|تابعي} باختيارك'),
'tl2.stop.b4': ('מה התגובה שאני רוצה לבחור עכשיו, כזו שאהיה גאה בה אחר כך?', "Which response do I want to choose now, one I'll be proud of later?", 'Quelle réaction choisir maintenant, pour en être fier{|e} plus tard\xa0?', 'Какую реакцию я хочу выбрать сейчас — такую, которой потом буду гордиться?', 'ما الردّ الذي أريد أن أختاره الآن، ردّاً أفخر به لاحقاً؟'),

# ---- name the feeling ----
'tl2.name.t': ('לתת שם לרגש', 'Name it to tame it', "Nommer l'émotion", 'Назвать чувство', '{سمِّ|سمّي} الشعور'),
'tl2.name.s': ('כשנותנים לרגש שם, הוא נחלש קצת', 'Naming a feeling softens it a little', "Nommer une émotion l'apaise déjà un peu", 'Названное чувство немного слабеет', 'تسمية الشعور تخفّفه قليلاً'),
'tl2.name.w': ('מחקרים על „תיוג רגשי” (מתיו ליברמן) מראים שכשנותנים לרגש שם, עוצמתו יורדת. רגש עם שם קל יותר לווסת.', 'Research on affect labelling (Matthew Lieberman) shows that putting a feeling into words lowers its intensity. A named feeling is easier to regulate.', "Les recherches sur l'étiquetage affectif (Matthew Lieberman) montrent que mettre des mots sur une émotion en réduit l'intensité. Une émotion nommée devient plus facile à réguler.", 'Исследования «аффективной маркировки» (Мэттью Либерман) показывают: когда называешь чувство словами, его сила снижается. Названное чувство легче регулировать.', 'تُظهر أبحاث «تسمية المشاعر» (ماثيو ليبرمان) أن وضع الشعور في كلمات يخفّف شدّته. والشعور الذي له اسم أسهل في التنظيم.'),
'tl2.name.1': ('לבחור את הרגש הכי קרוב', 'Pick the closest feeling', "Choisir l'émotion la plus proche", 'Выбрать самое близкое чувство', '{اختر|اختاري} الشعور الأقرب'),
'tl2.name.2': ('לקרוא את המשפט לאט, בלב או בקול', 'Read the sentence slowly, silently or out loud', 'Lire la phrase lentement, en silence ou à voix haute', 'Медленно прочитать фразу — про себя или вслух', '{اقرأ|اقرئي} الجملة ببطء، في سرّك أو بصوت عالٍ'),
'tl2.name.3': ('לשים לב מה השתנה, גם אם רק קצת', 'Notice what changed, even a little', 'Remarquer ce qui a changé, même un peu', 'Заметить, что изменилось, хоть немного', '{لاحظ|لاحظي} ما تغيّر ولو قليلاً'),
'tl2.name.say': ('אני מרגיש{|ה} {f}. זה בסדר להרגיש ככה. רגשות באים והולכים, ואני בוחר{|ת} מה לעשות.', "I feel {f}. It's okay to feel this way. Feelings come and go, and I choose what to do.", "Ce que je ressens\xa0: {f}. C'est normal de ressentir ça. Les émotions vont et viennent, et je choisis quoi faire.", 'Я чувствую: {f}. Это нормально. Чувства приходят и уходят, а что делать — выбираю я.', 'أشعر بـ{f}. لا بأس أن أشعر هكذا. المشاعر تأتي وتذهب، وأنا أختار ماذا أفعل.'),

# ---- move ----
'tl2.move.t': ('לזוז דקה', 'Move for a minute', 'Bouger une minute', 'Подвигаться минуту', '{تحرّك|تحرّكي} لمدة دقيقة'),
'tl2.move.s': ('לשחרר מתח מהגוף', 'Let the tension out of your body', 'Libérer la tension du corps', 'Выпустить напряжение из тела', '{أخرج|أخرجي} التوتّر من جسمك'),
'tl2.move.w': ('רגש חזק הוא גם אנרגיה בגוף. תנועה קצרה משחררת אותה, ואחר כך קל יותר לחשוב.', 'A strong feeling is also energy in the body. A short burst of movement releases it, and then thinking is easier.', "Une émotion forte, c'est aussi de l'énergie dans le corps. Un peu de mouvement la libère, et l'esprit s'éclaircit.", 'Сильное чувство — это ещё и энергия в теле. Короткая разминка её выпускает, и потом думать легче.', 'الشعور القوي هو أيضاً طاقة في الجسم. الحركة القصيرة تطلقها، وبعدها يسهل التفكير.'),
'tl2.move.1': ('לנער את הידיים ואת הרגליים', 'Shake out your hands and legs', 'Secouer les mains et les jambes', 'Потрясти руками и ногами', '{هُزّ|هُزّي} يديك ورجليك'),
'tl2.move.2': ('להימתח למעלה, ואז להתכופף למטה', 'Stretch up, then bend down', "S'étirer vers le ciel, puis se pencher en avant", 'Потянуться вверх, потом наклониться', '{تمدّد|تمدّدي} إلى الأعلى ثم {انحنِ|انحني}'),
'tl2.move.3': ('לקפוץ במקום, או ללכת מהר, עד שהטיימר נגמר', 'Jump on the spot, or walk fast, until the timer ends', "Sauter sur place, ou marcher vite, jusqu'à la fin du minuteur", 'Прыгать на месте или быстро ходить, пока не кончится таймер', '{اقفز|اقفزي} في مكانك أو {امشِ|امشي} بسرعة حتى ينتهي المؤقّت'),

# ---- the feelings thermometer ----
'tl2.therm.t': ('מדחום רגשות', 'Feelings thermometer', 'Thermomètre des émotions', 'Термометр чувств', 'مقياس المشاعر'),
'tl2.therm.s': ('כמה חזק הרגש עכשיו, מ־1 עד 5', 'How strong is the feeling now, from 1 to 5', "Évaluer l'intensité de l'émotion, de 1 à 5", 'Насколько сильно чувство сейчас, от 1 до 5', 'ما قوّة الشعور الآن من 1 إلى 5'),
'tl2.therm.w': ('כשיודעים כמה חזק הרגש, יודעים מה צריך: לפעמים מספיקה נשימה, ולפעמים קודם צריך להירגע.', 'Knowing how strong the feeling is tells you what you need: sometimes a breath is enough, sometimes you need to calm down first.', "Mesurer l'intensité de ton émotion t'indique ce dont tu as besoin\xa0: parfois une respiration suffit, parfois il faut d'abord retrouver le calme.", 'Зная силу чувства, понимаешь, что нужно: иногда хватит вдоха, а иногда сначала надо успокоиться.', 'معرفة قوّة الشعور تخبرك بما يلزمك: أحياناً يكفي نفَس، وأحياناً يلزم الهدوء أولاً.'),
'tl2.therm.1': ('לבדוק בגוף: כמה חזק זה עכשיו?', 'Check your body: how strong is it now?', 'Écouter son corps\xa0: quelle intensité maintenant\xa0?', 'Прислушаться к телу: насколько сильно чувство сейчас?', '{افحص|افحصي} جسمك: ما قوّة الشعور الآن؟'),
'tl2.therm.2': ('לבחור מספר', 'Choose a number', 'Choisir un chiffre', 'Выбрать число', '{اختر|اختاري} رقماً'),
'tl2.therm.3': ('לעשות את מה שמוצע', "Do what's suggested", 'Suivre la suggestion', 'Сделать то, что предложено', '{افعل|افعلي} ما يُقترح عليك'),
'tl2.therm.l1': ('רגוע', 'Calm', 'Calme', 'Спокойно', 'هادئ'),
'tl2.therm.l2': ('קצת', 'A little', 'Un peu', 'Немного', 'خفيف'),
'tl2.therm.l3': ('בינוני', 'Medium', 'Moyen', 'Средне', 'متوسّط'),
'tl2.therm.l4': ('חזק', 'Strong', 'Fort', 'Сильно', 'قويّ'),
'tl2.therm.l5': ('חזק מאוד', 'Very strong', 'Très fort', 'Очень сильно', 'قويّ جداً'),
'tl2.therm.a1': ('יופי. אפשר להמשיך ביום, ולשים לב אם משהו משתנה.', 'Great. You can carry on with your day, and notice if anything changes.', 'Super. Poursuis ta journée, en restant attenti{f|ve} à ce qui change.', 'Отлично. Можно продолжать день и следить, не изменится ли что-то.', 'رائع. يمكنك متابعة يومك وملاحظة أي تغيّر.'),
'tl2.therm.a2': ('לתת לרגש שם. לפעמים זה כל מה שצריך.', "Give the feeling a name. Sometimes that's all it takes.", "Nommer l'émotion. Parfois, ça suffit.", 'Назвать чувство. Иногда этого достаточно.', '{سمِّ|سمّي} الشعور. أحياناً هذا كل ما يلزم.'),
'tl2.therm.a3': ('נשימה של דקה, ואז לבחור מה לעשות.', 'A minute of breathing, then choose what to do.', 'Une minute de respiration, puis choisir quoi faire.', 'Минута дыхания, а потом выбрать, что делать.', 'دقيقة تنفّس، ثم {اختر|اختاري} ما {تفعله|تفعلينه}.'),
'tl2.therm.a4': ('קודם להירגע, ורק אחר כך להגיב. עצור (STOP) עוזר כאן.', 'Calm down first, and only then react. STOP helps here.', "D'abord se calmer, et seulement ensuite réagir. STOP peut aider.", 'Сначала успокоиться, и только потом реагировать. Здесь помогает СТОП.', '{اهدأ|اهدئي} أولاً، ثم {تصرّف|تصرّفي}. أداة «قِف» تساعد هنا.'),
'tl2.therm.a5': ('עכשיו רק להירגע. לא להחליט ולא לענות. \u20665‑4‑3‑2‑1\u2069, או משהו מקופסת ההרגעה.', "Now just calm down. Don't decide or answer anything. \u20665‑4‑3‑2‑1\u2069, or something from your calm-down box.", 'Maintenant, juste se calmer. Ne rien décider, ne pas répondre. \u20665‑4‑3‑2‑1\u2069, ou une idée de ta boîte à apaisement.', 'Сейчас только успокоиться. Ничего не решать и не отвечать. \u20665‑4‑3‑2‑1\u2069 или что-то из коробки спокойствия.', 'الآن {اهدأ|اهدئي} فقط. لا {تقرّر|تقرّري} ولا {تردّ|تردّي} على شيء. \u20665‑4‑3‑2‑1\u2069، أو شيء من صندوق الهدوء.'),

# ---- the calm box ----
'tl2.calmbox.t': ('קופסת הרגעה', 'Calm-down box', 'Boîte à apaisement', 'Коробка спокойствия', 'صندوق الهدوء'),
'tl2.calmbox.s': ('לבחור מראש מה עוזר לי להירגע', 'Choose in advance what helps me calm down', "Choisir à l'avance ce qui m'aide à me calmer", 'Заранее выбрать, что помогает успокоиться', '{اختر|اختاري} مسبقاً ما يساعدك على الهدوء'),
'tl2.calmbox.w': ('ברגע סוער קשה לחשוב מה עוזר. כשזה כבר כתוב, רק בוחרים.', "In a stormy moment it's hard to think of what helps. When it's already written down, you just pick.", "Dans la tempête, difficile de penser à ce qui aide. Quand c'est déjà écrit, il n'y a plus qu'à choisir.", 'В бурю трудно вспомнить, что помогает. Когда это уже записано, остаётся только выбрать.', 'في لحظة عاصفة يصعب التفكير فيما يساعد. حين يكون مكتوباً مسبقاً، يكفي أن {تختار|تختاري}.'),
'tl2.calmbox.1': ('לבחור כמה דברים שעוזרים לי, או לכתוב משלי', 'Pick a few things that help me, or write my own', "Choisir ce qui m'aide parmi les idées, ou écrire les miennes", 'Выбрать несколько вещей, которые помогают, или написать свои', '{اختر|اختاري} بضعة أشياء تساعدك، أو {اكتب|اكتبي} أشياءك الخاصة'),
'tl2.calmbox.2': ('הקופסה נשמרת כאן', 'The box is saved here', 'La boîte est enregistrée ici', 'Коробка сохраняется здесь', 'يُحفظ الصندوق هنا'),
'tl2.calmbox.3': ('ברגע קשה: לפתוח ולבחור אחד', 'In a hard moment: open it and pick one', "Dans un moment difficile\xa0: l'ouvrir et en choisir une", 'В трудную минуту — открыть и выбрать одно', 'في لحظة صعبة: {افتحه|افتحيه} {واختر|واختاري} شيئاً'),
'tl2.calmbox.mine': ('הקופסה שלי', 'My box', 'Ma boîte', 'Моя коробка', 'صندوقي'),
'tl2.calmbox.ph':   ('משהו שעוזר לי להירגע…', 'Something that helps me calm down…', 'Quelque chose qui m\'aide à me calmer…', 'Что-то, что помогает мне успокоиться…', 'شيء يساعدني على الهدوء…'),
'tl2.calmbox.empty': ('עוד ריקה. אפשר לבחור מההצעות או לכתוב משהו משלך.', 'Still empty. Pick from the ideas or write your own.', 'Encore vide. Choisis parmi les idées ou écris les tiennes.', 'Пока пусто. Выбери из идей или напиши своё.', 'ما زال فارغاً. {اختر|اختاري} من الأفكار أو {اكتب|اكتبي} فكرتك.'),
'tl2.calmbox.sg.k': ('🧸 לחבק בובה|💧 לשתות מים|🎨 לצייר|🎵 לשמוע שיר|🤗 לבקש חיבוק|🫧 לנשום כמו בועות', '🧸 Hug a teddy|💧 Drink water|🎨 Draw|🎵 Listen to a song|🤗 Ask for a hug|🫧 Breathe as if blowing bubbles', "🧸 Câliner une peluche|💧 Boire de l'eau|🎨 Dessiner|🎵 Écouter une chanson|🤗 Demander un câlin|🫧 Souffler comme pour faire des bulles", '🧸 Обнять игрушку|💧 Попить воды|🎨 Порисовать|🎵 Послушать песню|🤗 Попросить обнять|🫧 Дышать как пузыри', '🧸 أعانق دمية|💧 أشرب ماء|🎨 أرسم|🎵 أستمع إلى أغنية|🤗 أطلب حضناً|🫧 أتنفّس كالفقاعات'),
'tl2.calmbox.sg.t': ('🎧 מוזיקה באוזניות|🚶 הליכה קצרה|🚿 מקלחת|✍️ לכתוב מה אני {מרגיש|מרגישה}|📞 לדבר עם חבר|💧 לשתות מים', '🎧 Music on headphones|🚶 A short walk|🚿 A shower|✍️ Write what I feel|📞 Talk to a friend|💧 Drink water', "🎧 Musique au casque|🚶 Une petite marche|🚿 Une douche|✍️ Écrire ce que je ressens|📞 Parler à un ami|💧 Boire de l'eau", '🎧 Музыка в наушниках|🚶 Короткая прогулка|🚿 Душ|✍️ Написать, что чувствую|📞 Поговорить с другом|💧 Попить воды', '🎧 موسيقى بالسماعات|🚶 مشي قصير|🚿 أستحمّ|✍️ أكتب ما أشعر به|📞 أكلّم صديقاً|💧 أشرب ماء'),
'tl2.calmbox.sg.a': ('🚶 לצאת לרגע החוצה|☕ כוס תה|🎧 שיר שמרגיע אותי|📞 להתקשר למישהו קרוב|✍️ לכתוב ביומן|🧘 נשימה של דקה', '🚶 Step outside for a moment|☕ A cup of tea|🎧 A song that calms me|📞 Call someone close|✍️ Write in my journal|🧘 A minute of breathing',
                     '🚶 Sortir un instant|☕ Une tasse de thé|🎧 Une chanson qui m\'apaise|📞 Appeler un proche|✍️ Écrire dans mon journal|🧘 Une minute de respiration',
                     '🚶 Выйти ненадолго|☕ Чашка чая|🎧 Песня, которая успокаивает|📞 Позвонить близкому|✍️ Написать в дневник|🧘 Минута дыхания',
                     '🚶 أخرج قليلاً|☕ كوب شاي|🎧 أغنية تهدّئني|📞 أتصل بشخص قريب|✍️ أكتب في يومياتي|🧘 دقيقة تنفّس'),
'tl2.well': ('כל הכבוד. עצרת, וזה כבר צעד.', "Well done. You paused, and that's already a step.", "Bravo. Tu as fait une pause, et c'est déjà un pas.", 'Молодец. Ты остановил{ся|ась} — это уже шаг.', 'أحسنت. توقّفت، وهذه خطوة بحدّ ذاتها.'),

# ---- Today: a word about the four steps, and what each one works on ----
'path.intro': ('ארבעה צעדים קטנים שמחזקים פרואקטיביות: לעצור לפני שמגיבים, לבחור איך להיות, ליזום צעד, ולתכנן את מחר. לחיצה על צעד מראה על מה עובדים בו.', 'Four small steps each day to take charge of your day. Tap a step to see what it involves.', 'Chaque jour, quatre étapes pour mieux diriger ta vie. Appuie sur une étape et découvre sa fonction.', 'Четыре маленьких шага, которые развивают проактивность: остановиться перед реакцией, выбрать, каким быть, сделать шаг и спланировать завтра. Нажми на шаг, чтобы увидеть, над чем он работает.', 'أربع خطوات صغيرة تقوّي المبادرة: {توقّف|توقّفي} قبل أن {تردّ|تردّي}، {اختر|اختاري} كيف {تكون|تكوني}، {بادر|بادري} بخطوة، {وخطّط|وخطّطي} للغد. {اضغط|اضغطي} على خطوة {لترى|لتري} ما تتضمّنه.'),
'path.w.pause': ('לנשום ולהרגיש', 'breathe, feel', 'respirer, ressentir', 'дышать, чувствовать', 'تنفّس وإحساس'),
'path.w.choose': ('כוונה ליום', 'the day\'s intention', 'l\'intention du jour', 'намерение дня', 'نيّة اليوم'),
'path.w.init': ('צעד בלי שיבקשו', 'a step no one asked for', 'une initiative', 'шаг по своей инициативе', 'خطوة دون طلب'),
'path.w.ahead': ('צעד למחר', 'a step for tomorrow', 'préparer demain', 'шаг на завтра', 'خطوة للغد'),
'path.wp.pause.1': ('ארבע נשימות: שאיפה מהאף, נשיפה ארוכה ואיטית מהפה', 'Four breaths: in through the nose, out long and slow through the mouth', 'Quatre respirations\xa0: inspirer par le nez, expirer longuement par la bouche', 'Четыре вдоха: вдох носом, длинный медленный выдох ртом', 'أربعة أنفاس: شهيق من الأنف وزفير طويل بطيء من الفم'),
'path.wp.pause.2': ('לבדוק איך אני מרגיש{|ה}, ולתת לרגש שם', 'Check how I feel, and name the feeling', "Faire le point sur mon ressenti, et nommer l'émotion", 'Проверить, что я чувствую, и назвать это чувство', 'أتفقّد شعوري وأسمّيه'),
'path.wp.pause.3': ('רגע של שקט לפני שהיום מתחיל, ולפני שמגיבים', 'A quiet moment before the day starts, and before reacting', 'Un moment calme avant de commencer la journée, et avant de réagir', 'Миг тишины перед началом дня и перед реакцией', 'لحظة هدوء قبل أن يبدأ اليوم وقبل أن أردّ'),
'path.wp.choose.1': ('לבחור כוונה ליום: איך אני רוצה להיות היום', 'Choose an intention: how I want to be today', "Me fixer une intention\xa0: quelle attitude adopter aujourd'hui", 'Выбрать намерение: каким я хочу быть сегодня', 'أختار نيّة: كيف أريد أن أكون اليوم'),
'path.wp.choose.2': ('לחבר אותה לערכים שלי ולמי שאני רוצה להיות', 'Connect it to my values and who I want to be', 'La relier à mes valeurs et à la personne que je veux être', 'Связать его с моими ценностями и с тем, кем хочу быть', 'أربطها بقيمي وبمن أريد أن أكون'),
'path.wp.choose.3': ('לבחור, ולא רק להגיב', 'Choose, rather than just react', 'Choisir, plutôt que réagir par réflexe', 'Выбирать, а не только реагировать', 'أختار، لا أكتفي بردّ الفعل'),
'path.wp.init.1': ('לבחור דבר אחד ליזום היום, בלי שיבקשו', 'Pick one thing to start today, without being asked', "Lancer une action aujourd'hui de ma propre initiative", 'Выбрать одно дело, которое начну сам{|а}, без чужих просьб', 'أختار شيئاً واحداً أبادر به اليوم دون أن يُطلب مني'),
'path.wp.init.2':  ('לנסח אותו במילים שלי', 'Put it in my own words', 'Le formuler avec mes mots', 'Сформулировать своими словами', 'أصوغه بكلماتي'),
'path.wp.init.3':  ('להכניס ל„היום שלי”, ולסמן ✓ כשעשיתי', 'Add it to My day, and tick ✓ when done', 'L\'ajouter à Ma journée, et cocher ✓ une fois fait',
                    'Добавить в «Мой день» и отметить ✓, когда сделано', 'أضيفه إلى «يومي» وأضع ✓ عند الإنجاز'),
'path.wp.ahead.1': ('בערב: לראות מה הלך טוב היום', 'In the evening: see what went well today', "Le soir\xa0: repérer ce qui s'est bien passé", 'Вечером: увидеть, что сегодня получилось', 'في المساء: أرى ما نجح اليوم'),
'path.wp.ahead.2': ('לתכנן צעד אחד קטן למחר', 'Plan one small step for tomorrow', 'Prévoir un petit pas pour demain', 'Запланировать один маленький шаг на завтра', 'أخطّط لخطوة صغيرة واحدة للغد'),
'path.wp.ahead.3': ('לתת לו שעה, כדי שזה באמת יקרה', 'Give it a time, so it really happens', "Lui fixer une heure, pour m'y tenir vraiment", 'Назначить время, чтобы шаг точно был сделан', 'أحدّد لها موعداً كي تحدث فعلاً'),
'path.go.step': ('להתחיל: {s}', 'Start: {s}', 'Commencer\xa0: {s}', 'Начать: {s}', '{ابدأ|ابدئي}: {s}'),
'path.tools': ('כלים לצעד הזה', 'Tools for this step', 'Outils pour cette étape', 'Инструменты для этого шага', 'أدوات لهذه الخطوة'),

# ---- my values: chosen by me, and changeable ----
'vis.vl.mine': ('הערכים והחוזקות שבחרתי', 'The values and strengths I chose', "Les valeurs et forces que j'ai choisies", 'Ценности и сильные стороны, которые я выбрал{|а}', 'القيم ونقاط القوة التي اخترتها'),
'vis.vl.change':('לשנות', 'Change', 'Modifier', 'Изменить', 'تغيير'),
'vis.vl.hint':  ('הבחירה שלך. אפשר לשנות בכל רגע.', 'Your choice. You can change it any time.', 'C\'est ton choix. Tu peux le changer à tout moment.',
                 'Это твой выбор. Его можно изменить в любой момент.', 'اختيارك. يمكنك تغييره في أي وقت.'),
'vis.vl.none': ('עוד לא בחרת. עד 5 ערכים שהכי חשובים לך.', 'Not chosen yet. Up to 5 values that matter most to you.', "Pas encore choisies. Jusqu'à 5 valeurs qui comptent le plus pour toi.", 'Пока не выбраны. До 5 самых важных для тебя ценностей.', 'لم {تختر|تختاري} بعد. حتى 5 قيم هي الأهم بالنسبة لك.'),
'vis.vl.pick': ('לבחור', 'Choose', 'Choisir', 'Выбрать', '{اختر|اختاري}'),
'vl.choice': ('הבחירה כאן שלך: לוחצים כדי להוסיף או להוריד, ואפשר לשנות בכל רגע.', 'The choice here is yours: tap to add or remove, and change it any time.', "Ici, c'est toi qui choisis\xa0: appuie pour ajouter ou retirer, et change quand tu veux.", 'Выбор здесь за тобой: нажимай, чтобы добавить или убрать, и меняй когда угодно.', 'الاختيار هنا لك: {اضغط|اضغطي} للإضافة أو الإزالة، {وغيّر|وغيّري} متى شئت.'),
}
