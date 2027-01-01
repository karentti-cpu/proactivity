# "בשביל מה?" — situations and paths. Rows: (emoji, he, fr, en, ru, ar)
N='\u00a0'
SIT={
'a1':[
('🍦','הגלידה נפלה על הרצפה','La glace est tombée par terre','The ice cream fell on the floor','Мороженое упало на пол','سقطت البوظة على الأرض'),
('🌧️','יורד גשם, ואי אפשר לצאת לגינה','Il pleut, on ne peut pas aller au parc','It’s raining, so we can’t go to the park','Идёт дождь, и нельзя пойти на площадку','إنها تمطر، ولا يمكننا الخروج إلى الحديقة'),
('👶','נולד לנו תינוק בבית','Un bébé est arrivé à la maison','A new baby at home','Дома появился малыш','وُلد طفل جديد في بيتنا'),
('🧸','חבר בגן עצוב היום','Un copain de la maternelle est triste aujourd’hui','A friend at kindergarten is sad today','Друг в садике сегодня грустит','صديق في الروضة حزين اليوم'),
('🏗️','המגדל שבניתי נפל','Ma tour s’est écroulée','My tower fell down','Моя башня упала','سقط البرج الذي بنيته'),
('🛏️','צריך ללכת לישון, ועוד לא בא לי','C’est l’heure de dormir, et je n’ai pas envie','It’s bedtime, and I don’t feel like it','Пора спать, а мне не хочется','حان وقت النوم، ولا أرغب في ذلك بعد'),
('🎂','יום הולדת לסבתא','C’est l’anniversaire de mamie','It’s Grandma’s birthday','У бабушки день рождения','عيد ميلاد جدّتي'),
('🌱','שתלנו זרע בעציץ','On a planté une graine dans un pot','We planted a seed in a pot','Мы посадили семечко в горшок','زرعنا بذرة في أصيص'),
('🐕','הכלב של השכנים לבד בחצר','Le chien des voisins est seul dans le jardin','The neighbours’ dog is alone in the yard','Соседская собака одна во дворе','كلب الجيران وحده في الساحة'),
('🚗','נסיעה ארוכה באוטו','Un long trajet en voiture','A long car ride','Долгая поездка на машине','رحلة طويلة بالسيارة'),
('🖍️','ציור שלא יצא כמו שרציתי','Un dessin qui n’est pas comme je voulais','A drawing that didn’t turn out the way I wanted','Рисунок получился не таким, как хотелось','رسمة لم تخرج كما أردت'),
('🏠','עוברים לבית חדש','On déménage dans une nouvelle maison','We’re moving to a new home','Мы переезжаем в новый дом','ننتقل إلى بيت جديد'),
('🤧','יום בבית כי הגרון כואב','Une journée à la maison, parce que j’ai mal à la gorge','A day at home with a sore throat','День дома, потому что болит горло','يوم في البيت لأن حلقي يؤلمني'),
('🥕','עוזרים להכין ארוחת ערב','On aide à préparer le dîner','Helping to make dinner','Помогаем готовить ужин','نساعد في تحضير العشاء'),
('🌙','קצת חושך בחדר בלילה','Il fait un peu noir dans la chambre la nuit','It’s a bit dark in my room at night','Ночью в комнате немного темно','الغرفة معتمة قليلًا في الليل')],
'a2':[
('📝','ציון נמוך במבחן','Une mauvaise note à un contrôle','A low mark on a test','Плохая оценка за контрольную','علامة منخفضة في الامتحان'),
('⚽','הקבוצה שלנו הפסידה','Notre équipe a perdu','Our team lost','Наша команда проиграла','خسر فريقنا'),
('🧹','התור שלי לסדר את הכיתה','C’est mon tour de ranger la classe','My turn to tidy the classroom','Моё дежурство по классу','دوري في ترتيب الصف'),
('👋','מישהו חדש בכיתה','Un nouvel élève dans la classe','A new kid in class','Новенький в классе','تلميذ جديد في الصف'),
('🎹','אימון ארוך על כלי הנגינה','Un long entraînement à l’instrument','A long practice on my instrument','Долгие занятия на инструменте','تدريب طويل على آلتي الموسيقية'),
('👵','סבתא גרה רחוק','Mamie habite loin','Grandma lives far away','Бабушка живёт далеко','جدّتي تسكن بعيدًا'),
('🛋️','מישהו במשפחה צריך עכשיו הרבה מנוחה','Quelqu’un de la famille a besoin de beaucoup de repos en ce moment','Someone in the family needs a lot of rest right now','Кому-то в семье сейчас нужно много отдыхать','أحد أفراد العائلة يحتاج الآن إلى راحة كثيرة'),
('🎒','יום ראשון בבית ספר חדש','Premier jour dans une nouvelle école','First day at a new school','Первый день в новой школе','اليوم الأول في مدرسة جديدة'),
('🐱','החתול שלנו כבר זקן','Notre chat est devenu vieux','Our cat is getting old','Наш кот уже старенький','قطّنا أصبح عجوزًا'),
('🧳','חבר טוב עבר לעיר אחרת','Un bon copain a déménagé dans une autre ville','A good friend moved to another town','Хороший друг переехал в другой город','صديق عزيز انتقل إلى مدينة أخرى'),
('🥵','טיול שנתי ביום חם','La sortie scolaire un jour de grosse chaleur','The school trip on a very hot day','Школьная экскурсия в жаркий день','الرحلة المدرسية في يوم حار'),
('🧒','אח קטן רוצה לשחק דווקא עכשיו','Mon petit frère veut jouer justement maintenant','My little brother wants to play right now','Младший брат хочет играть именно сейчас','أخي الصغير يريد أن يلعب الآن بالذات'),
('🎈','לא הזמינו אותי למסיבה','Pas d’invitation pour moi à la fête','I wasn’t invited to the party','Меня не позвали на праздник','لم تتمّ دعوتي إلى الحفلة'),
('🪙','יש לי קצת דמי כיס','J’ai un peu d’argent de poche','I have a little pocket money','У меня есть немного карманных денег','معي بعض المصروف'),
('🏖️','החופשה בוטלה','Les vacances sont annulées','The holiday was cancelled','Поездку на каникулы отменили','أُلغيت العطلة')],
'a4':[
('📚','תקופת מבחנים ארוכה','Une longue période d’examens','A long exam period','Долгий период экзаменов','فترة امتحانات طويلة'),
('💬','ריב עם חבר קרוב','Une dispute avec un ami proche','A fight with a close friend','Ссора с близким другом','خلاف مع صديق مقرّب'),
('🧑‍🍳','משמרת משעממת בעבודה הראשונה','Un service ennuyeux dans mon premier job','A boring shift at my first job','Скучная смена на первой работе','مناوبة مملة في عملي الأول'),
('🏠','משהו בבית השתנה, ולא אנחנו בחרנו בזה','Quelque chose a changé à la maison, et ce n’est pas nous qui l’avons choisi','Something changed at home, and we didn’t choose it','Дома что-то изменилось, и не мы это выбрали','شيء ما تغيّر في البيت، ولسنا من اختاره'),
('🎭','לא התקבלתי לנבחרת או להצגה','Pas de place pour moi dans l’équipe ou le spectacle','I didn’t get into the team or the show','Меня не взяли в команду или в спектакль','لم يتمّ قبولي في الفريق أو المسرحية'),
('🤝','התנדבות בשבת בבוקר','Du bénévolat le samedi matin','Volunteering on a Saturday morning','Волонтёрство в субботу утром','تطوّع صباح يوم السبت'),
('🕯️','תקופה עצובה במשפחה','Une période triste dans la famille','A sad time in the family','Грустное время в семье','فترة حزينة في العائلة'),
('👴','סבא צריך עכשיו הרבה עזרה','Papi a besoin de beaucoup d’aide en ce moment','Grandpa needs a lot of help right now','Дедушке сейчас нужно много помощи','جدّي يحتاج الآن إلى مساعدة كثيرة'),
('📵','שבוע בלי טלפון בטיול','Une semaine sans téléphone pendant un voyage','A week without my phone on a trip','Неделя без телефона в поездке','أسبوع بلا هاتف في رحلة'),
('🩹','פציעה שעוצרת את האימונים','Une blessure qui arrête l’entraînement','An injury that stops my training','Травма, из-за которой пришлось прервать тренировки','إصابة توقف تدريباتي'),
('🎓','עוד לא יודעים מה רוצים לעשות בחיים','On ne sait pas encore ce qu’on veut faire plus tard','Not knowing yet what I want to do in life','Пока не знаю, чем хочу заниматься в жизни','لا أعرف بعد ماذا أريد أن أفعل في حياتي'),
('🧍','מישהו בכיתה נשאר לבד','Quelqu’un de la classe reste tout seul','Someone in my class is left on their own','Кто-то в классе всё время один','أحدهم في الصف يبقى وحيدًا'),
('🌍','חדשות מדאיגות בעולם','Des nouvelles inquiétantes dans le monde','Worrying news in the world','Тревожные новости в мире','أخبار مقلقة في العالم'),
('🎸','תחביב שאף אחד סביבי לא מבין','Une passion que personne autour de moi ne comprend','A hobby nobody around me gets','Увлечение, которое никто вокруг не понимает','هواية لا يفهمها أحد من حولي'),
('✈️','חבר קרוב עובר לגור בארץ אחרת','Un ami proche part vivre dans un autre pays','A close friend is moving to another country','Близкий друг переезжает в другую страну','صديق مقرّب ينتقل للعيش في بلد آخر')],
'a3':[
('⏳','המתנה ארוכה אצל הרופא','Une longue attente chez le médecin','A long wait at the doctor’s','Долгое ожидание у врача','انتظار طويل عند الطبيب'),
('🍽️','ארוחה גדולה עם כל המשפחה','Un grand repas avec toute la famille','A big meal with the whole family','Большой обед всей семьёй','وجبة كبيرة مع كل العائلة'),
('📦','עוברים דירה','On déménage','Moving house','Переезжаем','ننتقل إلى شقة جديدة'),
('👵','סבתא כבר לא זוכרת הכול','Mamie ne se souvient plus de tout','Grandma doesn’t remember everything anymore','Бабушка уже не всё помнит','جدّتي لم تعد تتذكّر كل شيء'),
('💼','יום עבודה ארוך לאחד ההורים','Une longue journée de travail pour l’un des parents','A long workday for one of the parents','Долгий рабочий день у одного из родителей','يوم عمل طويل لأحد الوالدين'),
('🌿','גינה קטנה במרפסת','Un petit potager sur le balcon','A little garden on the balcony','Маленький сад на балконе','حديقة صغيرة على الشرفة'),
('🐾','המקום של הכלב שלנו ריק עכשיו','La place de notre chien est vide maintenant','Our dog’s spot is empty now','Место нашей собаки теперь пустое','مكان كلبنا فارغ الآن'),
('🤒','כל המשפחה חולה באותו שבוע','Toute la famille est malade la même semaine','The whole family is sick the same week','Вся семья болеет в одну неделю','كل العائلة مريضة في الأسبوع نفسه'),
('🎉','מכינים הפתעה לאחד מבני המשפחה','On prépare une surprise pour quelqu’un de la famille','Planning a surprise for someone in the family','Готовим сюрприз для кого-то из семьи','نحضّر مفاجأة لأحد أفراد العائلة'),
('🚙','פקק ארוך בדרך לחופשה','Un long bouchon sur la route des vacances','A long traffic jam on the way to a holiday','Длинная пробка по дороге в отпуск','زحمة سير طويلة في الطريق إلى العطلة'),
('📞','מישהו מהמשפחה גר עכשיו רחוק','Quelqu’un de la famille vit loin en ce moment','Someone in the family lives far away for now','Кто-то из семьи сейчас живёт далеко','أحد أفراد العائلة يسكن بعيدًا الآن'),
('🧩','פאזל של אלף חלקים','Un puzzle de mille pièces','A thousand-piece puzzle','Пазл из тысячи деталей','لعبة تركيب من ألف قطعة'),
('💸','החודש מוותרים על משהו שרצינו','Ce mois-ci, on renonce à quelque chose qu’on voulait','This month we give up something we wanted','В этом месяце отказываемся от чего-то желанного','هذا الشهر نتخلّى عن شيء أردناه'),
('🏘️','שכנה מבוגרת גרה לבד','Une voisine âgée vit seule','An elderly neighbour lives alone','Пожилая соседка живёт одна','جارة مسنّة تعيش وحدها'),
('🌦️','חג שלא הולך לפי התוכנית','Une fête qui ne se passe pas comme prévu','A holiday that doesn’t go to plan','Праздник, который идёт не по плану','عيد لا يسير حسب الخطة')]}
# paths: key, emoji, colour, name, question (8+), question (4–7), examples. Each text: (he, fr, en, ru, ar)
PATHS=[
('give','🎁','#C9821F',
 ('לתת','Donner','Giving','Отдавать','العطاء'),
 ('מה אפשר לעשות, ליצור או לתת כאן, ולמי?','Que peut-on faire, créer ou offrir ici, et pour qui'+N+'?','What could we do, make or give here, and for whom?','Что здесь можно сделать, создать или дать, и для кого?','ماذا يمكن أن نفعل أو نصنع أو نعطي هنا، ولمن؟'),
 ('מה אפשר לעשות או לתת?','Que peut-on faire ou donner'+N+'?','What could we do or give?','Что можно сделать или подарить?','ماذا يمكن أن نفعل أو نعطي؟'),
 ('למשל: לעזור, להכין משהו, לשתף, ללמד מישהו.','Par exemple'+N+': aider, fabriquer quelque chose, partager, apprendre quelque chose à quelqu’un.','For example: help, make something, share, teach someone.','Например: помочь, сделать что-то, поделиться, научить кого-то.','مثلًا: أن نساعد، أن نصنع شيئًا، أن نشارك، أن نعلّم أحدًا.')),
('live','❤️','#B5523B',
 ('לחוות ולאהוב','Vivre et aimer','Experiencing and loving','Переживать и любить','أن نعيش ونحبّ'),
 ('מה אפשר לחוות, ללמוד או להעריך כאן, ומי חשוב לנו בזה?','Que peut-on vivre, apprendre ou apprécier ici, et qui compte pour nous'+N+'?','What could we experience, learn or appreciate here, and who matters to us in it?','Что здесь можно пережить, узнать или оценить, и кто нам в этом дорог?','ماذا يمكن أن نعيش أو نتعلّم أو نقدّر هنا، ومن المهمّ لنا في ذلك؟'),
 ('ממה אפשר ליהנות, ומי אוהב אותנו?','De quoi peut-on profiter, et qui nous aime'+N+'?','What could we enjoy, and who loves us?','Чему можно порадоваться, и кто нас любит?','بماذا يمكن أن نستمتع، ومن يحبّنا؟'),
 ('למשל: לשים לב למשהו יפה, ללמוד משהו חדש, להיות יחד עם מי שאוהבים.','Par exemple'+N+': remarquer quelque chose de beau, apprendre quelque chose de nouveau, être avec quelqu’un qu’on aime.','For example: notice something beautiful, learn something new, be with someone we love.','Например: заметить что-то красивое, узнать новое, побыть с тем, кого любим.','مثلًا: أن نلاحظ شيئًا جميلًا، أن نتعلّم شيئًا جديدًا، أن نكون مع من نحبّ.')),
('stance','🧭','#3B5BA5',
 ('לבחור עמדה','Choisir son attitude','Choosing an attitude','Выбирать отношение','اختيار الموقف'),
 ('מה כאן אי אפשר לשנות, ואיך בוחרים לעמוד מולו?','Qu’est-ce qu’on ne peut pas changer ici, et quelle attitude choisit-on'+N+'?','What here can’t be changed, and how do we choose to face it?','Что здесь нельзя изменить, и как мы выбираем к этому относиться?','ما الذي لا يمكن تغييره هنا، وكيف نختار أن نقف أمامه؟'),
 ('מה מרגישים, ומה יכול לעזור כשאי אפשר לשנות?','Qu’est-ce qu’on ressent, et qu’est-ce qui peut aider quand on ne peut rien changer'+N+'?','What do we feel, and what could help when we can’t change it?','Что мы чувствуем, и что может помочь, когда ничего не изменить?','بماذا نشعر، وما الذي يمكن أن يساعدنا عندما لا نستطيع التغيير؟'),
 ('למשל: לתת מקום לעצב, סבלנות, אומץ, לבקש עזרה, לזכור מה חשוב לנו.','Par exemple'+N+': laisser de la place à la tristesse, la patience, le courage, demander de l’aide, se rappeler ce qui compte pour nous.','For example: making room for sadness, patience, courage, asking for help, remembering what matters to us.','Например: дать место грусти, терпение, смелость, просьба о помощи, память о том, что для нас важно.','مثلًا: أن نعطي مكانًا للحزن، الصبر، الشجاعة، طلب المساعدة، تذكّر ما يهمّنا.'))]
