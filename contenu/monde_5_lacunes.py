"""COL DU DOUTE, CAVERNE DES LACUNES et UPSAL, patrie du réalisme."""
from cartes import Carte
from monde import maison, bu, librairie
from monde_4_institution import tram

c = Carte('ColDoute', 'COL DU DOUTE', 'pk_dehors', 40, 20, '.', 'ROUTE', 'MUSIC_ROUTE_36', 'NORD', '#', pal='PALETTE_AUTO')
c.cadre('#', 2).r(38, 8, 2, 2, 'c')
c.r(0, 0, 40, 4, '#').r(20, 12, 20, 8, '#').r(2, 14, 18, 6, 'n').r(2, 4, 12, 16, 'n').r(0, 18, 40, 2, '#').r(0, 0, 2, 20, '#')
c.route('c', 2, (30, 8), (38, 8)).route('c', 2, (22, 6), (22, 10)).route('c', 2, (22, 8), (30, 8)).r(12, 9, 10, 2, 'c').route('c', 2, (5, 6), (12, 6)).route('c', 2, (12, 6), (12, 9))
c.r(31, 4, 7, 4, '"').r(24, 10, 8, 2, '"').r(14, 4, 7, 4, '"').r(6, 12, 8, 5, '"').r(14, 12, 5, 5, '"')
c.r(18, 4, 1, 5, '#').r(18, 11, 1, 5, '#').tampon('grotte', 4, 4).tampon('grotte', 6, 4)
c.g[5][6] = '#'; c.g[4][6] = '#'; c.g[4][7] = '#'; c.g[5][7] = '#'; c.g[6][4] = 'c'; c.g[9][33] = '#'
c.semer('S', 14, 3, 7, 14, 10, sur='n').var()
c.warp(4, 5, 'Caverne', 'est', 'grotte')
c.relie('east', 'Tolosa', -3)
c.sauvages(12, [('OPINIO', 23), ('SCEAULIDE', 23), ('FACTUM', 24), ('COUTUMULUS', 25), ('DECRETIN', 24), ('PALIMPSEST', 25), ('SYLLOGIS', 27)], [('OPINIO', 23), ('LACUNE', 24), ('FACTUM', 24), ('COUTUMULUS', 25), ('LACUNE', 25), ('URGENTIN', 25), ('SYLLOGIS', 27)])
c.panneau(35, 10, "COL DU DOUTE | Au-delà, le climat devient empirique.")
c.panneau(7, 7, "CAVERNE DES LACUNES | Selon les experts, cette caverne n'existe pas. | Merci de ne pas tomber dedans.")
c.juriste(27, 10, 'professeur', 'h', 2, 'GENTLEMAN', 3, "Je doute, donc je dispute !", "Je doute d'avoir gagné.", "J'ai soutenu une thèse et son contraire. Félicitations du jury, deux fois.")
c.juriste(17, 11, 'huissier', 'h', 2, 'OFFICER', 4, "Constat ! Il neige.", "Constat : vous êtes fort.", "La COUTUME, c'est lent, mais quand ça tombe, ça tombe.")
c.juriste(9, 9, 'etudiant', 'd', 3, 'SCHOOLBOY', 5, "Je fuis Upsal ! Ils m'ont dit que ma thèse était un mot vide !", "Même mon combat est vide.", "ROSS te dira que « propriété » ne désigne rien. J'en ai perdu mon parapluie.", 'GREEN')
c.pnj(33, 8, 'rival', ["<RIVAL> : <PLAYER> ! Tu as mis le temps. | J'ai trois compétences et une promesse de poste. Enfin, une promesse de promesse. | La TEAM EXCEPTION recrute, tu savais ? Bien payé. Je réfléchis. En attendant...",
    ('si', 'starter1', [('combat', 'RIVAL1', 4, "Tu as progressé. C'est agaçant.")], [('si', 'starter2', [('combat', 'RIVAL1', 5, "Tu as progressé. C'est agaçant.")], [('combat', 'RIVAL1', 6, "Tu as progressé. C'est agaçant.")])]),
    "<RIVAL> : je prends par la CAVERNE. S'il y a une lacune, je la comblerai avec un article.", ('disparait', 'gerber')], 'droite', 'gerber', si='gerber_col')
c.r(33, 2, 1, 6, '#').r(33, 10, 1, 3, '#')
c.objet(18, 16, 'HARD_STONE').objet(3, 16, 'FULL_HEAL').objet(35, 5, 'HYPER_POTION').cache(11, 15, 'NUGGET')

