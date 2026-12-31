"""FORÊT DU CHÊNE et PORT-GROTIUS : le droit naturel."""
from cartes import Carte
from monde import maison, bu, librairie

f = Carte('ForetChene', 'FORÊT DU CHÊNE', 'pk_dehors', 32, 36, '.', 'ROUTE', 'MUSIC_UNION_CAVE', 'FORET', 'T', pal='PALETTE_AUTO')
f.cadre('T', 2).r(0, 16, 2, 2, 'c').r(30, 6, 2, 2, 'c')
# dédale d'arbres
f.r(2, 13, 18, 2, 'T').r(8, 20, 22, 2, 'T').r(12, 6, 2, 8, 'T').r(20, 8, 2, 7, 'T').r(2, 26, 20, 2, 'T').r(26, 24, 2, 8, 'T').r(6, 6, 2, 4, 'T').r(22, 2, 2, 4, 'T')
f.route('c', 2, (0, 16), (22, 16)).route('c', 2, (4, 18), (4, 23)).route('c', 2, (4, 23), (23, 23)).route('c', 2, (23, 23), (23, 30)).route('c', 2, (8, 30), (23, 30))
f.route('c', 2, (22, 10), (22, 17)).route('c', 2, (22, 9), (26, 9)).route('c', 2, (26, 6), (26, 9)).route('c', 2, (26, 6), (30, 6)).route('c', 2, (16, 4), (16, 13)).r(20, 14, 2, 1, 'c')
f.r(9, 16, 2, 2, 'c').r(3, 28, 5, 5, '"').r(10, 28, 12, 2, '"').r(9, 17, 1, 1, 'c').r(23, 12, 6, 7, '"').r(3, 3, 8, 3, '"').r(8, 9, 4, 4, '"').r(14, 3, 2, 8, '"').r(5, 18, 14, 2, '"').r(8, 24, 12, 2, '"').r(18, 2, 4, 5, '"').r(28, 22, 2, 10, '"')
f.r(11, 13, 1, 2, 'c'); f.r(2, 19, 2, 6, '"')
f.r(24, 2, 6, 3, 'T'); f.r(16, 14, 2, 3, 'c'); f.r(12, 11, 2, 1, '.')
f.r(12, 31, 4, 3, 'n').tampon('statue', 13, 31)
f.semer('T', 14, 3, 3, 26, 30, sur='.').var()
f.relie('west', 'CheminComment', 4).relie('east', 'PortGrotius', -3)
f.sauvages(12, [('JUSTIGE', 11), ('OPINIO', 11), ('GLOSSOU', 12), ('ANOMIE', 12), ('JUSTIGE', 13), ('SOUPCON', 13), ('DROIDELOM', 16)], [('SOUPCON', 12), ('GLOSSOU', 12), ('ANOMIE', 13), ('OPINIO', 12), ('SOUPCON', 13), ('LACUNE', 15), ('DROIDELOM', 16)])
f.panneau(3, 15, "FORÊT DU CHÊNE | Un bon roi rendait ici la justice. | Aucun procès-verbal n'a été conservé.")
f.lire(13, 32, "Une balance de pierre envahie par le lierre. | « Lex iniusta non est lex. » | En dessous, au marqueur : « prouve-le ».")
f.pnj(18, 16, 'exception', ["Halte ! Par mesure d'exception, la forêt est fermée. | Pour combien de temps ? Mais... jusqu'à ce qu'elle rouvre !", ('combat', 'GRUNTM', 1, "Le péril était imminent ! Je le jure !"), "Nous reviendrons ! La TEAM EXCEPTION est provisoire depuis toujours !", ('mets', 'agent_foret'), ('disparait', 'agent')], 'gauche', 'agent', si='agent_foret')
f.pnj(18, 17, 'exception', ["Moi ? Je suis son adjoint. | Tu as battu le chef ? Alors je constate la vacance du pouvoir et je m'en vais.", ('si', 'agent_foret', [('disparait', 'agent2')], ["Ah non, le chef est encore là. Donc je tiens la position."])], 'gauche', 'agent2', si='agent_foret2')
f.juriste(5, 22, 'vieux', 'd', 3, 'SAGE', 1, "La loi naturelle est écrite dans les coeurs !", "Alors j'ai mal lu.", "Je l'ai cherchée dans tous les coeurs. L'écriture est difficile.")
f.juriste(14, 24, 'doctorante', 'b', 2, 'LASS', 4, "Je révise sous les arbres. Ça ne marche pas.", "Ça ne marche pas du tout.", "Les JUSNATURALISTES craignent la NORME : la théorie pure les congédie d'une phrase.", 'GREEN')
f.juriste(22, 28, 'etudiant', 'd', 2, 'SCHOOLBOY', 4, "J'ai perdu mon chemin et mon plan !", "Je n'ai retrouvé ni l'un ni l'autre.", "Au nord-est, c'est PORT-GROTIUS.", 'GREEN')
f.juriste(24, 8, 'vieux', 'b', 2, 'SAGE', 2, "Le juste précède la loi !", "Il l'a précédée de peu.", "GROTIUS dit que le droit naturel vaudrait même si Dieu n'existait pas. On s'est beaucoup disputés.")
f.objet(3, 31, 'MIRACLE_SEED').objet(20, 3, 'SUPER_POTION').objet(29, 30, 'TM_GIGA_DRAIN').objet(9, 4, 'GREAT_BALL', 3).cache(17, 32, 'BERRY').cache(5, 4, 'ETHER')

