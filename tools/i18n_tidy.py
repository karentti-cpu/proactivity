# -*- coding: utf-8 -*-
"""A tidier app: the next step on Today, More in three groups, a page for
details and settings, and a three-screen welcome tour.
Order of tuple values: he, en, fr, ru, ar
"""

TIDY = {
# ---- My details and settings (moved out of Progress) ----
'set.t': ('הפרטים וההגדרות שלי', 'My details and settings', 'Mes infos et réglages', 'Мои данные и настройки', 'بياناتي والإعدادات'),
'set.s': ('שם, גיל, תזכורת וצבע. וגם גיבוי, התקנה בטלפון והזמנת חברים.', 'Name, age, reminder and color. Also backup, installing the app and inviting friends.', "Prénom, âge, rappel et couleur. Mais aussi sauvegarde, installation de l'appli et invitations.", 'Имя, возраст, напоминание и цвет. А ещё резервная копия, установка на телефон и приглашение друзей.', 'الاسم والعمر والتذكير واللون. وأيضاً النسخة الاحتياطية والتثبيت على الهاتف ودعوة الأصدقاء.'),


# ---- Today: the next step, at the top ----
'nx.lab':    ('הצעד הבא', 'Next step', 'Prochaine étape', 'Следующий шаг', 'الخطوة التالية'),
'nx.go':     ('להתחיל', 'Start', 'Commencer', 'Начать', 'ابدأ'),
'nx.pause': ('נשימה של דקה, ורגע לעצמי לפני שהיום מתחיל', 'A minute of breathing, a moment for yourself before the day begins', 'Une minute de respiration, un moment pour soi avant de commencer la journée', 'Минута дыхания и миг для себя, прежде чем начнётся день', 'دقيقة تنفّس ولحظة لنفسك قبل أن يبدأ اليوم'),
'nx.choose': ('לבחור איך אני רוצה להיות היום', 'Set your intention for today', "Choisis ton attitude pour aujourd'hui", 'Выбрать, каким быть сегодня', '{اختر|اختاري} كيف {تريد|تريدين} أن {تكون|تكوني} اليوم'),
'nx.init': ('לבחור דבר אחד ליזום היום, בלי שיבקשו', 'Pick one thing to start today, without being asked', "Lance une action aujourd'hui de ta propre initiative", 'Выбрать одно дело, которое начнёшь сам{|а}, без просьб', '{اختر|اختاري} شيئاً واحداً {تبادر|تبادرين} به اليوم دون أن يطلبه منك أحد'),
'nx.ahead': ('לתכנן צעד אחד קטן למחר', 'Plan one small step for tomorrow', 'Prévois un petit pas pour demain', 'Запланировать один маленький шаг на завтра', 'خطّط لخطوة صغيرة واحدة للغد'),
'nx.day.t':  ('היום שלי', 'My day', 'Ma journée', 'Мой день', 'يومي'),
'nx.day': ('לעשות את מה שבחרת ולסמן ✓. בערב נפתח הצעד „לתכנן”.', 'Do what you chose and tick it ✓. In the evening the “Plan” step opens.', "Fais ce que tu as choisi, puis coche ✓. Le soir, l'étape «\xa0Planifier\xa0» se débloque.", 'Сделай выбранное и отметь ✓. Вечером откроется шаг «Планировать».', '{افعل|افعلي} ما {اخترته|اخترتِه} و{ضع|ضعي} عليه ✓. في المساء تُفتح خطوة «خطّط».'),
'nx.day.go': ('ל„היום שלי”', 'Go to My day', 'Aller à Ma journée', 'К «Моему дню»', 'إلى «يومي»'),
'nx.done.s': ('רוצים עוד? משחק קצר, או לבדוק איך אני מרגיש{|ה}.', 'Want more? A short game, or check how you feel.', "Envie d'aller plus loin\xa0? Un petit jeu, ou un point sur ton humeur.", 'Хочешь ещё? Сыграй в короткую игру или проверь, как ты себя чувствуешь.', '{تريد|تريدين} المزيد؟ لعبة قصيرة، أو {تفقّد|تفقّدي} شعورك.'),

# ---- Today: the extras, in one card ----
'ex.t': ('עוד בשבילך היום', 'More for you today', "Pour aller plus loin aujourd'hui", 'Ещё для тебя сегодня', 'المزيد لك اليوم'),

# ---- the welcome tour ----
'tr.1.t': ('המסלול היומי', 'Your daily path', 'Ton parcours du jour', 'Твой путь на день', 'مسارك اليومي'),
'tr.1.b': ('כל יום ארבעה צעדים קטנים: לעצור, לבחור, ליזום ולתכנן. הכרטיס תמיד מראה מה הצעד הבא, ומספיק ללחוץ „להתחיל”.', 'Four small steps every day: Pause, Choose, Initiate and Plan. The card always shows the next step; just tap “Start”.', "Quatre étapes chaque jour\xa0: Pause, Choisir, Agir, Planifier. La carte affiche toujours la prochaine\xa0; il suffit d'appuyer sur «\xa0Commencer\xa0».", 'Каждый день четыре маленьких шага: пауза, выбор, инициатива и планирование. Карточка всегда показывает следующий шаг — просто нажми «Начать».', 'كل يوم أربع خطوات صغيرة: توقّف، اختر، بادر، وخطّط. البطاقة تُظهر دائماً الخطوة التالية، ويكفي أن {تضغط|تضغطي} «ابدأ».'),
'tr.2.t':    ('היום שלי', 'My day', 'Ma journée', 'Мой день', 'يومي'),
'tr.2.b': ('רשימה קצרה של מה עושים היום. מוסיפים מהמטרות או כותבים לבד, ומסמנים ✓ כשמסיימים.', 'A short list of what to do today. Add from your goals or write your own, and tick ✓ when done.', "Ta liste courte pour aujourd'hui. Puise dans tes objectifs ou ajoute tes propres tâches, puis coche ✓ ce qui est fait.", 'Короткий список дел на сегодня. Добавляй из целей или пиши сам{|а} и отмечай ✓, когда готово.', 'قائمة قصيرة لما {تفعله|تفعلينه} اليوم. {أضف|أضيفي} من أهدافك أو {اكتب|اكتبي} ما {تريد|تريدين}، و{ضع|ضعي} ✓ عند الانتهاء.'),
'tr.3.t': ('תרגול לכל צעד', 'Practice for each step', "S'entraîner à chaque étape", 'Практика для каждого шага', 'تمرين لكل خطوة'),
'tr.3.b': ('ב„תרגול” יש כלים ומשחקים לכל אחד מארבעת הצעדים. ב„התקדמות” רואים איך השבוע הולך. למעלה: ? לעזרה ו־⚙ לפרטים שלי.', 'In “Practice” there are tools and games for each of the four steps. “Progress” shows how the week is going. At the top: ? for help and ⚙ for your details.', "Dans «\xa0Pratique\xa0», des outils et des jeux pour chacune des quatre étapes. «\xa0Progrès\xa0» fait le point sur ta semaine. En haut\xa0:\xa0? pour l'aide, ⚙ pour tes infos.", 'В «Практике» — инструменты и игры для каждого из четырёх шагов. В «Прогрессе» видно, как идёт неделя. Вверху: ? — помощь, ⚙ — твои данные.', 'في «تمرين» أدوات وألعاب لكل خطوة من الخطوات الأربع. وفي «التقدّم» ترى كيف يسير الأسبوع. في الأعلى: ؟ للمساعدة و⚙ لبياناتك.'),
'tr.next':   ('הבא', 'Next', 'Suivant', 'Далее', 'التالي'),
'tr.go':     ('מתחילים', 'Let\'s go', 'C\'est parti', 'Поехали', 'لنبدأ'),
'tr.skip': ('דילוג', 'Skip', 'Passer', 'Пропустить', 'تخطّي'),
'help.tour': ('לראות שוב את הסיור הקצר', 'See the short tour again', 'Revoir la visite guidée', 'Посмотреть короткий тур ещё раз', 'شاهد الجولة القصيرة مرة أخرى'),

# ---- Practice: the tools by the four verbs ----
'prac.t':     ('תרגול', 'Practice', 'Pratique', 'Практика', 'تمرين'),
'prac.s': ('ארבעה שרירים של פרואקטיביות. בוחרים שריר, ומתרגלים כמה דקות.', 'Four muscles of proactivity. Pick one and practice for a few minutes.', 'Quatre muscles de la proactivité. Choisis-en un et entraîne-toi quelques minutes.', 'Четыре мышцы проактивности. Выбери одну и потренируйся несколько минут.', 'أربع عضلات للمبادرة. اختر واحدة وتمرّن عليها بضع دقائق.'),
'vb.pause.s': ('לעצור רגע בין מה שקרה לבין מה שאני עושה: לנשום, להרגיש, להירגע.', 'Pause between what happens and what you do: breathe, feel, calm down.', "Un temps d'arrêt entre ce qui arrive et ce que tu fais\xa0: respirer, ressentir, s'apaiser.", 'Пауза между тем, что случилось, и твоей реакцией: дышать, чувствовать, успокоиться.', 'لحظة بين ما حدث وما تفعله: تنفّس، اشعر، اهدأ.'),
'vb.choose.s': ('לבחור תגובה לפי מה שחשוב לי, ולא לפי הרגל.', 'Choose a response based on what matters to you, not on habit.', 'Choisir ta réponse selon ce qui compte pour toi, pas par habitude.', 'Выбирать реакцию, исходя из того, что для тебя важно, а не по привычке.', 'اختر ردّك حسب ما يهمّك، لا حسب العادة.'),
'vb.init.s': ('לעשות צעד בלי שיבקשו: משימה, מעשה טוב, חוזקה בפעולה.', 'Take a step without being asked: a task, a kind act, a strength in action.', 'Agir de ta propre initiative\xa0: une tâche, un geste bienveillant, une force mise à profit.', 'Сделать шаг без просьб: задача, добрый поступок, сильная сторона в действии.', 'خطوة دون أن يطلبها منك أحد: مهمة، أو عمل طيب، أو استخدام إحدى نقاط قوّتك.'),
'vb.ahead.s': ('לתכנן את מחר, את הזמן ואת השבוע, ולראות גם את הטוב.', "Plan tomorrow, your time and your week, and notice what's going well.", 'Préparer demain, organiser ta semaine, gérer ton temps, et repérer ce qui va bien.', 'Планировать завтра, время и неделю — и замечать хорошее.', 'خطّط للغد ولوقتك ولأسبوعك، وانتبه للخير أيضاً.'),
'prac.other': ('עוד כלים', 'More tools', 'Autres outils', 'Другие инструменты', 'أدوات أخرى'),
'prac.other.s':('שיעורים קצרים, גוף ובריאות, וכל המשחקים במקום אחד.', 'Short lessons, body and health, and all the games in one place.',
               'De courtes leçons, le corps et la santé, et tous les jeux au même endroit.', 'Короткие уроки, тело и здоровье и все игры в одном месте.',
               'دروس قصيرة، الجسم والصحة، وكل الألعاب في مكان واحد.'),
'prac.gm.t': ('משחקים', 'Games', 'Jeux', 'Игры', 'الألعاب'),
'prac.gm.s': ('6 משחקים לשחק יחד בטלפון אחד, ומשחקים קצרים של דקה', '6 games to play together on one phone, and one-minute games', '6\xa0jeux à plusieurs sur un seul téléphone, et des jeux d’une minute', '6 игр вместе на одном телефоне и игры на минуту', '6 ألعاب نلعبها معًا على هاتف واحد، وألعاب قصيرة لدقيقة'),
'prac.games': ('משחקים', 'Games', 'Jeux', 'Игры', 'ألعاب'),
'prac.ahead': ('לתכנן את מחר', 'Plan tomorrow', 'Planifier demain', 'Спланировать завтра', 'خطّط للغد'),
'prac.back':  ('לתרגול', 'Back to Practice', 'Retour à Pratique', 'Назад к практике', 'العودة إلى التمرين'),
'prac.more':  ('עוד כלים כאן', 'More tools here', 'Plus d\'outils ici', 'Ещё инструменты', 'أدوات أخرى هنا'),
}