# -------------------------------------------------------------------- caverne
k = Carte('Caverne', 'CAVE DES LACUNES', 'pk_pyramide', 28, 28, 'g', 'CAVE', 'MUSIC_DARK_CAVE', 'DONJON', '#')
k.cadre('#', 1)
k.art(0, 0, """
############################
#ggggggg####gggggggggg#####
#gggggggg##gggaaaggggggg####
#ggRggggg##ggaaaaagggggggg##
#gggggggggggggaaaggggg##ggg#
#gggg####gggggggggggg###ggg#
####g#####ggggggggg#####ggg#
####g######ggg##########ggg#
#gggggg####ggg####ggggggggg#
#gggggggg##ggg###gggggggggg#
#gaaaagggggggg###ggg####ggg#
#gaaaagggggggg###gg#####ggg#
#gaaaaggg##ggg###gg##ggggg##
#gggggggg##ggg###ggggggggg##
####gg#####ggg####gggg#####.
####gg####ggggg####gg######
#ggggg###ggggggg###gg#######
#gggggg##ggaaaggg##gggggg###
#ggggggggggaaagggggggggggg##
#gggg##ggggaaaggggg###gggg##
###g####gggggggg#######gggg#
###g#####gggggg########gggg#
#ggggg#####gg######ggggggggg
#gggggg####gg#####ggggaagggg
#ggggggggggggggggggggaaaaggg
#ggggg#####gg#####ggggaagggg
#ggggg####################g#
############################""".replace('.', '#'))
for y in range(28): k.g[y][27] = '#'; k.g[y][0] = '#'
k.r(0, 27, 28, 1, '#'); k.r(25, 26, 2, 1, '#')
k.g[24][26] = '<'; k.g[1][2] = '<'
k.semer('k', 60, 1, 1, 26, 26, sur='g')
k.warp(26, 24, 'ColDoute', 'grotte', 'est').warp(2, 1, 'Upsal', 'grotte', 'ouest')
k.sauvages(5, [('LACUNE', 24), ('OPINIO', 24), ('ANOMIE', 24), ('LACUNE', 26), ('COUTUMULUS', 26), ('TUTU', 26), ('SYLLOGIS', 28)])
k.pnj(12, 11, 'exception', ["Le SOUVERAIN a horreur du vide. Alors il le remplit. | Une lacune ? Je décide ! Et hop !", ('combat', 'GRUNTM', 8, "Le vide m'a eu..."), "La PYRAMIDE sera à nous. Ce qui en reste.", ('disparait', 'agc')], 'bas', 'agc', si='agent_cave')
k.pnj(11, 11, 'exception', ["Moi je bouche les trous. Au sens propre.", ('combat', 'GRUNTM', 9, "Je m'effondre avec méthode."), ('disparait', 'agc2')], 'bas', 'agc2', si='agent_cave2')
k.r(11, 11, 1, 1, 'g')
k.pnj(13, 11, 'norme', ["Un écriteau : « Lacune en cours de comblement. Passer à côté. » | Il n'y a pas d'à côté."], 'fixe')
k.pnj(5, 24, 'vieux', ["Chut. Je cherche une lacune authentique. | On m'a dit : tout ce qui n'est pas défendu est permis, donc le droit est complet. | Pourtant je suis assis au bord. Tiens, j'ai ramassé ça au fond.", ('si', 'cadeau_lacune', ["C'est profond, hein ?"], [('donne', 'TM_SHADOW_BALL'), ('mets', 'cadeau_lacune')])], 'droite')
k.juriste(21, 9, 'doctorante', 'd', 4, 'SCIENTIST', 4, "Je cartographie les trous !", "Il y en a un dans ma méthode.", "Quand un juge comble une lacune, il crée une norme. Il préfère dire qu'il l'a trouvée.", 'BLUE')
k.juriste(3, 9, 'vieux', 'd', 4, 'SAGE', 5, "Le vide regarde aussi en toi !", "Il a baissé les yeux.", "Le TUTU traîne par ici. Tout le monde en parle, personne ne peut le montrer.")
k.objet(24, 18, 'REVIVE').objet(2, 17, 'BLACKGLASSES').objet(19, 3, 'RARE_CANDY').objet(25, 6, 'TM_THIEF').objet(4, 26, 'ULTRA_BALL', 2).cache(12, 22, 'MAX_REVIVE')

