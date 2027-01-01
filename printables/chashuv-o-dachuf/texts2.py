# "Important or urgent?": a page before the rules that defines the two words with examples, and one
# practice case to answer together (Karen: "יש להגדיר עם דוגמאות בהתחלה… משה אוהב שהבית שלו יהיה מסודר")
from texts import T, nb
U={
'he':dict(lT='לפני שמתחילים: מה ההבדל?',
 imp='🎯 חשוב', impD='מה שחשוב לי: קשור למה שיקר לי, למטרות שלי ולאנשים שאני אוהב.', impE='למשל: להתקשר לסבתא, להתאמן לקראת משחק, לישון מספיק.',
 urg='⏳ דחוף', urgD='מה שדורש תשובה עכשיו: הזמן עומד להיגמר, או שמישהו מחכה.', urgE='למשל: הטלפון מצלצל, האוטובוס יוצא בעוד חמש דקות, מגישים מחר.',
 both='משימה יכולה להיות גם חשובה וגם דחופה, רק אחד מהשניים, או אף אחד מהם. וזה שונה מאדם לאדם.',
 qT='ארבעת הריבועים, עם דוגמה לכל אחד', qE={'now':'לסיים עבודה שמגישים מחר','plan':'להתאמן, לבקר את סבתא','short':'לענות מיד לכל הודעה בקבוצה','later':'לגלול בטלפון בלי מטרה'},
 pT='🧩 תרגול לפני המשחק', case='משה אוהב שהבית שלו יהיה מסודר, והמבט של הסביבה מאוד משפיע עליו. אורחים מגיעים בעוד שעה. עד כמה הסדר יהיה לו חשוב ודחוף?',
 ask='בספירה עד שלוש, כולם מצביעים על ריבוע בלוח. ואז קוראים יחד:',
 ans=['⭐ כנראה חשוב ודחוף. חשוב: הסדר והמבט של האחרים חשובים לו. דחוף: האורחים מגיעים בעוד שעה.','📅 ואם האורחים מגיעים רק בשבוע הבא? אז חשוב, לא דחוף: מתכננים מתי.','⏰ ומי שהסדר לא כל כך חשוב לו? אצלו אותה משימה תהיה אולי דחופה, אבל לא חשובה. על זה המשחק: אין ריבוע נכון, יש מה שחשוב לכל אחד.'],
 kitL='דף „לפני שמתחילים”: מה ההבדל בין חשוב לדחוף, ותרגול אחד', prep0='לפני הסבב הראשון קוראים יחד את דף „לפני שמתחילים” ועושים את התרגול. '),
'fr':dict(lT='Avant de commencer : quelle différence ?',
 imp='🎯 Important', impD='Ce qui compte pour moi : c’est lié à ce qui m’est cher, à mes objectifs, aux personnes que j’aime.', impE='Par exemple : appeler sa grand-mère, s’entraîner pour un match, dormir assez.',
 urg='⏳ Urgent', urgD='Ce qui demande une réponse tout de suite : le temps presse, ou quelqu’un attend.', urgE='Par exemple : le téléphone sonne, le bus part dans cinq minutes, c’est à rendre demain.',
 both='Une tâche peut être importante et urgente, l’un des deux seulement, ou ni l’un ni l’autre. Et ça change d’une personne à l’autre.',
 qT='Les quatre cases, avec un exemple pour chacune', qE={'now':'Finir un devoir à rendre demain','plan':'S’entraîner, rendre visite à sa grand-mère','short':'Répondre tout de suite à chaque message du groupe','later':'Faire défiler son téléphone sans but'},
 pT='🧩 D’abord, un essai', case='Paul aime que sa maison soit bien rangée, et le regard des autres compte beaucoup pour lui. Des invités arrivent dans une heure. À quel point ranger sera-t-il important et urgent pour lui ?',
 ask='À trois, tout le monde montre une case du plateau. Puis on lit ensemble :',
 ans=['⭐ Sans doute important et urgent. Important : l’ordre et le regard des autres comptent pour lui. Urgent : les invités arrivent dans une heure.','📅 Et si les invités ne viennent que la semaine prochaine ? Alors important, pas urgent : on planifie quand.','⏰ Et quelqu’un pour qui l’ordre compte peu ? Pour lui, la même tâche sera peut-être urgente, mais pas importante. C’est tout le jeu : il n’y a pas de bonne case, il y a ce qui compte pour chacun.'],
 kitL='Une page « Avant de commencer » : la différence entre important et urgent, et un essai', prep0='Avant le premier tour, on lit ensemble la page « Avant de commencer » et on fait l’essai. '),
'en':dict(lT='Before we start: what’s the difference?',
 imp='🎯 Important', impD='What matters to me: it’s linked to what I care about, my goals and the people I love.', impE='For example: calling Grandma, training for a match, getting enough sleep.',
 urg='⏳ Urgent', urgD='What asks for an answer now: time is running out, or someone is waiting.', urgE='For example: the phone is ringing, the bus leaves in five minutes, it’s due tomorrow.',
 both='A task can be both important and urgent, just one of the two, or neither. And it differs from person to person.',
 qT='The four squares, with an example for each', qE={'now':'Finishing homework that’s due tomorrow','plan':'Training, visiting Grandma','short':'Answering every group message at once','later':'Scrolling on the phone for no reason'},
 pT='🧩 A practice round first', case='Sam likes his home to be tidy, and what people around him think affects him a lot. Guests are arriving in an hour. How important and how urgent will tidying up be for him?',
 ask='On three, everyone points to a square on the board. Then read together:',
 ans=['⭐ Most likely important and urgent. Important: tidiness and what others think matter to him. Urgent: the guests arrive in an hour.','📅 And if the guests only come next week? Then important, not urgent: plan when.','⏰ And someone for whom tidiness doesn’t matter much? For them the same task may be urgent, but not important. That’s the game: there’s no right square, just what matters to each person.'],
 kitL='A “Before we start” page: the difference between important and urgent, and one practice round', prep0='Before the first turn, read the “Before we start” page together and do the practice round. '),
}
U['fr']=nb(U['fr'])
for l,u in U.items():
    t=T[l]; t['learn']=u
    t['kit']=t['kit'][:1]+[u['kitL']]+t['kit'][1:]
    t['prep']=u['prep0']+t['prep']
    t['hp']=t['hp'].replace('16 עמודי A4','17 עמודי A4').replace('16 pages A4','17 pages A4').replace('16 A4 pages','17 A4 pages')
