"""TEXTOPOLIS, cité de l'exégèse, et le CHEMIN DU COMMENTAIRE."""
from cartes import Carte
from monde import maison, bu, librairie

t = Carte('Textopolis', 'TEXTOPOLIS', 'pk_dehors', 32, 28, '.', 'TOWN', 'MUSIC_VIOLET_CITY', 'TEXTO', 'T', pal='PALETTE_AUTO')
t.cadre('T', 2).r(15, 26, 2, 2, 'c').r(30, 14, 2, 2, 'd')
t.r(12, 9, 8, 14, 'd').route('d', 2, (5, 14), (30, 14)).route('d', 1, (5, 19), (24, 19)).route('d', 2, (15, 22), (15, 26)).r(6, 19, 1, 2, 'd').r(4, 10, 2, 5, 'd').r(25, 10, 2, 5, 'd')
t.tampon('chaire', 12, 5).tampon('bu', 5, 16).tampon('librairie', 22, 16).tampon('maison', 4, 7).tampon('maison', 24, 7).tampon('fontaine', 15, 11)
t.r(3, 23, 10, 2, '*').r(19, 23, 10, 2, '*').art(11, 10, 'I'); t.g[10][18] = 'I'; t.g[17][12] = t.g[17][19] = 'I'
t.var()
t.warp(6, 18, 'BuTexto', 's', 'bu').warp(23, 18, 'LibTexto', 's', 'lib').warp(14, 8, 'ChaireTexto', 's', 'chaire').warp(5, 9, 'AntinomiesTexto', 's', 'ant').warp(25, 9, 'CollecTexto', 's', 'col')
t.panneau(17, 24, "TEXTOPOLIS | « La Loi, toute la Loi, rien que la Loi. »")
t.panneau(17, 9, "CHAIRE DES TEXTES | Titulaire : BUGNET | « Je ne connais pas le droit civil. »")
t.pnj(10, 15, 'professeur', ["Ici, tout est écrit. Même les rues ont des alinéas. | Tu es au 14, alinéa 2, troisième tiret."], 'erre')
t.pnj(22, 14, 'avocate', ["On m'a donné rendez-vous « à la présente ». | J'attends depuis lundi."], 'tourne')
t.pnj(20, 20, 'etudiant', ["BUGNET ne reçoit que ceux qui savent lire. | Dans sa CHAIRE, réponds aux statues. Si tu te trompes, elles se fâchent."], 'gd')
t.pnj(27, 13, 'huissier', [('si', 'agents_texto', ["Ces gens en capuche parlaient d'état d'exception. | Ils ont dit : « bientôt, plus besoin de textes ». Quelle vulgarité."], ["Circulez. Enfin, si un texte vous y autorise."])], 'gauche')
t.relie('south', 'SentierFaits', 3).relie('east', 'CheminComment', 3)

bu('BuTexto', 'TEXTOPOLIS', ('Textopolis', 'bu'), [(7, 5, 'etudiant', ["Tes CONCEPTS sont relus, reliés et remis en rayon. C'est gratuit. | C'est le service public, profitons-en."]), (9, 3, 'professeur', ["Le PC du fond ouvre les ARCHIVES. On y range les CONCEPTS qu'on ne défend plus."])])
librairie('LibTexto', 'TEXTOPOLIS', ('Textopolis', 'lib'), 'MART_CHERRYGROVE', [(8, 4, 'doctorante', ["Les CODES coûtent cher, et on en rachète un chaque année. | C'est le même, avec un autre bandeau."])])

c = maison('AntinomiesTexto', 'TEXTOPOLIS', 'VIOLET_CITY', ('Textopolis', 'ant'))
c.g[3][4] = c.g[3][5] = 'o'
c.pnj(4, 2, 'professeur', ["J'étudie les antinomies. Quand deux normes se contredisent, trois critères au choix. | Lequel t'intéresse ?",
    ('menu', "Quel critère ?", [('SUPERIOR', ["La norme supérieure l'emporte. | Un CONCEPT de rang plus élevé que l'adversaire frappe un quart plus fort. De rang plus bas, un quart moins fort."]),
     ('POSTERIOR', ["La norme postérieure l'emporte. | Au tour où un CONCEPT entre en scène, il frappe un quart plus fort. Pense à changer !"]),
     ('SPECIALIS', ["La norme spéciale déroge. | Un CONCEPT qui use d'une capacité de son propre type frappe moitié plus fort."])]),
    ('si', 'cadeau_antinomies', ["Et si les critères se contredisent entre eux ? | Alors, mon petit, il faut un colloque."], ["Tu écoutes bien. Tiens, un CO-AUTEUR. Il partage l'expérience sans rien faire.", ('donne', 'EXP_SHARE'), ('mets', 'cadeau_antinomies')])], 'bas')