# ---------------------------------------------------------------------- upsal
u = Carte('Upsal', 'UPSAL', 'pk_dehors', 30, 26, 'n', 'TOWN', 'MUSIC_AZALEA_TOWN', 'UPSAL', 'S', pal='PALETTE_AUTO')
u.cadre('S', 2).r(13, 0, 2, 2, 'd').r(26, 18, 4, 6, '#').tampon('grotte', 25, 16)
u.route('d', 2, (13, 0), (13, 13)).route('d', 2, (5, 13), (23, 13)).route('d', 2, (13, 13), (13, 20)).route('d', 1, (13, 19), (25, 19)).r(25, 18, 1, 2, 'd').r(25, 16, 5, 2, '#').tampon('grotte', 25, 16)
u.tampon('chaire', 4, 8).tampon('bu', 20, 8).tampon('librairie', 17, 14).tampon('maison', 6, 16).r(6, 12, 1, 2, 'd').r(21, 11, 1, 2, 'd').r(18, 17, 1, 2, 'd').r(7, 19, 7, 1, 'd')
u.r(3, 21, 8, 3, '~').r(3, 21, 8, 1, '-').r(18, 3, 8, 3, 'n')
u.r(12, 2, 1, 4, 'f').r(15, 2, 1, 4, 'f').g[3][14] = 'f'
u.semer('S', 12, 16, 2, 11, 5, sur='n').semer('S', 6, 3, 3, 8, 4, 2, sur='n').var()
u.warp(25, 17, 'Caverne', 'ouest', 'grotte').warp(6, 11, 'ChaireUpsal', 's', 'chaire').warp(21, 10, 'BuUpsal', 's', 'bu').warp(18, 16, 'LibUpsal', 's', 'lib').warp(7, 18, 'TutuUpsal', 's', 'tutu')
u.norme(13, 3, 4, "« CONSTITUTION d'un micro-État disparu. Article unique : on ne passe pas. »", 'micro')
u.panneau(12, 14, "UPSAL | « Le droit ? Un fait. Psychologique, parfois. »")
u.panneau(10, 12, "CHAIRE DES FAITS DU DROIT | Titulaire : ROSS | Sonnez. Le mot « entrez » ne veut rien dire.")
u.pnj(16, 13, 'huissier', tram('UPSAL'), 'bas', pal='GREEN')
u.pnj(11, 16, 'doctorante', ["On croit que les réalistes combattent les positivistes. Quelle idée ! | ROSS est positiviste. HOLMES mis à part, ils le sont presque tous, ici. | La vraie dispute, avec Vienne, c'est de savoir ce que veut dire « valide ». C'est une querelle de famille."], 'erre')
u.pnj(22, 13, 'professeur', ["J'ai voulu acheter une maison. Le notaire m'a demandé ce que j'entendais par « acheter ». | Je loue."], 'gd')
u.pnj(9, 20, 'vieux', ["Le lac est gelé, mais seulement quand le juge le constate."], 'tourne')
u.pnj(23, 4, 'etudiant', ["Il paraît que derrière la constitution, au nord, commence la ROUTE PURE. | On n'y trouve ni morale, ni sociologie, ni toilettes."], 'gauche')
u.relie('north', 'RoutePure', 2)

bu('BuUpsal', 'UPSAL', ('Upsal', 'bu'), [(8, 3, 'doctorante', ["Les livres sont classés par effet sur le lecteur. | Le rayon « sommeil » est au complet."]), (9, 5, 'marin', ["J'ai froid. C'est un énoncé vérifiable."])])
librairie('LibUpsal', 'UPSAL', ('Upsal', 'lib'), 'MART_AZALEA', [(8, 4, 'etudiant', ["J'ai demandé un livre sur les droits subjectifs. On m'a orienté vers le rayon fantastique."])])
c = maison('TutuUpsal', 'UPSAL', 'AZALEA_TOWN', ('Upsal', 'tutu'))
c.pnj(5, 3, 'vieux', ["Dans l'île de Noît-cif, qui mange la nourriture du chef devient TÛ-TÛ. | Et qui est TÛ-TÛ doit se purifier. | Ôte le mot TÛ-TÛ : qui mange la nourriture du chef doit se purifier. Tout tient encore !",
    ('si', 'cadeau_tutu', ["Remplace TÛ-TÛ par « propriété », tu verras, ça fait un drôle d'effet."], ["Ça mérite bien une HERMINE.", ('donne', 'MAGNET'), ('mets', 'cadeau_tutu')])], 'bas')

