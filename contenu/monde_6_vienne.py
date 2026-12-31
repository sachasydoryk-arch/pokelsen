"""ROUTE PURE et VIENNE."""
from cartes import Carte
from monde import maison, bu, librairie
from monde_4_institution import tram

r = Carte('RoutePure', 'ROUTE PURE', 'pk_dehors', 20, 36, '.', 'ROUTE', 'MUSIC_ROUTE_37', 'VIENNE', 'S', pal='PALETTE_AUTO')
r.cadre('S', 2).r(9, 0, 2, 36, 'd')
for y in (6, 14, 22, 30):       # allées symétriques
    r.r(3, y, 5, 3, '"').r(12, y, 5, 3, '"'); r.g[y + 4][7] = r.g[y + 4][12] = 'I'
for y in (4, 12, 20, 28): r.r(2, y, 6, 1, 'f'); r.r(12, y, 6, 1, 'f'); r.g[y][5] = '.'; r.g[y][14] = '.'
r.relie('north', 'Vienne', -5).relie('south', 'Upsal', -2)
r.sauvages(12, [('PYRAMIOU', 30), ('SYLLOGIS', 31), ('GARDESCEAU', 32), ('ARTICLON', 31), ('DOCTRIBOU', 32), ('COURSUPREM', 33), ('NEGALEX', 36)], [('PYRAMIOU', 30), ('SYLLOGIS', 31), ('DOCTRIBOU', 32), ('SOUPCON', 31), ('DECONSTRUX', 33), ('COLLECTIF', 32), ('NEGALEX', 36)])
r.panneau(12, 33, "ROUTE PURE | Prière de laisser à l'entrée : morale, politique, psychologie et parapluies.")
r.juriste(7, 27, 'professeur', 'd', 2, 'GENTLEMAN', 4, "Avez-vous déclaré vos jugements de valeur ?", "Vous passez. À regret.", "La science du droit décrit des normes. Elle n'en pose pas. C'est reposant.")
r.juriste(12, 23, 'doctorante', 'g', 2, 'LASS', 5, "Imputation n'est pas causalité !", "Si ceci, doit être cela.", "« Si A est, B doit être. » J'ai fait broder la phrase sur un coussin.", 'BLUE')
r.juriste(7, 15, 'magistrat', 'd', 2, 'COOLTRAINERM', 3, "Législateur négatif ! J'annule !", "Annulé.", "Le NEGALEX vit ici. On le voit peu : il ne dit que non.")
r.juriste(12, 11, 'avocate', 'g', 2, 'BEAUTY', 3, "Votre présence est contraire à la CONSTITUTION !", "Moyen écarté.", "VIENNE est juste au nord. Mange une SACHER avant de monter.")
r.objet(4, 9, 'ULTRA_BALL', 2).objet(15, 25, 'HYPER_POTION').objet(15, 17, 'PP_UP').objet(4, 33, 'LEFTOVERS').cache(14, 3, 'RARE_CANDY')