c = maison('CollecTexto', 'TEXTOPOLIS', 'VIOLET_CITY', ('Textopolis', 'col'))
c.pnj(5, 3, 'biblio', ["Je reconstitue la doctrine en entier. Pas les auteurs, hein : les discours.", ('sicapture', 12, [('si', 'cadeau_douze', ["Quel corpus !"], ["Douze CONCEPTS codifiés ! C'est déjà un corpus. Tiens.", ('donne', 'TM_REST'), ('donne', 'SCOPE_LENS'), ('mets', 'cadeau_douze')])], ["Reviens quand tu auras codifié douze CONCEPTS. | En dessous, ce n'est pas un corpus, c'est une anecdote."])], 'bas')

# ------------------------------------------------------------ chaire des textes
c = Carte('ChaireTexto', 'CHAIRE TEXTES', 'pk_interieur', 14, 20, '.', musique='MUSIC_GYM')
c.r(0, 0, 14, 1, 'B').r(6, 1, 2, 19, 'r').tampon('tableau', 6, 0)
for y in (5, 9, 13): c.r(0, y, 14, 1, 'B'); c.r(6, y, 2, 1, 'r')
for y in (7, 11, 15): c.r(1, y, 4, 1, 'g'); c.r(9, y, 4, 1, 'g')
for y in (2, 17): c.g[y][4] = c.g[y][9] = 'I'
c.r(6, 19, 2, 1, 'x').warp(6, 19, 'Textopolis', 'chaire', 's').warp(7, 19, 'Textopolis', 'chaire')
Q = [(13, 1, "Une statue parle : « L'interprétation cesse quand le texte est... »", [('OBSCUR', 0), ('CLAIR', 1), ('ABROGÉ', 0)], 'SCHOOLBOY', 1, "« Interpretatio cessat in claris. » Encore faut-il décider qu'il est clair, mais passons."),
     (9, 2, "Une statue parle : « Le juge qui refuse de juger sous prétexte du silence de la loi commet... »", [('UN DÉNI', 1), ('UNE THÈSE', 0), ('UN IMPAIR', 0)], 'LASS', 2, "Déni de justice. Article 4 du Code civil. Exact."),
     (5, 3, "Une statue parle : « Le Code civil des Français date de... »", [('1789', 0), ('1804', 1), ('1958', 0)], 'SCHOOLBOY', 2, "30 ventôse an XII. Vous pouvez approcher.")]
for y, n, q, rep, cl, k, ok in Q:
    porte = f'statue_texto{n}'
    bon = [ok, ('mets', porte), ('mets', porte + 'b'), ('son', 'SFX_WALL_OPEN'), ('disparait', f'st{n}'), ('disparait', f'st{n}b')]
    mal = ["La statue s'indigne. Un doctorant surgit de derrière les rayons !", ('combat', cl, k, "Bon. Vous connaissez au moins le combat."), "La statue s'écarte de mauvaise grâce."] + bon[1:]
    et = [('menu', q, [(r, bon if v else mal) for r, v in rep])]
    c.pnj(6, y, 'norme', et, 'fixe', f'st{n}', 'BROWN', si=porte); c.pnj(7, y, 'norme', et, 'fixe', f'st{n}b', 'BROWN', si=porte + 'b')
c.pnj(6, 2, 'maitre', [('si', 'badge1', ["Je n'enseigne que le Code. Tout le reste est littérature. | Va voir au-delà de la forêt, si le reste t'intéresse."],
    ["Je suis BUGNET. Je ne connais pas le droit civil. Je n'enseigne que le Code. | Vous venez me parler d'esprit du texte ? Je n'ai rencontré que des lettres. | Article premier : en garde.",
     ('combat', 'FALKNER', 1, "Le texte était clair... et c'est vous qui l'avez lu."),
     ('badge', 'ENGINE_ZEPHYRBADGE', 'RÉGLEMENTAIRE'), ('mets', 'badge1'), ('mets', 'agents_texto'),
     "Avec elle, vous pouvez abroger les ARRÊTÉS qui barrent les routes. | Prenez aussi cette thèse. INFLATION : elle fait pleuvoir les textes et renforce le type TEXTE.", ('donne', 'TM_RAIN_DANCE')])], 'bas', 'bugnet', 'BLUE')
