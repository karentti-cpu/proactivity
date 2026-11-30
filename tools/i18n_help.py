# -*- coding: utf-8 -*-
"""How to use the app: one short page, under More and on the landing page.
Order of tuple values: he, en, fr, ru, ar
"""

HELP = {
'help.t':   ('איך משתמשים', 'How to use it', 'Comment l\'utiliser', 'Как пользоваться', 'طريقة الاستخدام'),
'more.help': ('הסבר קצר על כל חלק באפליקציה', 'A short guide to every part of the app', "Un petit guide de chaque partie de l'appli", 'Короткое объяснение каждого раздела', 'شرح قصير لكل جزء في التطبيق'),

'help.1.t': ('היום שלי', 'My day', 'Ma journée', 'Мой день', 'يومي'),
'help.1.b': ('כל בוקר כותבים 1 עד 3 דברים לעשות היום, או לוחצים „להוסיף מהמטרות והרעיונות שלי”. כשמסיימים, מסמנים ✓.', 'Each morning, write 1 to 3 things to do today, or tap “Add from my goals and ideas”. Once you have done one, tick it ✓.', "Chaque matin, écris 1 à 3 choses à faire aujourd'hui, ou touche « Ajouter depuis mes objectifs et des idées ». Une fois fait, coche ✓.", 'Каждое утро запиши 1–3 дела на сегодня или нажми «Добавить из целей и идей». Сделал{|а} — отметь ✓.', 'كل صباح، اكتب من 1 إلى 3 أشياء لليوم، أو اضغط «إضافة من أهدافي ومن الأفكار». عند الإنجاز، ضع ✓.'),
'help.2.t': ('מטרות', 'Goals', 'Objectifs', 'Цели', 'الأهداف'),
'help.2.b': ('מטרה היא יעד לאורך זמן. בוחרים מטרה שחשובה לך, אפשר גם מההצעות המוכנות, וכל יום בוחרים לה צעד קטן.', 'A goal is something you work toward over time. Pick one that matters to you (or one of the suggestions), and choose a small step for it each day.', 'Un objectif se construit dans la durée. Choisis-en un qui compte pour toi, ou pioche dans les idées toutes prêtes, et donne-lui un petit pas chaque jour.', 'Цель — это то, к чему идёшь со временем. Выбери важную для тебя, можно из готовых, и каждый день делай к ней маленький шаг.', 'الهدف شيء نسعى إليه مع الوقت. اختر هدفاً مهماً لك، حتى من الاقتراحات الجاهزة، واختر له خطوة صغيرة كل يوم.'),
'help.3.t': ('משחק היום', 'Today\'s game', 'Le jeu du jour', 'Игра дня', 'لعبة اليوم'),
'help.3.b': ('דקה של משחק שמחזקת את שריר הבחירה, עם בונוס XP. המשחקים לומדים אותך ומתאימים את הרמה. כל המשחקים נמצאים ב„עוד”.', 'One minute of play that strengthens your choosing muscle, with bonus XP. The games get to know you and adjust the level. All of them are under “More”.', "Une minute de jeu pour muscler ta capacité à choisir, avec un bonus d'XP. Les jeux apprennent à te connaître et adaptent le niveau. Tous sont dans « Plus ».", 'Минута игры, которая тренирует «мышцу выбора», плюс бонус XP. Игры подстраиваются под тебя. Все игры — в разделе «Ещё».', 'دقيقة لعب تقوّي عضلة الاختيار، مع مكافأة XP. الألعاب تتعلّم منك وتعدّل المستوى. كل الألعاب في «المزيد».'),
'help.4.t': ('טבלאות', 'Tables', 'Tableaux', 'Таблицы', 'الجداول'),
'help.4.b': ('טבלאות מעקב לשבוע או לחודש: מסמנים בטלפון או מדפיסים. אפשר לבחור צבעים, לבבות, כוכבים או ✓.',
             'Weekly or monthly tracking tables: tick them on the phone or print them. Choose colours, hearts, stars or ✓.',
             'Des tableaux de suivi pour la semaine ou le mois : coche-les sur le téléphone ou imprime-les. Couleurs, cœurs, étoiles ou ✓ au choix.',
             'Таблицы на неделю или месяц: отмечай в телефоне или распечатай. Цвета, сердечки, звёздочки или ✓ — на выбор.',
             'جداول متابعة للأسبوع أو للشهر: ضع العلامات في الهاتف أو اطبعها. اختر الألوان أو القلوب أو النجوم أو ✓.'),
'help.5.t': ('התקדמות', 'Progress', 'Progrès', 'Прогресс', 'التقدّم'),
'help.5.b': ('כל צעד נותן XP, והדמות שלך מתחזקת איתך. כאן רואים את השבוע, את הרצף ואת ההישגים.', 'Every step earns XP, and your character grows stronger with you. Here you can see your week, your streak and your achievements.', "Chaque pas rapporte de l'XP, et ton personnage se renforce avec toi. Ici : ta semaine, ta série et tes réussites.", 'Каждый шаг даёт XP, и твой персонаж становится сильнее вместе с тобой. Здесь — неделя, серия и достижения.', 'كل خطوة تمنح XP، وشخصيتك تقوى معك. هنا ترى أسبوعك وسلسلتك وإنجازاتك.'),
'help.6.t': ('בערב', 'In the evening', 'Le soir', 'Вечером', 'في المساء'),
'help.6.b': ('רגע קצר לראות מה הלך טוב היום. גם צעד קטן נחשב.',
             'A short moment to see what went well today. Even a small step counts.',
             'Un petit moment pour voir ce qui s\'est bien passé aujourd\'hui. Même un petit pas compte.',
             'Короткая минутка увидеть, что сегодня получилось. Даже маленький шаг считается.',
             'لحظة قصيرة لترى ما نجح اليوم. حتى الخطوة الصغيرة تُحسب.'),
'help.7.t': ('תרגול', 'Practice', 'Pratique', 'Практика', 'تمرين'),
'help.7.b': ('ארבעה שרירים של פרואקטיביות: לעצור, לבחור, ליזום ולתכנן. לכל אחד כלים ומשחקים, ובסוף עוד כלים: שיעורים, גוף וכל המשחקים.', 'Four muscles of proactivity: pause, choose, initiate and plan. Each has tools and games, plus extra tools at the end: lessons, body and all the games.', "Quatre muscles de la proactivité : Pause, Choisir, Agir et Planifier. Chacun a ses outils et ses jeux, et à la fin d'autres outils : leçons, corps et tous les jeux.", 'Четыре мышцы проактивности: пауза, выбор, инициатива и планирование. У каждой свои инструменты и игры, а в конце — другие инструменты: уроки, тело и все игры.', 'أربع عضلات للمبادرة: توقّف، اختر، بادر، وخطّط. لكل واحدة أدوات وألعاب، وفي النهاية أدوات أخرى: دروس والجسم وكل الألعاب.'),
'help.tip.t':('טיפים', 'Tips', 'Astuces', 'Советы', 'نصائح'),
'help.tip.1': ('להתקנה: פותחים בטלפון ובוחרים „הוספה למסך הבית”.', 'To install: open it on your phone and choose “Add to Home Screen”.', "Pour l'installer : ouvre l'appli sur ton téléphone et choisis « Ajouter à l'écran d'accueil ».", 'Чтобы установить: открой на телефоне и выбери «На экран „Домой“».', 'للتثبيت: افتحه في الهاتف واختر «إضافة إلى الشاشة الرئيسية».'),
'help.tip.2': ('הכל נשמר רק בטלפון שלך. כדאי לשמור גיבוי מדי פעם: ⚙ למעלה ← „גיבוי ושחזור”.', 'Everything is saved only on your phone. Save a backup now and then: ⚙ at the top → “Backup and restore”.', 'Tout est enregistré uniquement sur ton téléphone. Fais une sauvegarde de temps en temps : ⚙ en haut → « Sauvegarde et restauration ».', 'Всё хранится только в твоём телефоне. Иногда сохраняй копию: ⚙ вверху → «Резервная копия».', 'كل شيء يُحفظ في هاتفك فقط. احفظ نسخة احتياطية من حين لآخر: ⚙ في الأعلى ← «النسخ الاحتياطي والاستعادة».'),
'help.tip.3': ('בוחרים שפה למעלה: עב, EN, FR, RU, ع.', 'Pick the language at the top: עב, EN, FR, RU, ع.', 'La langue se choisit en haut : עב, EN, FR, RU, ع.', 'Язык выбирается вверху: עב, EN, FR, RU, ع.', 'تُختار اللغة في الأعلى: עב، EN، FR، RU، ع.'),
}