# ----------------------------------------------------------------- port-grotius
p = Carte('PortGrotius', 'PORT-GROTIUS', 'pk_dehors', 32, 26, '.', 'TOWN', 'MUSIC_CHERRYGROVE_CITY', 'GROTIUS', 'T', pal='PALETTE_AUTO')
p.cadre('T', 2).r(0, 12, 2, 2, 'd').r(15, 0, 2, 2, 'c').r(0, 20, 32, 6, '~').r(0, 20, 32, 1, '-')
p.route('d', 2, (0, 12), (28, 12)).route('c', 2, (15, 0), (15, 12)).r(6, 18, 20, 2, 'd').route('d', 2, (15, 12), (15, 18)).r(15, 20, 2, 5, '=').r(8, 20, 2, 4, '=').r(23, 20, 2, 4, '=')
p.tampon('bu', 7, 8).tampon('librairie', 21, 8).tampon('maison', 4, 14).tampon('chaire', 21, 14).tampon('maison', 9, 14)
p.r(3, 3, 10, 4, '*').r(19, 3, 9, 4, '*').art(11, 5, 'T'); p.r(13, 3, 1, 4, 'f').r(18, 3, 1, 4, 'f').r(13, 2, 2, 1, 'f').r(17, 2, 2, 1, 'f').r(14, 3, 1, 1, 'f').r(17, 3, 1, 1, 'f')
p.r(8, 11, 1, 1, 'd').r(22, 11, 1, 1, 'd').r(5, 17, 1, 1, 'd').r(10, 17, 1, 1, 'd').r(23, 18, 1, 1, 'd')
p.g[3][16] = 'f'
p.var()
p.warp(8, 10, 'BuGrotius', 's', 'bu').warp(22, 10, 'LibGrotius', 's', 'lib').warp(23, 17, 'ChaireGrotius', 's', 'chaire').warp(5, 16, 'ArpenteurGrotius', 's', 'arp').warp(10, 16, 'PecheurGrotius', 's', 'pec')
p.norme(15, 3, 2, "« LOI relative à la fermeture des frontières du nord, adoptée un 24 décembre à 23 h 58. »", 'nuit')
p.panneau(3, 11, "PORT-GROTIUS | La mer est libre. Le stationnement ne l'est pas.")
p.panneau(20, 17, "CHAIRE DE LA NATURE | Titulaire : GROTIUS | « Même si Dieu n'existait pas. »")
p.pnj(12, 13, 'marin', ["La mer n'appartient à personne. | Donc le poisson non plus. Donc c'est mon poisson. | Il manque une étape, je sais."], 'erre')
p.pnj(16, 22, 'marin', ["Aucun bateau ne part. L'équipage cherche la norme qui l'habilite à larguer les amarres."], 'haut')
p.pnj(25, 13, 'avocate', ["Au nord, la DIGUE mène à TOLOSA. | Il faut deux compétences pour abroger la loi qui la ferme."], 'gd')
p.pnj(9, 22, 'etudiant', ["J'ai pêché un CAVALIER. Il n'avait aucun lien avec la mer, même indirect. | Prends ça, ça m'encombre.", ('si', 'cadeau_peche', ["Ça ne mord plus."], [('donne', 'MYSTIC_WATER'), ('mets', 'cadeau_peche')])], 'bas')
p.relie('west', 'ForetChene', 3).relie('north', 'DigueService', 3)