c.pnj(9, 18, 'etudiant', ["Bienvenue à la CHAIRE DES TEXTES ! | BUGNET utilise le type TEXTE. Un RÉALISTE lui fait très mal : pour lui, le sens d'un texte, c'est ce que l'interprète en décide."], 'gauche')

# -------------------------------------------------------- chemin du commentaire
r = Carte('CheminComment', 'CH. COMMENTAIRE', 'pk_dehors', 40, 18, '.', 'ROUTE', 'MUSIC_ROUTE_30', 'TEXTO', 'T', pal='PALETTE_AUTO')
r.cadre('T', 2).r(0, 8, 2, 2, 'c').r(38, 8, 2, 2, 'c')
r.route('c', 2, (0, 8), (12, 8)).route('c', 2, (12, 5), (12, 8)).route('c', 2, (12, 5), (24, 5)).route('c', 2, (24, 5), (24, 11)).route('c', 2, (24, 11), (32, 11)).route('c', 2, (32, 8), (32, 11)).route('c', 2, (32, 8), (38, 8))
r.r(4, 3, 7, 4, '"').r(3, 12, 9, 4, '"').r(15, 8, 7, 5, '"').r(27, 3, 8, 4, '"').r(27, 13, 8, 3, '"')
r.r(14, 14, 10, 2, '~').r(14, 14, 10, 1, '-').r(35, 2, 1, 6, 'f').r(35, 10, 1, 6, 'f'); r.g[8][35] = 'f'
r.semer('T', 14, 3, 3, 30, 12, sur='.').var()
r.relie('west', 'Textopolis', -3).relie('east', 'ForetChene', -4)
r.sauvages(12, [('ALINEA', 6), ('GLOSSOU', 7), ('FAITDIVER', 7), ('ANOMIE', 8), ('SOUPCON', 8), ('JUGEOT', 8), ('CAVALIER', 9)], [('SOUPCON', 7), ('GLOSSOU', 7), ('SOUPCON', 8), ('ANOMIE', 8), ('ANOMIE', 8), ('JUGEOT', 8), ('PALIMPSEST', 11)])
r.norme(35, 9, 1, "« ARRÊTÉ de 1802. Le passage est interdit aux porteurs de perruque non poudrée. »", 'perruque')
r.panneau(5, 7, "CHEMIN DU COMMENTAIRE | Tout promeneur est prié de laisser une note en marge.")
r.panneau(33, 7, "Est : FORÊT DU CHÊNE | Attention, chute de principes généraux.")
r.juriste(9, 10, 'etudiant', 'h', 2, 'SCHOOLBOY', 3, "Commentaire d'arrêt, quatre heures. En garde !", "Hors sujet...", "J'ai fait un plan en trois parties. On m'a retiré trois points.", 'GREEN')
r.juriste(18, 7, 'doctorante', 'h', 2, 'LASS', 3, "Tu me cites ? Non ? Alors je t'attaque.", "Je vais t'ignorer dans ma bibliographie.", "Le PALIMPSEST sort la nuit par ici. On voit encore les lois abrogées au travers.", 'RED')
r.juriste(26, 9, 'huissier', 'g', 2, 'OFFICER', 1, "Signification à personne !", "Je dépose un avis de passage.", "Il faut une compétence réglementaire pour passer l'arrêté, là-bas. BUGNET en délivre.")
r.juriste(33, 13, 'professeur', 'g', 3, 'GENTLEMAN', 1, "De mon temps, une note faisait dix pages.", "C'était mieux annoté avant.", "La DOCTRINE, c'est surtout des gens qui se lisent entre eux. J'en suis très heureux.")
r.objet(20, 3, 'SUPER_POTION').objet(6, 15, 'SPELL_TAG').objet(36, 4, 'GREAT_BALL', 2).cache(21, 12, 'RARE_CANDY')
r.pnj(29, 9, 'vieux', ["Si une norme supérieure te résiste, use d'EFFECTIVITÉ. | Elle constate qu'en fait, la norme est appliquée. Après ça, le FAIT peut l'atteindre. | Attention, ça ne la fonde pas. Ça la conditionne."], 'bas')
