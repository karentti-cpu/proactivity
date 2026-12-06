# -*- coding: utf-8 -*-
"""Content data: categories, stages, quotes, insights, challenges, traits,
theories, goal breakdowns, task suggestions. Order: he, en, fr, ru, ar"""

CONTENT = {

# ---------- categories ----------
'cat.study':   ('לימודים', 'Study', 'Études', 'Учёба', 'الدراسة'),
'cat.sport':   ('ספורט', 'Training', 'Sport', 'Спорт', 'الرياضة'),
'cat.friends': ('חברים', 'Friends', 'Amis', 'Друзья', 'الأصدقاء'),
'cat.sleep':   ('שינה', 'Sleep', 'Sommeil', 'Сон', 'النوم'),
'cat.money':   ('כסף', 'Money', 'Argent', 'Деньги', 'المال'),
'cat.food':    ('אוכל', 'Food', 'Alimentation', 'Питание', 'الطعام'),
'cat.hobby':   ('תחביבים', 'Hobbies', 'Loisirs', 'Хобби', 'الهوايات'),

# ---------- quotes ----------

# ---------- insights ----------
'in.1.t': ('כל הוכחה ש{אתה|את} מעלה מחזקת את תחושת המסוגלות שלך.', 'Every bit of proof you add strengthens your belief that you can do it.', 'Chaque preuve renforce ta conviction que tu en es capable.', 'Каждое доказательство укрепляет веру в свои силы.', 'كل إثبات {تسجّله|تسجّلينه} يعزّز ثقتك بقدرتك.'),
'in.1.s': ('בנדורה', 'Bandura', 'Bandura', 'Бандура', 'باندورا'),
'in.2.t': ('{אתה|את} בחרת כל דבר כאן. זו בדיוק יוזמה.', "You chose everything here. That's exactly what initiative is.", "Ici, tout vient de tes choix. C'est ça, l'initiative.", 'Здесь ты всё выбрал{|а} сам{|а}. Это и есть инициатива.', '{أنت|أنتِ} اخترت كل شيء هنا. هذه هي المبادرة بالضبط.'),
'in.2.s': ('דיסי וריאן', 'Deci & Ryan', 'Deci et Ryan', 'Деси и Райан', 'ديسي وريان'),
'in.3.t': ('כל יום הוא התחלה חדשה. ממשיכים מכאן.', 'Every day is a fresh start. Carry on from here.', 'Chaque jour est un nouveau départ. Reprends là où tu en es.', 'Каждый день — новое начало. Продолжаем отсюда.', 'كل يوم بداية جديدة. نكمل من هنا.'),
'in.3.s': ('דואק', 'Dweck', 'Dweck', 'Двек', 'دويك'),
'in.4.t': ('מטרה ספציפית עדיפה תמיד על מטרה עמומה.', 'A specific goal beats a vague one, every time.', "Un objectif précis l'emporte toujours sur un objectif flou.", 'Конкретная цель всегда работает лучше расплывчатой.', 'الهدف المحدّد يتفوّق دائماً على الهدف المبهم.'),
'in.4.s': ('לוק והאת׳אם', 'Locke & Latham', 'Locke et Latham', 'Локк и Латэм', 'لوك ولاثام'),

# ---------- daily challenges ----------

# ---------- easy/hard traits ----------
'tr.wake': ('לקום בזמן', 'Waking up on time', "Se lever à l'heure", 'Вставать вовремя', 'الاستيقاظ في الموعد'),
'tr.hw': ('שיעורי בית', 'Homework', 'Faire ses devoirs', 'Домашка', 'الواجبات'),
'tr.eat':    ('לאכול בריא', 'Eating well', 'Manger sainement', 'Питаться правильно', 'الأكل الصحي'),
'tr.train':  ('להתאמן', 'Training', 'S\'entraîner', 'Тренироваться', 'التمرين'),
'tr.social': ('חברים', 'Friendships', 'Cultiver ses amitiés', 'Общаться с друзьями', 'الصداقات'),
'tr.sleep': ('לישון בזמן', 'Going to bed on time', "Se coucher à l'heure", 'Ложиться вовремя', 'النوم في الموعد'),
'tr.save':   ('לחסוך', 'Saving money', 'Économiser', 'Копить', 'الادخار'),
'tr.read':   ('לקרוא', 'Reading', 'Lire', 'Читать', 'القراءة'),
'tr.time': ('לנהל זמן', 'Managing time', 'Gérer son temps', 'Управлять временем', 'إدارة الوقت'),
'tr.init': ('ליזום', 'Taking initiative', 'Prendre des initiatives', 'Проявлять инициативу', 'المبادرة'),
'tr.groom': ('טיפוח', 'Grooming', 'Prendre soin de soi', 'Уход за собой', 'العناية الشخصية'),
'tr.water':  ('לשתות מים', 'Drinking water', 'Boire de l\'eau', 'Пить воду', 'شرب الماء'),

# ---------- theories ----------
'th.1.n': ('מסוגלות עצמית', 'Self-efficacy', "Sentiment d'efficacité personnelle", 'Самоэффективность', 'الكفاءة الذاتية'),
'th.1.a': ('אלברט בנדורה', 'Albert Bandura', 'Albert Bandura', 'Альберт Бандура', 'ألبرت باندورا'),
'th.1.p': ('האמונה ביכולת שלך לבצע היא שקובעת אם {תנסה|תנסי} בכלל.', 'Your belief in your own ability is what decides whether you try at all.', "C'est la confiance en tes capacités qui décide si tu oses essayer.", 'Вера в собственные способности решает, попробуешь ли ты вообще.', 'ثقتك بقدرتك على الإنجاز هي ما يقرّر إن كنت {ستحاول|ستحاولين} أصلاً.'),
'th.1.h': ('הצלחות קטנות וחוזרות בונות את האמונה הזאת.', 'Small, repeated wins are what build that belief.', 'Ce sont les petites victoires répétées qui bâtissent cette confiance.', 'Эту веру укрепляют маленькие повторяющиеся победы.', 'النجاحات الصغيرة المتكررة تبني هذه الثقة.'),
'th.1.f': ('הוכחה בתמונה על כל משימה', 'Photo proof on every task', 'Preuve photo sur chaque tâche', 'Фотодоказательство для каждой задачи', 'إثبات بالصورة لكل مهمة'),

'th.2.n': ('הכוונה עצמית', 'Self-determination', 'Autodétermination', 'Самодетерминация', 'تقرير الذات'),
'th.2.a': ('דיסי וריאן', 'Deci & Ryan', 'Deci et Ryan', 'Деси и Райан', 'ديسي وريان'),
'th.2.p': ('מוטיבציה מחזיקה כשיש אוטונומיה, מסוגלות ושייכות.', "Motivation lasts when there's autonomy, competence and relatedness.", 'La motivation dure quand il y a autonomie, compétence et appartenance.', 'Мотивация сохраняется, когда есть автономия, компетентность и связь с другими.', 'الدافعية تدوم مع الاستقلالية والكفاءة والانتماء.'),
'th.2.h': ('{אתה|את} בחרת הכל בעצמך.',
                  'You chose all of it yourself.',
                  'Tu as tout choisi toi-même.',
                  'Ты всё выбрал{|а} сам{|а}.',
                  '{أنت|أنتِ} اخترت كل شيء بنفسك.'),
'th.2.f': ('השאלון וכל בחירת קטגוריה', 'The questionnaire and every category choice', 'Le questionnaire et le choix des catégories', 'Анкета и выбор категорий', 'الاستبيان واختيار الفئات'),

'th.3.n': ('הרחבה ובנייה', 'Broaden and build', 'Élargissement et construction', 'Расширение и построение', 'نظرية التوسيع والبناء'),
'th.3.a': ('ברברה פרדריקסון', 'Barbara Fredrickson', 'Barbara Fredrickson', 'Барбара Фредриксон', 'باربرا فريدريكسون'),
'th.3.p': ('רגשות חיוביים מרחיבים את טווח הפעולה ובונים משאבים.', "Positive emotion widens what you're willing to try and builds resources.", "Les émotions positives élargissent le répertoire de pensées et d'actions, et construisent des ressources.", 'Положительные эмоции расширяют репертуар мыслей и действий и помогают накапливать ресурсы.', 'المشاعر الإيجابية توسّع نطاق التفكير والفعل وتبني الموارد.'),
'th.3.h': ('כל משימה שמסיימים מזינה את הבאה.', 'Each completion feeds the next one.', 'Chaque réussite nourrit la suivante.', 'Каждая выполненная задача подпитывает следующую.', 'كل إنجاز يغذّي الذي يليه.'),
'th.3.f': ('אתגר יומי ומשוב מיידי', 'Daily challenge and instant feedback', 'Défi quotidien et retour immédiat', 'Ежедневный вызов и мгновенный отклик', 'تحدٍ يومي وتغذية راجعة فورية'),

'th.4.n': ('ויסות עצמי', 'Self-regulation', 'Autorégulation', 'Саморегуляция', 'التنظيم الذاتي'),
'th.4.a': ('אלברט בנדורה', 'Albert Bandura', 'Albert Bandura', 'Альберт Бандура', 'ألبرت باندورا'),
'th.4.p': ('ניטור עצמי הוא מה שמחזיק התנהגות לאורך זמן.', 'Self-monitoring is what keeps behavior going over time.', "L'auto-observation maintient le comportement dans la durée.", 'Именно самонаблюдение помогает поддерживать нужное поведение долгое время.', 'المراقبة الذاتية هي ما يحافظ على السلوك عبر الزمن.'),
'th.4.h': ('מה שנמדד, נעשה.', 'What gets measured gets done.', 'Ce qui se mesure se fait.', 'Что измеряется — то и делается.', 'ما يُقاس يُنجَز.'),
'th.4.f': ('הטבלה השבועית והטיימר', 'The weekly grid and the timer', 'Le tableau hebdo et le minuteur', 'Недельная таблица и таймер', 'الجدول الأسبوعي والمؤقت'),

'th.5.n': ('מוקד שליטה', 'Locus of control', 'Locus de contrôle', 'Локус контроля', 'مركز الضبط'),
'th.5.a': ('ג׳וליאן רוטר', 'Julian Rotter', 'Julian Rotter', 'Джулиан Роттер', 'جوليان روتر'),
'th.5.p': ('מי שרואה קשר בין הפעולות שלו לתוצאות, פועל יותר.', 'People who see a link between their actions and outcomes take more action.', 'Ceux qui relient leurs actes aux résultats agissent davantage.', 'Те, кто видит связь между своими действиями и результатом, действуют активнее.', 'من يرى الصلة بين أفعاله والنتائج، يتصرف أكثر.'),
'th.5.h': ('המעגל מראה בדיוק מה בשליטתך.', "The ring shows exactly what's in your control.", 'Le cercle montre précisément ce qui dépend de toi.', 'Круг показывает ровно то, что в твоём контроле.', 'الدائرة تُظهر بالضبط ما {تتحكّم|تتحكّمين} به.'),
'th.5.f': ('מעגל היום והקטגוריות', 'The daily ring and the categories', 'Le cercle du jour et les catégories', 'Круг дня и категории', 'دائرة اليوم والفئات'),

'th.6.n': ('מיקוד ויסותי', 'Regulatory focus', 'Focus régulateur', 'Регуляторный фокус', 'التركيز التنظيمي'),
'th.6.a': ('טורי היגינס', 'Tory Higgins', 'Tory Higgins', 'Тори Хиггинс', 'توري هيغينز'),
'th.6.p': ('מסגור של רווח מניע לפעולה יותר ממסגור של הימנעות מהפסד.', 'Framing things as gains to reach drives more action than framing them as losses to avoid.', "Un cadrage en termes de gains pousse davantage à agir qu'un cadrage en pertes à éviter.", 'Когда цель сформулирована как достижение, а не как избегание потерь, люди действуют активнее.', 'عرض الأمور كمكاسب يدفع إلى الفعل أكثر من عرضها كأمور يجب تجنّبها.'),
'th.6.h': ('כאן לא מפסידים כלום, רק מתקדמים.', 'Here, nothing gets taken away. Things only unlock and move forward.', 'Ici, rien ne se perd\xa0: on ne fait que gagner du terrain.', 'Здесь ничего не отнимается — можно только продвигаться вперёд.', 'هنا لا شيء يضيع، بل نتقدّم فقط.'),
'th.6.f': ('הניסוח בכל מסך והיעדר קנסות', 'The wording everywhere, and no penalties', 'La formulation de chaque texte, et aucune pénalité', 'Формулировки везде и отсутствие штрафов', 'الصياغة في كل مكان وغياب العقوبات'),

'th.7.n': ('חשיבת צמיחה', 'Growth mindset', "État d'esprit de croissance", 'Установка на рост', 'عقلية النمو'),
'th.7.a': ('קרול דואק', 'Carol Dweck', 'Carol Dweck', 'Кэрол Двек', 'كارول دويك'),
'th.7.p': ('יכולת נתפסת כמשהו שמתפתח, לא כמשהו קבוע.', 'Ability is treated as something that develops, not something fixed.', "La capacité se développe, elle n'est pas figée.", 'Способности рассматриваются как то, что развивается, а не дано раз и навсегда.', 'القدرة تُعامَل كشيء يتطور، لا كشيء ثابت.'),
'th.7.h': ('"עדיין לא" במקום "לא {מסוגל|מסוגלת}".', '"Not yet" instead of "cannot".', "«\xa0Pas encore\xa0» plutôt que «\xa0je n'y arrive pas\xa0».", '«Пока нет» вместо «не могу».', '«ليس بعد» بدل «لست {قادراً|قادرة}».'),
'th.7.f': ('שלבים, רמות ואיפוס שבועי בלי עונש', 'Stages, levels and a weekly reset with no penalty', 'Étapes, niveaux et remise à zéro sans pénalité', 'Этапы, уровни и еженедельный сброс без штрафа', 'مراحل ومستويات وإعادة ضبط أسبوعية بلا عقاب'),

'th.8.n': ('הגדרת מטרות', 'Goal setting', 'Fixation d\'objectifs', 'Постановка целей', 'تحديد الأهداف'),
'th.8.a': ('לוק והאת׳אם', 'Locke & Latham', 'Locke et Latham', 'Локк и Латэм', 'لوك ولاثام'),
'th.8.p': ('מטרות ספציפיות ומאתגרות מייצרות ביצועים גבוהים יותר.',
           'Specific, challenging goals produce higher performance.',
           'Des objectifs précis et exigeants améliorent la performance.',
           'Конкретные и трудные цели дают более высокий результат.',
           'الأهداف المحددة والصعبة تُنتج أداءً أعلى.'),
'th.8.h': ('"להשתפר באנגלית" הופך ל-"10 דקות אוצר מילים".', '"Get better at English" becomes "10 minutes of vocabulary".', '«\xa0Progresser en anglais\xa0» devient «\xa010 minutes de vocabulaire\xa0».', '«Подтянуть английский» превращается в «10 минут лексики».', '«تحسين الإنجليزية» يصبح «10 دقائق مفردات».'),
'th.8.f': ('פירוק אוטומטי של מטרות לצעדים', 'Automatic breakdown of goals into steps', 'Découpage automatique des objectifs en étapes', 'Автоматическая разбивка целей на шаги', 'التقسيم التلقائي للأهداف إلى خطوات'),
}