bu('BuGrotius', 'PORT-GROTIUS', ('PortGrotius', 'bu'), [(8, 3, 'marin', ["J'attends que la marée descende pour rendre mes livres."]), (8, 5, 'doctorante', ["Le jusnaturalisme n'est pas mort. | Il change de nom tous les vingt ans, c'est tout."])])
librairie('LibGrotius', 'PORT-GROTIUS', ('PortGrotius', 'lib'), 'MART_CHERRYGROVE_DEX', [(8, 4, 'vieux', ["Un DISTINGUO soigne la CONTRADICTION. | Il suffit de dire « oui, mais pas au même sens »."])])
c = maison('ArpenteurGrotius', 'PORT-GROTIUS', 'CHERRYGROVE_CITY', ('PortGrotius', 'arp'))
c.pnj(4, 3, 'professeur', ["J'ai longtemps cherché la nature humaine. | Je l'ai trouvée. Elle ressemblait beaucoup à mes amis.", ('si', 'cadeau_arp', ["Ne le répète pas."], ["Garde ceci pour ta peine.", ('donne', 'TM_PROTECT'), ('mets', 'cadeau_arp')])], 'bas')
c = maison('PecheurGrotius', 'PORT-GROTIUS', 'CHERRYGROVE_CITY', ('PortGrotius', 'pec'))
c.pnj(6, 3, 'marin', [('si', 'a_cavalier', ["Un CAVALIER qui survit devient une LOI-FLEUVE. Tiens bon."], ["J'ai un CAVALIER en trop. Il s'est glissé dans mes filets, sans rapport avec le reste. | Il ne vaut rien. Mais vers le niveau 22, dit-on...", ('oui', "Tu le veux ?", [('donnemon', 'CAVALIER', 12), ('mets', 'a_cavalier'), "Bon débarras !"], ["Je te comprends."])])], 'gauche')

# ------------------------------------------------------------ chaire de la nature
c = Carte('ChaireGrotius', 'CHAIRE NATURE', 'pk_interieur', 16, 20, '.', musique='MUSIC_GYM')
c.r(0, 0, 16, 1, 'M').r(0, 1, 16, 18, ':'); c.g[0][3] = c.g[0][12] = 'F'
# haies en labyrinthe
c.art(0, 3, """
PPPPPPP::PPPPPPP
P::::::::::::::P
P:PPPPPPPPPPPP:P
P:P::::::::::P:P
P:P:PPPPPPPP:P:P
P:P:P::::::P:P:P
P:P:P:PP:PPP:P:P
P:P:P:P::::::P:P
P:P:P:PPPPPPPP:P
P:P:P::::::::::P
P:P:PPPPPPPPPPPP
P:P::::::::::::P
P:PPPPPPPPPPPP:P
P::::::::::::::P
PPPPPPP::PPPPPPP""")
c.r(7, 1, 2, 2, 'r').r(7, 18, 2, 1, 'r'); c.g[1][5] = c.g[1][10] = 'I'
c.r(7, 19, 2, 1, 'x').r(0, 19, 7, 1, 'M').r(9, 19, 7, 1, 'M').warp(7, 19, 'PortGrotius', 'chaire', 's').warp(8, 19, 'PortGrotius', 'chaire')
c.pnj(7, 1, 'maitre', [('si', 'badge2', ["Le droit naturel t'a plu ? Tu verras, on y revient toujours en vieillissant."],
    ["Bienvenue. J'ai planté ces haies selon la raison naturelle, et tout le monde s'y perd. | La droite raison dicte ce qui est juste. Cela vaudrait encore si nous accordions qu'il n'y a pas de Dieu. | Tu souris ? Un disciple de Vienne, sans doute. Voyons si ta pureté tient dans la terre.",
     ('combat', 'WHITNEY', 1, "Étrange. J'avais pourtant raison en soi."), ('badge', 'ENGINE_HIVEBADGE', 'LÉGISLATIVE'), ('mets', 'badge2'),
     "Tu peux désormais abroger les LOIS. Celle du nord, par exemple, est franchement injuste. | Prends aussi cette thèse : DOUBLE DEGRÉ. On a toujours droit à un second regard.", ('donne', 'TM_DOUBLE_TEAM')])], 'bas', 'grotius', 'GREEN')
c.g[9][13] = c.g[10][2] = c.g[13][9] = ':'
c.objet(9, 8, 'SUPER_POTION')
c.juriste(13, 9, 'vieux', 'd', 1, 'SAGE', 3, "Tu tournes en rond ? C'est la condition humaine.", "Et tu en sors...", "GROTIUS a un CHENELOUIS. Un DÉCRETIN n'y peut rien, mais une NORME, si.".replace('DÉCRETIN', 'DECRETIN'))
c.juriste(2, 10, 'vieux', 'g', 1, 'SAGE', 4, "Le contrat social, l'as-tu signé ?", "Moi non plus, au fond.", "L'état de nature, j'y suis allé. Il n'y avait personne.")
c.juriste(9, 13, 'avocate', 'b', 1, 'BEAUTY', 1, "Au nom de l'humanité entière, objection !", "L'humanité se désiste.", "Les droits de l'homme sont universels. Les délais d'appel, non.")
c.pnj(10, 18, 'etudiant', ["CHAIRE DE LA NATURE ! GROTIUS utilise le type JUSNATURALISTE. | NORME, RÉALISTE et CRITIQUE sont efficaces. Le TEXTE et la DÉCISION souffrent."], 'gauche')