v = Carte('Vienne', 'VIENNE', 'pk_dehors', 40, 34, '.', 'TOWN', 'MUSIC_ECRUTEAK_CITY', 'VIENNE', 'T', pal='PALETTE_AUTO')
v.cadre('T', 2).r(19, 32, 2, 2, 'd')
v.r(14, 8, 12, 8, 'd').route('d', 2, (19, 8), (19, 32)).route('d', 2, (4, 17), (34, 17)).route('d', 2, (7, 26), (31, 26)).r(8, 15, 2, 3, 'd').r(28, 15, 2, 3, 'd')
v.tampon('pyramide', 15, 3).tampon('chaire', 6, 11).tampon('bu', 27, 13).tampon('librairie', 27, 21).tampon('maison', 7, 22).tampon('maison', 12, 22).tampon('fontaine', 23, 22).tampon('statue', 16, 10).tampon('statue', 23, 10)
v.r(28, 16, 1, 1, 'd').r(28, 24, 1, 2, 'd').r(8, 25, 1, 1, 'd').r(13, 25, 1, 1, 'd').r(3, 29, 14, 2, '*').r(23, 29, 14, 2, '*').r(3, 4, 10, 4, '~').r(3, 4, 10, 1, '-').r(28, 4, 9, 3, '*')
v.art(5, 19, 'I'); v.g[19][33] = 'I'; v.g[15][14] = v.g[15][25] = 'I'
v.var()
v.warp(19, 7, 'Pyr1', 's', 'pyr').warp(20, 7, 'Pyr1', 's', 'pyr2').warp(8, 14, 'ChaireVienne', 's', 'chaire').warp(28, 15, 'BuVienne', 's', 'bu').warp(28, 23, 'LibVienne', 's', 'lib').warp(8, 24, 'CafeVienne', 's', 'cafe').warp(13, 24, 'ArchivesVienne', 's', 'arch')
v.entree('setevent EVENT_PK_VIENNE_ATTEINTE')
v.panneau(18, 30, "VIENNE | Capitale de la pureté et de la pâtisserie.")
v.panneau(12, 15, "CHAIRE DE LA NORME | Titulaire : KELSEN | Les convictions restent au vestiaire.")
v.panneau(11, 25, "CAFÉ LANDTGERICHT | Cercle de Vienne, table du fond.")
v.lire(16, 11, "« La Hiérarchie ». Sur le socle : « Qui m'a posée ? »")
v.pnj(19, 8, 'huissier', [('sibadges', 5, ["Cinq compétences. Vous êtes habilité à entrer. | Qui m'habilite, moi, à vous habiliter ? Ne commençons pas.", ('mets', 'pyr_ouverte2'), ('disparait', 'pg2'), ('disparait', 'pg1')], ["L'accès à la PYRAMIDE requiert cinq compétences. | Vous n'en avez pas assez. La règle est posée, je ne la discute pas."])], 'bas', 'pg1', si='pyr_ouverte')
v.pnj(20, 8, 'huissier', ["Adressez-vous à mon supérieur. Il est à gauche."], 'bas', 'pg2', si='pyr_ouverte2')
v.pnj(22, 17, 'huissier', tram('VIENNE'), 'bas', pal='GREEN')
v.pnj(17, 20, 'etudiant', ["La PYRAMIDE est là depuis toujours. Un certain MERKL en a tracé les plans, mais c'est KELSEN qu'on invite."], 'erre')
v.pnj(30, 18, 'professeur', ["On me demande souvent ce qu'il y a au-dessus de la constitution. | Je réponds : la constitution d'avant. Et avant ? Avant, je change de sujet."], 'gd')
v.pnj(26, 28, 'vieux', ["Un mur de brume cachait le sommet. On disait que c'était normal, qu'il fallait supposer. | Depuis qu'il a disparu, on suppose moins bien."], 'tourne')
v.pnj(12, 18, 'avocate', ["Des capuches sont entrées cette nuit. Leur chef parlait fort. | Il disait qu'au-dessus des normes, il y a quelqu'un, pas quelque chose."], 'erre')
v.relie('south', 'RoutePure', 5)

bu('BuVienne', 'VIENNE', ('Vienne', 'bu'), [(8, 3, 'professeur', ["J'ai relu la deuxième édition. Elle fait deux fois la première. | Il a surtout ajouté des réponses."]), (9, 5, 'doctorante', ["Dernière relecture avant la PYRAMIDE. Sauvegarde ta partie, c'est une norme de prudence."])])
librairie('LibVienne', 'VIENNE', ('Vienne', 'lib'), 'MART_CIANWOOD', [(8, 4, 'vieux', ["Je cherche une édition originale de 1934. On me propose un poche."])])

# --------------------------------------------------------------------- café
c = maison('CafeVienne', 'VIENNE', 'ECRUTEAK_CITY', ('Vienne', 'cafe'), 'KKMFMMFMbb\n?CC???????')
c.g[3][2] = c.g[3][7] = c.g[5][7] = 'o'; c.g[4][2] = c.g[4][7] = 'h'
LEADERS = [('BUGNET', 'FALKNER'), ('GROTIUS', 'WHITNEY'), ('HAURIOU', 'BUGSY'), ('ROSS', 'MORTY'), ('KELSEN', 'PRYCE')]
c.pnj(4, 2, 'libraire', [('si', 'fini', [('oui', "Le COLLOQUE est ouvert ! Les titulaires des cinq CHAIRES acceptent la discussion. Veux-tu intervenir ?", [
        ('menu', "Contre qui ?", [(n, [('combat', cl, 2, "Très intéressant. J'aurais une remarque, plutôt qu'une question."), ('argent', 3000), "Un défraiement de 3000 a été versé. Le délai fut de six mois, mais comme le temps passe !"]) for n, cl in LEADERS])], ["Le buffet reste ouvert."])],
    ["Bienvenue au CAFÉ. Un MACARON pour la route ?", ('si', 'cadeau_cafe', ["Un seul par norme."], [('donne', 'GOLD_BERRY', 3), ('mets', 'cadeau_cafe')])])], 'bas')