# ------------------------------------------------------------- chaire d'upsal
h = Carte('ChaireUpsal', 'CHAIRE DES FAITS', 'pk_interieur', 16, 20, '.', musique='MUSIC_GYM')
h.r(0, 0, 16, 1, 'M').r(7, 1, 2, 3, 'r').r(0, 4, 16, 1, 'M').r(0, 9, 16, 1, 'M').r(0, 14, 16, 1, 'M')
h.r(5, 9, 1, 5, 'M').r(10, 9, 1, 5, 'M').r(5, 4, 1, 5, 'M').r(10, 4, 1, 5, 'M')
h.r(7, 19, 2, 1, 'x').r(0, 19, 7, 1, 'M').r(9, 19, 7, 1, 'M').warp(7, 19, 'Upsal', 'chaire', 's').warp(8, 19, 'Upsal', 'chaire')
# téléporteurs : escaliers qui mentent
def esc(x, y, s, vers, id): h.g[y][x] = s; h.warp(x, y, 'ChaireUpsal', vers, id)
esc(2, 15, '<', 'b1', 'a1'); esc(7, 15, '<', 'b2', 'a2'); esc(13, 15, '<', 'b3', 'a3')
esc(2, 10, '>', 'a1', 'b1'); esc(7, 10, '>', 'a2', 'b2'); esc(13, 10, '>', 'a3', 'b3')
esc(4, 12, '<', 'c2', 'd1'); esc(9, 12, '<', 'c3', 'd2'); esc(14, 12, '<', 'c1', 'd3')
esc(1, 7, '>', 'd3', 'c1'); esc(6, 7, '>', 'd1', 'c2'); esc(12, 7, '>', 'd2', 'c3')
esc(3, 5, '<', 'z', 'e1'); esc(14, 5, '>', 'a2', 'e3'); esc(9, 5, '>', 'a1', 'e2'); esc(2, 2, '>', 'e1', 'z')
for x, y, t in ((4, 15, "« Cet escalier mène au bureau du titulaire. »"), (9, 15, "« Cet escalier mène aussi au bureau du titulaire. »"), (11, 15, "« L'un des deux autres panneaux ment. Ou tous. Ou moi. »")): h.g[y][x] = 'C'; h.lire(x, y, t)
h.lire(4, 15, "« Cet escalier mène au bureau. »") if False else None
h.juriste(3, 12, 'magistrat', 'h', 1, 'COOLTRAINERM', 1, "Le droit, c'est ce que je vais dire dans une minute !", "Je révise ma prédiction.", "L'homme de mauvaise foi se moque des axiomes. Il veut savoir ce que feront les tribunaux.")
h.juriste(8, 8, 'avocate', 'b', 1, 'BEAUTY', 2, "Mon client avait un droit. Enfin, un mot.", "Le mot n'a pas suffi.", "Un droit subjectif, c'est commode pour relier des faits à des sanctions. Rien d'autre.")
h.juriste(14, 8, 'magistrat', 'h', 1, 'COOLTRAINERM', 2, "Interpréter, c'est décider !", "Alors décidez.", "Le texte n'a pas de sens avant que je parle. Après non plus, disent les étudiants.")
h.pnj(7, 1, 'professeur', [('si', 'badge4', ["Salue Vienne de ma part. Dis-leur que « valide » me fait toujours sourire."],
    ["Je suis ROSS. Avant de commencer : tu dis que tu « dois » me combattre ? | Observons plutôt. Tu es entré, tu t'es perdu, tu te tiens devant moi. Voilà des faits. | Prédisons la suite.",
     ('combat', 'MORTY', 1, "Prédiction infirmée. C'est tout l'intérêt."), ('badge', 'ENGINE_FOGBADGE', 'JURIDICTIONNELLE'), ('mets', 'badge4'),
     "Les organes compétents se comportent désormais comme si tu pouvais écarter une CONSTITUTION. | Prends cette thèse : MAILLET. C'est ainsi qu'on fait taire une salle.", ('donne', 'TM_THUNDERPUNCH')])], 'bas', 'ross', 'BLUE')
h.pnj(10, 18, 'etudiant', ["Ici les escaliers changent d'avis. | ROSS utilise le type RÉALISTE. NORME fait très mal à RÉALISTE, et réciproquement. Les familles, tu sais ce que c'est. | INSTITUTION lui résiste bien."], 'gauche')
