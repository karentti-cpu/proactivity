# -*- coding: utf-8 -*-
"""Simple first, and the practice a therapist sends.

A new user sees the daily path, Practice and Progress; the rest opens with
days of use (lv.*). A link with ?ex=<practice> puts one practice at the top
of Home as "my practice this week" (px.*).
Columns: he, en, fr, ru, ar."""

SIMPLE = {
'lv.new2.t': ('נפתח לך משהו חדש: הפתקים והיום שלי', 'Something new is open: notes and My day', "Du nouveau\xa0: tes notes et Ma journée", 'Открылось новое: заметки и «Мой день»', 'فُتح لك شيء جديد: الملاحظات ويومي'),
'lv.new2.s': ('בפתקים רושמים את כל מה שבראש, וב„היום שלי” בוחרים מתוכם מה עושים היום.', 'In notes you write down everything on your mind; in My day you choose from them what to do today.', "Dans les notes, tu écris tout ce que tu as en tête\xa0; dans Ma journée, tu choisis ce que tu fais aujourd'hui.", 'В заметки записываешь всё, что в голове, а в «Моём дне» выбираешь, что делать сегодня.', 'في الملاحظات تدوّن كل ما في رأسك، وفي «يومي» تختار منها ما تفعله اليوم.'),
'lv.new3.t': ('נפתחו לך המטרות והטבלאות', 'Goals and trackers are now open', 'Les objectifs et les tableaux sont ouverts', 'Открылись цели и таблицы', 'فُتحت لك الأهداف والجداول'),
'lv.new3.s': ('מטרות נותנות כיוון לטווח ארוך, וטבלאות עוזרות לראות הרגל נבנה, יום אחרי יום.', 'Goals give a long-term direction, and trackers help you see a habit being built, day after day.', "Les objectifs donnent un cap à long terme, et les tableaux aident à voir une habitude se construire, jour après jour.", 'Цели задают направление надолго, а таблицы помогают видеть, как день за днём строится привычка.', 'الأهداف تعطي اتجاهًا بعيد المدى، والجداول تساعد على رؤية العادة وهي تُبنى يومًا بعد يوم.'),
'lv.ok': ('הבנתי', 'Got it', "J'ai compris", 'Понятно', 'فهمت'),
'lv.foot': ('בהתחלה מוצג רק המסלול היומי. שאר הכלים נפתחים בהדרגה, ותמיד אפשר למצוא אותם ב„תרגול”.', 'At first only the daily path is shown. The other tools open gradually, and you can always find them in Practice.', "Au début, seul le parcours du jour est affiché. Les autres outils s'ouvrent peu à peu, et tu les trouves toujours dans Pratique.", 'Сначала показан только путь на день. Остальные инструменты открываются постепенно, и их всегда можно найти в «Практике».', 'في البداية يظهر المسار اليومي فقط. باقي الأدوات تُفتح تدريجيًا، ويمكن دائمًا إيجادها في «تمرين».'),
'lv.all': ('להציג את כל האפליקציה עכשיו', 'Show the whole app now', "Afficher toute l'application maintenant", 'Показать всё приложение сейчас', 'عرض التطبيق كاملًا الآن'),
'lv.t': ('תצוגה', 'View', 'Affichage', 'Вид', 'العرض'),
'lv.s': ('בתצוגה הפשוטה מוצג בהתחלה רק המסלול היומי, ושאר הכלים נפתחים בהדרגה, לפי ימי השימוש.', 'In the simple view only the daily path is shown at first, and the other tools open gradually as you use the app.', "Dans l'affichage simple, seul le parcours du jour apparaît au début, et les autres outils s'ouvrent peu à peu, au fil des jours.", 'В простом виде сначала показан только путь на день, а остальные инструменты открываются постепенно, по мере использования.', 'في العرض البسيط يظهر المسار اليومي فقط في البداية، وباقي الأدوات تُفتح تدريجيًا مع أيام الاستخدام.'),
'lv.v.auto': ('פשוטה, נפתחת בהדרגה', 'Simple, opens gradually', 'Simple, au fil des jours', 'Простой, открывается постепенно', 'بسيط، يُفتح تدريجيًا'),
'lv.v.all': ('הכול מההתחלה', 'Everything from the start', 'Tout dès le début', 'Всё сразу', 'كل شيء من البداية'),
'lv.ok.all': ('עכשיו כל האפליקציה מוצגת', 'The whole app is now shown', "Toute l'application est maintenant affichée", 'Теперь показано всё приложение', 'التطبيق كله ظاهر الآن'),
'lv.ok.auto': ('חזרה לתצוגה הפשוטה', 'Back to the simple view', "Retour à l'affichage simple", 'Снова простой вид', 'عودة إلى العرض البسيط'),
'tod.done': ('סיימת את המסלול של היום. רוצה לנסות כלי אחד?', "You've finished today's path. Want to try one tool?", "Tu as fini ton parcours du jour. Envie d'essayer un outil\xa0?", 'Путь на сегодня пройден. Хочешь попробовать один инструмент?', 'أنهيت مسار اليوم. ما رأيك بتجربة أداة واحدة؟'),
'px.t': ('התרגול שלי לשבוע', 'My practice this week', 'Ma pratique de la semaine', 'Моя практика на неделю', 'تمريني لهذا الأسبوع'),
'px.go': ('לתרגל עכשיו', 'Practise now', 'Pratiquer maintenant', 'Практиковать сейчас', 'إلى التمرين الآن'),
'px.n': ('ימי תרגול השבוע: {n}', 'Days practised this week: {n}', 'Jours de pratique cette semaine\xa0: {n}', 'Дней практики на этой неделе: {n}', 'أيام التمرين هذا الأسبوع: {n}'),
'px.x': ('להסיר את התרגול מהמסך', 'Remove this practice from the screen', "Retirer cette pratique de l'écran", 'Убрать эту практику с экрана', 'إزالة هذا التمرين من الشاشة'),
'need.t':  ('{צריך|צריכה} משהו אחר עכשיו?', 'Need something else right now?', "Besoin d'autre chose maintenant\xa0?", 'Нужно что-то другое прямо сейчас?', '{تحتاج|تحتاجين} شيئًا آخر الآن؟'),
'need.notes': ('לרוקן את הראש', 'Empty my head', 'Vider ma tête', 'Разгрузить голову', 'تفريغ رأسي'),
'px.gone': ('התרגול הוסר. אפשר למצוא אותו תמיד ב„תרגול”.', 'Removed. You can always find it in Practice.', 'Retirée. Tu la retrouves toujours dans Pratique.', 'Убрано. Её всегда можно найти в «Практике».', 'أُزيل. يمكن دائمًا إيجاده في «تمرين».'),
}