for a,v in SIT.items():
    assert len(v)==15,a
    for r in v: assert len(r)==6 and all(r),r
# the hard situations, told indirectly: the player can say what it is for them (Karen, 2027-01-01)
INDIRECT={('a2',6),('a4',3),('a4',6),('a4',7),('a3',3),('a3',6),('a3',10)}
# the adult version
SIT['a5']=[
('⏳', 'שבוע של עבודה משעממת', 'Une semaine de travail ennuyeux', 'A week of dull work', 'Неделя скучной работы', 'أسبوع من العمل المملّ'),
('🍼', 'לילות בלי שינה עם תינוק', 'Des nuits sans sommeil avec un bébé', 'Sleepless nights with a baby', 'Бессонные ночи с малышом', 'ليالٍ بلا نوم مع رضيع'),
('🏥', 'מישהו קרוב בבית חולים', 'Un proche à l’hôpital', 'Someone close in hospital', 'Близкий человек в больнице', 'شخص قريب في المستشفى'),
('🤲', 'מתנדבים פעם בשבוע', 'Faire du bénévolat une fois par semaine', 'Volunteering once a week', 'Волонтёрство раз в неделю', 'التطوّع مرّة في الأسبوع'),
('📦', 'עוברים לעיר חדשה', 'Déménager dans une nouvelle ville', 'Moving to a new city', 'Переезд в новый город', 'الانتقال إلى مدينة جديدة'),
('💼', 'עבודה שנגמרה פתאום', 'Un emploi qui s’arrête brusquement', 'A job that suddenly ended', 'Работа, которая внезапно закончилась', 'عمل انتهى فجأة'),
('🌅', 'בוקר שקט לפני שכולם קמים', 'Un matin calme avant que tout le monde se lève', 'A quiet morning before everyone wakes up', 'Тихое утро, пока все спят', 'صباح هادئ قبل أن يستيقظ الجميع'),
('🧓', 'מטפלים בהורה מבוגר', 'S’occuper d’un parent âgé', 'Caring for an elderly parent', 'Забота о пожилом родителе', 'رعاية أحد الوالدين المسنّين'),
('🎓', 'לומדים משהו חדש בגיל מבוגר', 'Apprendre quelque chose de nouveau à l’âge adulte', 'Learning something new as an adult', 'Учиться новому во взрослом возрасте', 'تعلّم شيء جديد في سنّ متقدّمة'),
('🚑', 'תאונה קטנה שמשנה את התוכניות', 'Un petit accident qui change les projets', 'A small accident that changes plans', 'Небольшая авария меняет планы', 'حادث صغير يغيّر الخطط'),
('🍲', 'מבשלים לשכנים שנולד להם תינוק', 'Cuisiner pour des voisins qui viennent d’avoir un bébé', 'Cooking for neighbours who just had a baby', 'Готовить для соседей, у которых родился ребёнок', 'الطبخ لجيران رُزقوا بمولود'),
('💔', 'קשר שנגמר', 'Une relation qui se termine', 'A relationship that ended', 'Отношения, которые закончились', 'علاقة انتهت'),
('🎶', 'הופעה עם חברים ותיקים', 'Un concert avec de vieux amis', 'A concert with old friends', 'Концерт со старыми друзьями', 'حفل موسيقي مع أصدقاء قدامى'),
('🩺', 'אבחנה שמחייבת לשנות הרגלים', 'Un diagnostic qui oblige à changer ses habitudes', 'A diagnosis that means changing habits', 'Диагноз, из-за которого нужно менять привычки', 'تشخيص يفرض تغيير العادات'),
('🧑\u200d💼', 'עוזרים לעמית חדש להסתדר', 'Aider un nouveau collègue à trouver ses repères', 'Helping a new colleague settle in', 'Помочь новому коллеге освоиться', 'مساعدة زميل جديد على التأقلم')
]
INDIRECT|={('a5',2),('a5',5),('a5',11),('a5',13)}