c.pnj(1, 3, 'professeur', ["MERKL : j'ai proposé la STUFENBAU, la construction par degrés. | HANS a trouvé ça très bien. C'est même devenu la sienne, un peu. | Je ne suis pas amer. Chaque degré exécute celui du dessus et crée celui du dessous. Même moi."], 'droite')
c.pnj(8, 3, 'maitre', ["VERDROSS : et moi je glisse un peu de droit naturel dans le café de tout le monde. | Personne n'a rien remarqué."], 'gauche', pal='GREEN')
c.pnj(8, 5, 'biblio', ["J'ai entendu dire qu'un bon juriste devait douter de tout, sauf de la date limite d'envoi."], 'gauche')
c = maison('ArchivesVienne', 'VIENNE', 'ECRUTEAK_CITY', ('Vienne', 'arch'), 'bbbbbbbbbb\nP????????P')
c.pnj(4, 2, 'biblio', ["Ce sont les archives de la PYRAMIDE. | Pour chaque norme, on note qui l'a posée et selon quelle norme. | Le premier dossier est vide. Il porte une étiquette : « à supposer ».", ('sicapture', 28, [('si', 'cadeau_28', ["Quel corpus !"], ["Vingt-huit CONCEPTS ! Voilà une doctrine complète. Prenez le CODE CIVIL, relié pleine peau. Il codifie sans jamais échouer.", ('donne', 'MASTER_BALL'), ('mets', 'cadeau_28')])], ["Avec vingt-huit CONCEPTS codifiés, vous auriez droit à notre plus belle reliure."])], 'bas')

# ----------------------------------------------------------- chaire de la norme
h = Carte('ChaireVienne', 'CHAIRE NORME', 'pk_interieur', 14, 24, ':', musique='MUSIC_GYM')
h.r(0, 0, 14, 1, 'M').tampon('tableau', 6, 0)
for k_, y in enumerate((18, 13, 8, 3)):          # degrés qui se resserrent
    m = 1 + k_
    h.r(0, y, 14, 1, 'M').r(6, y, 2, 1, 'r'); h.r(0, y - 4 if y > 3 else 1, m, 4 if y > 3 else 2, 'B').r(14 - m, y - 4 if y > 3 else 1, m, 4 if y > 3 else 2, 'B')
h.r(6, 1, 2, 22, 'r').r(6, 23, 2, 1, 'x').r(0, 23, 6, 1, 'M').r(8, 23, 6, 1, 'M').warp(6, 23, 'Vienne', 'chaire', 's').warp(7, 23, 'Vienne', 'chaire')
DEG = [(18, 'RÈGLEMENT', 'SCHOOLBOY', 6, 'etudiant', "Je suis le RÈGLEMENT. J'exécute la LOI.", "Annulé pour excès de pouvoir."),
       (13, 'LOI', 'BEAUTY', 4, 'avocate', "Je suis la LOI. J'exécute la CONSTITUTION, quand j'y pense.", "Non conforme."),
       (8, 'CONSTITUTION', 'COOLTRAINERM', 4, 'magistrat', "Je suis la CONSTITUTION. Au-dessus de moi, on suppose.", "Révisée.")]
for y, n, cl, k_, sp, vu, bat in DEG:
    e = f'degre_{n.lower().replace("è", "e")}'; 
    for i, x in enumerate((6, 7)):
        o = f'd{y}{i}'
        h.pnj(x, y, sp, ([vu + " | Pour monter, il faut me passer dessus.", ('combat', cl, k_, bat), "L'étage supérieur te regarde.", ('mets', e + 'b'), ('disparait', f'd{y}1'), ('disparait', o)] if i == 0 else ["Je suis l'exemplaire du dessus de la pile. Voyez l'original, à gauche."]), 'bas', o, si=e + ('' if i == 0 else 'b'))
h.pnj(6, 1, 'professeur', [('si', 'badge5', ["Au sommet, ne cherchez ni un dieu ni un maître. | Et soyez prudent avec cet homme : il a toujours su très bien écrire."],
    ["KELSEN : vous avez monté les degrés dans l'ordre. C'est déjà une réponse. | On me reproche d'avoir vidé le droit de tout contenu. J'ai seulement refusé de confondre. | L'un dit : le droit, c'est le juste. L'autre : le droit, c'est le fort. Je demande : selon quelle norme ? | Examinons la validité de votre présence.",
     ('combat', 'PRYCE', 1, "Votre victoire est un fait. Je vous l'impute volontiers."), ('badge', 'ENGINE_MINERALBADGE', 'DE CONTRÔLE'), ('mets', 'badge5'),
     "Avec la cinquième compétence, la PYRAMIDE vous est ouverte. | Le sommet n'a pas été volé. On a seulement cessé de le présupposer. | SCHMITT veut y asseoir un homme. Empêchez-le. | Emportez cette thèse : ANTINOMIE. À manier avec soin.", ('donne', 'TM_TOXIC')])], 'bas', 'kelsen')
h.pnj(9, 21, 'etudiant', ["CHAIRE DE LA NORME ! Un FAIT ne peut rien contre une NORME. | Avec RÉALISTE et DÉCISION, on la fait vaciller. | KELSEN répond que ce n'est qu'un vacillement de fait."], 'gauche')