# --------------------------------------------------------- digue du service public
d = Carte('DigueService', 'DIGUE SERV. PUB.', 'pk_dehors', 20, 38, '.', 'ROUTE', 'MUSIC_ROUTE_36', 'GROTIUS', '~', pal='PALETTE_AUTO')
d.r(0, 0, 20, 38, '~').r(4, 0, 12, 7, '.').r(4, 31, 12, 7, '.').r(4, 0, 2, 7, 'T').r(14, 0, 2, 7, 'T').r(4, 31, 2, 7, 'T').r(14, 31, 2, 7, 'T').r(4, 7, 12, 1, '-').r(0, 0, 4, 1, '~')
d.r(9, 0, 2, 38, '=').r(9, 0, 2, 6, 'c').r(9, 32, 2, 6, 'c')
d.r(3, 14, 14, 9, '.').r(3, 23, 14, 1, '-').route('c', 2, (9, 13), (9, 23)).r(3, 14, 5, 4, '"').r(12, 18, 5, 5, '"').r(3, 20, 4, 3, 'T').r(14, 14, 3, 2, 'T')
d.r(6, 32, 3, 4, '"').r(11, 2, 3, 4, '"').r(11, 27, 5, 2, '=').r(4, 10, 5, 2, '=')
d.r(4, 0, 5, 1, 'T').r(11, 0, 5, 1, 'T').r(4, 37, 5, 1, 'T').r(11, 37, 5, 1, 'T')
d.var()
d.relie('north', 'Tolosa', -4).relie('south', 'PortGrotius', -3)
d.sauvages(12, [('SERVIPUBLI', 18), ('GUICHETON', 17), ('ANOMIE', 17), ('SCEAULIDE', 18), ('GUICHETON', 18), ('FACTUM', 19), ('URGENTIN', 20)], [('ANOMIE', 18), ('GUICHETON', 17), ('SOUPCON', 18), ('SCEAULIDE', 18), ('LACUNE', 19), ('FACTUM', 19), ('CAVALIER', 20)])
d.panneau(12, 33, "DIGUE DU SERVICE PUBLIC | Continuité, égalité, mutabilité. | Fermée les jours de grand vent.")
d.pnj(9, 26, 'exception', ["Contrôle d'exception ! Montre ton attestation de déplacement dérogatoire. | Tu n'en as pas ? Moi non plus. Combat !", ('combat', 'GRUNTM', 2, "J'avais pourtant coché la case !"), "Le chef est à TOLOSA. Il a pris la PRÉFECTURE. Oups, c'était secret.", ('disparait', 'ag1')], 'bas', 'ag1', si='agent_digue1')
d.pnj(10, 26, 'exception', ["Je double mon collègue, par sécurité juridique.", ('combat', 'GRUNTM', 3, "La sécurité n'est plus ce qu'elle était."), "L'urgence m'appelle ailleurs.", ('disparait', 'ag2')], 'bas', 'ag2', si='agent_digue2')
d.juriste(13, 28, 'marin', 'g', 3, 'SAILOR', 1, "Le service continue, même sous l'eau !", "Service interrompu.", "Le SERVIPUBLI est un peu lent, mais il passe partout.")
d.juriste(5, 10, 'marin', 'd', 4, 'SAILOR', 2, "Usager ou client ? Réponds !", "Usager. Bonne réponse.", "Le jour où on m'appelle « client », je démissionne.")
d.juriste(12, 17, 'doctorante', 'g', 3, 'SCIENTIST', 1, "Le service public est un fait social !", "Mes données ne suivent pas.", "DUGUIT habite TOLOSA... enfin, il y est de passage. Il fuit HAURIOU depuis cent ans.", 'BLUE')
d.juriste(8, 5, 'huissier', 'd', 2, 'OFFICER', 2, "Péage ! Ah non, c'est public. Combat, alors.", "Gratuit aussi.", "TOLOSA est droit devant. Ville rose, briques, longues digressions.")
d.objet(15, 27, 'SUPER_POTION', 2).objet(4, 11, 'TWISTEDSPOON').objet(15, 22, 'TM_SWIFT').cache(6, 18, 'REVIVE')
