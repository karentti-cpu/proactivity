# "What gives it meaning?" with worked examples: each card shows one meaning and its why, then everyone
# adds as many as they can, each with a "because" (Karen: "המשחק יתן דוגמה למשמעות והשחקנים צריכים להוסיף כמה שיותר עם הסבר")
from texts import T, frfix
U={
'he':dict(
 exL='דוגמה',
 prep='מערבבים את קלפי המצבים של הגרסה שבחרתם ומניחים אותם בערימה. את קלפי הדרך מניחים ליד הלוח, גלויים: הם עוזרים כשאין רעיון.',
 turn=['מי שבתור שולף קלף מצב, וקורא בקול את המצב ואת הדוגמה שבתחתית הקלף: משמעות אחת, עם „כי…”.',
       'עכשיו סביב השולחן, החל ממי שבתור: כל אחד מוסיף עוד משמעות, עם „כי…”, ואומר באיזו דרך: 🎁 לתת, ❤️ לחוות ולאהוב או 🧭 לבחור עמדה.',
       'משמעות נחשבת רק עם הסבר: למה זה חשוב? אין תשובה נכונה: משמעות היא אישית.',
       'אין עוד רעיון? יוצאים מהסבב של הקלף הזה. כשכולם יצאו, עוברים לקלף הבא.',
       '✏️ אפשר לדייק את המקרה: לספר במילים שלנו מה קרה אצלנו, ולהתחיל בלי דוגמה.'],
 modes=[['🤝 כולם ביחד',['על כל משמעות עם „כי…” צובעים עלה בעץ שעל הלוח.','כשכל 12 העלים צבועים, העץ פורח וכולם מנצחים.','בלי שעון. למי שרוצה קצב: ⏱️ שתי דקות לכל קלף.']],
        ['🏆 תחרות: כל אחד לעצמו',['נקודה על כל משמעות עם „כי…”: מסמנים אותה בשורת הדרך שלה בכרטיס „המצפן שלי”.','+1 נוסף על דרך שעוד לא הופיעה בקלף הזה (גם הדוגמה נחשבת).','הראשון ל־7 נקודות מנצח.']],
        ['👥 זוגות',['שניים נגד שניים, ולכל זוג מצפן משותף.','השותף יכול לעזור, והנקודות משותפות.','הזוג הראשון ל־7 נקודות מנצח.']]],
 all0='לא מצביעים על התשובה „הכי טובה”: כל משמעות עם הסבר נחשבת.',
 bTip='במשחק „כולם ביחד”: על כל משמעות עם „כי…” צובעים עלה או מניחים עליו אסימון. 12 עלים, והעץ פורח.',
 kit2='75 קלפי מצבים בחמש גרסאות, כל אחד עם דוגמה למשמעות, ועוד 15 קלפים ריקים למצבים משלכם',
 ab=['מי שבתור קורא מצב ודוגמה למשמעות. סביב השולחן כל אחד מוסיף עוד משמעות, עם „כי…”, באחת משלוש הדרכים של ויקטור פרנקל.',
     'למצוא כמה שיותר משמעויות, כל אחת עם הסבר: למה זה חשוב?',
     '🤝 כולם ביחד: כשכל 12 העלים צבועים, העץ פורח. 🏆 תחרות ו־👥 זוגות: מי שמגיע ראשון ל־7 נקודות מנצח.']),
'fr':dict(
 exL='Exemple',
 prep='On mélange les cartes Situation de la version choisie pour en faire une pioche. Les cartes Chemin sont posées face visible près du plateau : elles aident quand on manque d’idées.',
 turn=['Le joueur dont c’est le tour pioche une carte Situation et lit à voix haute la situation et l’exemple en bas de la carte : un sens, avec son « parce que… ».',
       'Puis, autour de la table, en commençant par lui : chacun ajoute un autre sens, avec un « parce que… », et dit par quel chemin : 🎁 donner, ❤️ vivre et aimer, ou 🧭 choisir son attitude.',
       'Un sens ne compte qu’avec son pourquoi : pourquoi est-ce important ? Pas de bonne réponse : le sens est personnel.',
       'Plus d’idée ? On sort du tour pour cette carte. Quand tout le monde est sorti, on passe à la carte suivante.',
       '✏️ On peut préciser la situation : raconter avec nos mots ce qui s’est passé chez nous, et commencer sans l’exemple.'],
 modes=[['🤝 Tous ensemble',['Pour chaque sens avec un « parce que… », on colorie une feuille de l’arbre du plateau.','Quand les 12 feuilles sont coloriées, l’arbre fleurit et tout le monde gagne.','Sans minuteur. Pour qui aime la vitesse : ⏱️ deux minutes par carte.']],
        ['🏆 Compétition : chacun pour soi',['Un point par sens avec un « parce que… » : on le coche sur la ligne de son chemin, sur sa carte « Ma boussole ».','+1 de plus pour un chemin pas encore utilisé sur cette carte (l’exemple compte).','Le premier à 7 points gagne.']],
        ['👥 En binômes',['Deux contre deux, une boussole commune par binôme.','Le partenaire peut aider, et les points sont communs.','Le premier binôme à 7 points gagne.']]],
 all0='On ne vote pas pour la « meilleure » réponse : tout sens avec son pourquoi compte.',
 bTip='En mode Tous ensemble : pour chaque sens avec un « parce que… », on colorie une feuille ou on pose un jeton dessus. 12 feuilles, et l’arbre fleurit.',
 kit2='75 cartes Situation avec un exemple, en cinq versions, et 15 cartes vierges',
 ab=['Le joueur dont c’est le tour lit une situation et un exemple de sens. Autour de la table, chacun ajoute un autre sens, avec un « parce que… », par l’un des trois chemins de Viktor Frankl.',
     'Trouver le plus de sens possible, chacun avec son pourquoi : pourquoi est-ce important ?',
     '🤝 Tous ensemble : quand les 12 feuilles sont coloriées, l’arbre fleurit. 🏆 Compétition et 👥 binômes : le premier à 7 points gagne.']),
'en':dict(
 exL='Example',
 prep='Shuffle the situation cards of the version you chose into a pile. Lay the path cards face up by the board: they help when you’re out of ideas.',
 turn=['The player whose turn it is draws a situation card and reads aloud the situation and the example at the bottom: one meaning, with its “because…”.',
       'Then around the table, starting with that player: everyone adds another meaning, with a “because…”, and says which path: 🎁 giving, ❤️ experiencing and loving, or 🧭 choosing an attitude.',
       'A meaning counts only with its why: why does it matter? There’s no right answer: meaning is personal.',
       'Out of ideas? You leave the round for this card. When everyone is out, move on to the next card.',
       '✏️ You can make it specific: say in your own words what happened for you, and start without the example.'],
 modes=[['🤝 All together',['For each meaning with a “because…”, colour a leaf of the tree on the board.','When all 12 leaves are coloured, the tree is in bloom and everyone wins.','No timer. For those who like speed: ⏱️ two minutes per card.']],
        ['🏆 Competition: every player for themselves',['A point for each meaning with a “because…”: tick it in its path’s row on your “My compass” card.','+1 more for a path not yet used on this card (the example counts).','The first to 7 points wins.']],
        ['👥 Pairs',['Two against two, one shared compass per pair.','Partners can help, and the points are shared.','The first pair to 7 points wins.']]],
 all0='Nobody votes for the “best” answer: every meaning with its why counts.',
 bTip='In All together mode: for each meaning with a “because…”, colour a leaf or put a token on it. 12 leaves, and the tree is in bloom.',
 kit2='75 situation cards in five versions, each with an example of meaning, plus 15 blank cards for your own situations',
 ab=['The player whose turn it is reads a situation and an example of meaning. Around the table, everyone adds another meaning, with a “because…”, in one of Viktor Frankl’s three paths.',
     'Find as many meanings as you can, each with its why: why does it matter?',
     '🤝 All together: when all 12 leaves are coloured, the tree is in bloom. 🏆 Competition and 👥 Pairs: the first to 7 points wins.']),
}
for l,u in U.items():
    if l=='fr': u=frfix(u)
    t=T[l]
    for k in ('exL','prep','turn','modes','bTip','ab'): t[k]=u[k]
    t['all']=[u['all0']]+t['all'][1:]
    t['kit']=t['kit'][:2]+[u['kit2']]+t['kit'][3:]
