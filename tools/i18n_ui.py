# -*- coding: utf-8 -*-
"""UI strings: chrome, landing, pricing, FAQ, onboarding, paywall, app shell, toasts.
Order of tuple values: he, en, fr, ru, ar"""

UI = {

# ---------- common ----------
'c.next':        ('הבא', 'Next', 'Suivant', 'Далее', 'التالي'),
'c.back':        ('חזרה', 'Back', 'Retour', 'Назад', 'رجوع'),
'c.add':         ('הוספה', 'Add', 'Ajouter', 'Добавить', 'إضافة'),
'c.save':        ('שמירה', 'Save', 'Enregistrer', 'Сохранить', 'حفظ'),
'c.cancel':      ('ביטול', 'Cancel', 'Annuler', 'Отмена', 'إلغاء'),
'c.retake': ('לצלם שוב', 'Retake', 'Reprendre', 'Заново', 'إعادة التصوير'),
'c.use': ('אישור', 'Use photo', 'Valider', 'Готово', 'استخدام الصورة'),
'c.gallery':     ('מהגלריה', 'From gallery', 'Galerie', 'Из галереи', 'من المعرض'),
'c.takephoto': ('לצלם', 'Take photo', 'Photo', 'Сфотографировать', 'التقاط صورة'),
'c.choosephoto': ('לבחור תמונה', 'Choose photo', 'Choisir une photo', 'Выбрать фото', 'اختر صورة'),
'c.min':         ('דק׳', 'min', 'min', 'мин', 'د'),
'c.hr':          ('ש׳', 'h', 'h', 'ч', 'س'),
'c.sec':         ('שנ׳', 'sec', 's', 'сек', 'ث'),
'c.perleg':      ('לרגל', 'per leg', 'par jambe', 'на ногу', 'لكل ساق'),
'c.perside':     ('לצד', 'per side', 'par côté', 'на сторону', 'لكل جانب'),
'c.rounds':      ('סבבים', 'rounds', 'tours', 'кругов', 'جولات'),
'c.breaths':     ('נשימות', 'breaths', 'respirations', 'вдохов', 'أنفاس'),
'c.day':         ('יום', 'Day', 'Jour', 'День', 'يوم'),
'c.age':         ('גיל', 'Age', 'Âge', 'Возраст', 'العمر'),
'c.timer': ('להפעיל טיימר', 'Start timer', 'Lancer le minuteur', 'Запустить таймер', 'ابدأ المؤقت'),
'c.proof':       ('הוכחה', 'Proof', 'Preuve', 'Подтверждение', 'إثبات'),

# ---------- brand ----------
'b.name':        ('פרואקטי', 'Proacty', 'Proacty', 'Proacty', 'بروأكتي'),

# ---------- landing: proof strip ----------

# ---------- landing: benefits ----------

# ---------- landing: pricing ----------
'l.pr.t': ('תוכניות', 'Pricing', 'Tarifs', 'Тарифы', 'الأسعار'),
'l.pr.sub': ('14 ימי ניסיון בכל תוכנית. בלי כרטיס אשראי מראש.', '14-day trial on every plan. No credit card up front.', "14 jours d'essai sur chaque formule. Sans carte bancaire.", '14 дней пробного периода на любом тарифе. Без привязки карты.', 'تجربة 14 يوماً على كل خطة. بدون بطاقة ائتمان مسبقاً.'),
'l.pr.monthly':  ('חודשי', 'Monthly', 'Mensuel', 'Помесячно', 'شهري'),
'l.pr.annual': ('שנתי', 'Annual', 'Annuel', 'Ежегодно', 'سنوي'),
'l.pr.save': ('חיסכון של 32%', 'Save 32%', 'Économise 32 %', 'Скидка 32%', 'وفّر 32%'),
'l.pr.permonth': ('לחודש', 'per month', 'par mois', 'в месяц', 'شهرياً'),
'l.pr.billedy':  ('בחיוב שנתי', 'billed annually', 'facturé annuellement', 'при оплате за год', 'يُحاسب سنوياً'),
'l.pr.billedm':  ('בחיוב חודשי', 'billed monthly', 'facturé mensuellement', 'при помесячной оплате', 'يُحاسب شهرياً'),
'l.pr.popular': ('הכי משתלם', 'Best value', 'Meilleure offre', 'Выгоднее всего', 'الأفضل قيمة'),
'l.pr.f1': ('לשונית „גוף”: אימונים, טיפוח והמקרר', 'The Body tab: workouts, skincare and the fridge', "L'onglet Corps : sport, soins et frigo", 'Вкладка «Тело»: тренировки, уход за кожей и холодильник', 'تبويب الجسم: تمارين وعناية بالبشرة والثلاجة'),
'l.pr.f2':       ('יעדים בלי הגבלה', 'Unlimited targets', 'Objectifs illimités',
                  'Цели без ограничений', 'أهداف بلا حدود'),
'l.pr.f3': ('גרף של ההתקדמות לאורך זמן', 'A chart of how things change over time', "Un graphique de l'évolution dans le temps", 'График того, как это менялось со временем', 'رسم بياني يُظهر تقدّمك مع الوقت'),
'l.pr.f4': ('תזכורת ביומן לכל יעד', 'A calendar reminder for every target', "Un rappel d'agenda pour chaque objectif", 'Напоминание в календаре для каждой цели', 'تذكير في التقويم لكل هدف'),
'l.pr.cta':      ('להתחיל ניסיון', 'Start trial', 'Commencer l\'essai', 'Начать пробный период', 'ابدأ التجربة'),
'l.pr.soon': ('התשלום ייפתח בקרוב. עד אז הכל פתוח ובחינם.', 'Payments are coming soon. Until then, everything is free.', "Le paiement arrive bientôt. D'ici là, tout est accessible gratuitement.", 'Оплата скоро появится. А пока всё открыто и бесплатно.', 'سيُتاح الدفع قريباً. حتى ذلك الحين كل شيء متاح ومجاني.'),
'l.pr.trust': ('ביטול בכל רגע · ללא כרטיס אשראי לניסיון · הנתונים נשמרים במכשיר שלך', 'Cancel anytime · No card for the trial · Your data stays on your device', "Annulable à tout moment · Sans carte pour l'essai · Tes données restent sur ton appareil", 'Отмена в любой момент · Без карты для пробного периода · Данные хранятся на устройстве', 'إلغاء في أي وقت · بدون بطاقة للتجربة · بياناتك تبقى على جهازك'),
'l.pr.ask': ('שאלה, או רוצה לשלם כבר עכשיו? {כתוב|כתבי} לי:', 'Have a question, or want to pay now? Write to me:', 'Une question, ou envie de payer dès maintenant ? Écris-moi :', 'Вопрос или хочешь оплатить уже сейчас? Напиши мне:', 'لديك سؤال، أو {تريد|تريدين} الدفع الآن؟ {راسلني|راسليني}:'),
'l.pr.ask.sub':  ('Proacty — אני רוצה לשלם', 'Proacty — I want to pay',
                  'Proacty — je veux payer', 'Proacty — хочу оплатить',
                  'Proacty — أريد الدفع'),
'l.pr.currency': ('₪', '$', '€', '₽', '$'),

# ---------- landing: FAQ ----------
'l.faq.t': ('שאלות נפוצות', 'Common questions', 'Questions fréquentes', 'Частые вопросы', 'أسئلة متكررة'),
'l.faq.q1':      ('כמה זמן ביום זה לוקח?', 'How much time does it take a day?', 'Ça prend combien de temps par jour ?', 'Сколько времени это занимает в день?', 'كم من الوقت يستغرق يومياً؟'),
'l.faq.a1': ('בוחרים: 15, 30 או 45 דקות. התוכנית נבנית סביב מה שאמרת, לא סביב מה שנוח לנו.', 'You pick: 15, 30 or 45 minutes. The plan is built around what you said, not around what suits us.', 'Tu choisis : 15, 30 ou 45 minutes. Le plan se construit autour de ce que tu as dit.', 'Ты выбираешь: 15, 30 или 45 минут. План строится под твой ответ, а не под то, что удобно нам.', '{أنت تختار|أنتِ تختارين}: 15 أو 30 أو 45 دقيقة. تُبنى الخطة حول ما {قلته|قلتِه}، لا حول ما يناسبنا.'),
'l.faq.q3':      ('מה קורה אם פספסתי יום?', 'What if I miss a day?', 'Et si je rate un jour ?', 'А если я пропущу день?', 'ماذا لو فاتني يوم؟'),
'l.faq.a3': ('ממשיכים למחרת, בקצב שלך — זה כל הרעיון.', 'You pick up the next day, at your own pace — that is the whole idea.', "Tu reprends le lendemain, à ton rythme — c'est tout le principe.", 'Продолжаешь на следующий день, в своём темпе, — в этом вся идея.', 'تكمل في اليوم التالي، بإيقاعك — وهذه هي الفكرة كلها.'),
'l.faq.q4':      ('הנתונים שלי נשמרים איפשהו?', 'Is my data stored somewhere?', 'Mes données sont stockées où ?', 'Где хранятся мои данные?', 'أين تُحفظ بياناتي؟'),
'l.faq.a4': ('הכל נשמר מקומית במכשיר שלך. אין שרת, אין חשבון, אין מעקב.', 'Everything is stored locally in your browser. No server, no account, no tracking.', 'Tout est stocké localement dans ton navigateur. Pas de serveur, pas de compte, pas de pistage.', 'Всё хранится локально в браузере. Ни сервера, ни аккаунта, ни слежки.', 'كل شيء يُحفظ محلياً في متصفحك. لا خادم ولا حساب ولا تتبّع.'),
'l.faq.q6':      ('זה מתאים לי?', 'Is it right for me?', 'Est-ce que ça me convient ?',
                  'Это мне подойдёт?', 'هل يناسبني؟'),
'l.faq.a6': ('כן. השאלון, היעדים והעומסים באימון נבנים לפי מה שאמרת על עצמך, כך ששני אנשים שונים לא מקבלים את אותן שאלות ולא את אותם תרגילים.', 'Yes. The check-in, the targets and the training loads are built from what you said about yourself, so two different people do not get the same questions or the same exercises.', "Oui. Le bilan, les objectifs et les charges d'entraînement se construisent à partir de ce que tu as dit de toi : deux personnes différentes n'ont ni les mêmes questions ni les mêmes exercices.", 'Да. Опрос, цели и нагрузки строятся на том, что ты рассказал{|а} о себе, поэтому двум разным людям не достанутся ни одинаковые вопросы, ни одинаковые упражнения.', 'نعم. الاستبيان والأهداف وأحمال التمرين تُبنى ممّا قلته عن نفسك، فلا يحصل شخصان مختلفان على الأسئلة نفسها ولا التمارين نفسها.'),

# ---------- landing: final ----------
'b.tag': ('כמה דקות ביום, כדי להוביל את עצמי במקום להיגרר.', 'A few minutes a day to lead myself, instead of being dragged along.', 'Quelques minutes pour diriger ma vie plutôt que de la subir.', 'Несколько минут в день, чтобы управлять собой, а не плыть по течению.', 'دقائق قليلة في اليوم، لأقود نفسي بدل أن أنجرف مع التيار.'),
'b.tag.n': ('כמה דקות ביום, כדי להוביל את עצמי במקום להיגרר.', 'A few minutes a day to lead myself, instead of being dragged along.', 'Quelques minutes pour diriger ma vie plutôt que de la subir.', 'Несколько минут в день, чтобы управлять собой, а не плыть по течению.', 'دقائق قليلة في اليوم، لأقود نفسي بدل أن أنجرف مع التيار.'),
'sp.line':       ('פחות לחכות. יותר לעשות. צעד קטן בכל יום.', 'Less waiting. More doing. One small step a day.',
                  'Moins attendre. Plus agir. Un petit pas chaque jour.', 'Меньше ждать. Больше делать. Маленький шаг каждый день.',
                  'انتظار أقل. فعل أكثر. خطوة صغيرة كل يوم.'),
'l.footer': ('פרואקטי · יוזמים. בוחרים. יוצרים מציאות.', 'Proacty · Take initiative. Make the call. Build your life.', "Proacty · Prends l'initiative. Décide. Construis ta vie.", 'Proacty · Проявляй инициативу. Выбирай. Создавай.', 'بروأكتي · بادر. اختر. اصنع واقعك.'),
}
