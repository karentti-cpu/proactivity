# -*- coding: utf-8 -*-
"""Time management in My day: important / urgent, a time for a line, adding
it to the phone's calendar, and getting organised for tomorrow.
Order of tuple values: he, en, fr, ru, ar
"""

TIMEM = {
'c.delete':  ('למחוק', 'Delete', 'Supprimer', 'Удалить', 'احذف'),
'tm.imp':    ('חשוב', 'Important', 'Important', 'Важно', 'مهمّ'),
'tm.urg':    ('דחוף', 'Urgent', 'Urgent', 'Срочно', 'عاجل'),
'tm.time':   ('שעה', 'Time', 'Heure', 'Время', 'الوقت'),
'tm.more':   ('עוד אפשרויות', 'More options', 'Plus d\'options', 'Ещё', 'خيارات أخرى'),
'tm.cal':    ('להוסיף ליומן', 'Add to calendar', 'Ajouter à l\'agenda', 'В календарь', 'أضف إلى التقويم'),
'tm.cal.need':('קודם בוחרים שעה', 'Pick a time first', 'Choisis d\'abord une heure', 'Сначала выбери время', 'اختر الوقت أولاً'),
'tm.cal.ok': ('נוסף ליומן. התזכורת תגיע רבע שעה לפני ✓', "Added to the calendar. You'll get a reminder 15 minutes before ✓", "Ajouté à l'agenda, avec un rappel 15 minutes avant ✓", 'Добавлено в календарь. Напоминание за 15 минут ✓', 'أُضيف إلى التقويم. يصلك تذكير قبل الموعد بربع ساعة ✓'),
'tm.timed': ('לפי שעות', 'At a set time', 'À heure fixe', 'По времени', 'بوقت محدّد'),
'tm.untimed': ('בלי שעה', 'No set time', 'Sans heure', 'Без времени', 'بلا وقت محدّد'),
'tm.q2': ('⭐ „{x}” חשוב ועוד לא דחוף. כדאי לקדם אותו עכשיו, לפני שיהפוך לדחוף.', '⭐ “{x}” is important but not urgent yet. Schedule time for it now, before it becomes urgent.', "⭐ «\xa0{x}\xa0» est important, mais pas encore urgent. Réserve-lui un moment dès maintenant, avant qu'il ne le devienne.", '⭐ «{x}» — важно и пока не срочно. Стоит заняться этим сейчас, пока не стало срочным.', '⭐ «{x}» مهمّ وليس عاجلاً بعد. يستحقّ أن تتقدّم فيه الآن قبل أن يصبح عاجلاً.'),
'tm.first': ('מה הכי חשוב היום? אפשר לסמן ⭐ ליד שורה.', 'What matters most today? Mark a line with ⭐.', "Qu'est-ce qui compte le plus aujourd'hui\xa0? Marque une ligne d'une ⭐.", 'Что сегодня важнее всего? Отметь строку ⭐.', 'ما الأهمّ اليوم؟ ضع ⭐ بجانب سطر.'),
'tm.tom': ('להתארגן למחר', 'Get organized for tomorrow', "S'organiser pour demain", 'Подготовиться к завтрашнему дню', 'الاستعداد للغد'),
'tm.tom.s': ('מה מחכה מחר? פגישות, תורים ודברים חשובים. בבוקר הם כבר יחכו ב„היום שלי”.', "What's coming tomorrow? Meetings, appointments and important things. In the morning they will be waiting in “My day”.", "Qu'est-ce qui t'attend demain\xa0? Réunions, rendez-vous, échéances importantes\xa0: au réveil, tout sera dans «\xa0Ma journée\xa0».", 'Что ждёт завтра? Встречи, записи и важные дела. Утром они уже будут в «Моём дне».', 'ما الذي ينتظرك غداً؟ مواعيد وأمور مهمّة. في الصباح ستكون بانتظارك في «يومي».'),
'tm.tom.ph': ('למשל: רופא שיניים', 'e.g. dentist', 'ex.\xa0: dentiste', 'например: стоматолог', 'مثلاً: طبيب الأسنان'),
'tm.prep': ('מה צריך להכין מראש?', 'What needs preparing in advance?', "Que faut-il préparer à l'avance\xa0?", 'Что нужно подготовить заранее?', 'ما الذي يجب تحضيره مسبقاً؟'),
'tm.prep.ph': ('למשל: להכין תיק ובגדים', 'e.g. pack the bag and lay out clothes', 'ex.\xa0: préparer le sac et les vêtements', 'например: собрать сумку и приготовить одежду', 'مثلاً: تجهيز الحقيبة والملابس'),
'tm.prep.ok': ('נוסף ל„היום שלי”, להכין הערב ✓', 'Added to “My day”, to prepare tonight ✓', 'Ajouté à «\xa0Ma journée\xa0», à préparer ce soir ✓', 'Добавлено в «Мой день» — подготовить сегодня вечером ✓', 'أُضيف إلى «يومي» للتحضير الليلة ✓'),
'tm.tom.n': ('מחכים למחר: {n}', 'Planned for tomorrow: {n}', 'Prévu pour demain\xa0: {n}', 'На завтра: {n}', 'بانتظار الغد: {n}'),
'help.12.t': ('ניהול זמן', 'Time management', 'Gérer son temps', 'Управление временем', 'إدارة الوقت'),
'help.12.b': ('ב„היום שלי” לוחצים ⋯ ליד שורה: מסמנים ⭐ חשוב או ⏰ דחוף, מוסיפים שעה, ושולחים ליומן של הטלפון עם תזכורת. בערב, ב„לתכנן את מחר”, כותבים מה מחכה מחר, וזה יופיע בבוקר.', "In “My day”, tap ⋯ next to a line: mark ⭐ important or ⏰ urgent, add a time, and send it to the phone's calendar with a reminder. In the evening, in “Plan tomorrow”, write what's coming tomorrow, and it shows up in the morning.", "Dans «\xa0Ma journée\xa0», appuie sur ⋯ à côté d'une ligne\xa0: marque ⭐ important ou ⏰ urgent, ajoute une heure et envoie-la dans l'agenda du téléphone avec un rappel. Le soir, dans «\xa0Planifier demain\xa0», écris ce qui t'attend demain\xa0: tout sera là le matin.", 'В «Моём дне» нажми ⋯ рядом со строкой: отметь ⭐ важно или ⏰ срочно, добавь время и отправь в календарь телефона с напоминанием. Вечером в «Спланировать завтра» запиши, что ждёт завтра, — утром это появится.', 'في «يومي» اضغط ⋯ بجانب سطر: علّمه بـ⭐ مهمّ أو ⏰ عاجل، وأضف وقتاً، وأرسله إلى تقويم الهاتف مع تذكير. وفي المساء، في «خطّط للغد»، اكتب ما ينتظرك غداً فيظهر في الصباح.'),
}
