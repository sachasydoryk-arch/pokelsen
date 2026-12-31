"""BOURG-FAIT et le SENTIER DES FAITS : le monde du Sein."""
from cartes import Carte
from monde import maison

# ---------------------------------------------------------------- chez le héros
c = Carte('ChezToiHaut', 'BOURG-FAIT', 'pk_interieur', 8, 8, '.', musique='MUSIC_NEW_BARK_TOWN')
c.art(0, 0, 'BBMFMMMM\n??????O?')
c.tampon('lit', 0, 4); c.g[1][7] = '>'; c.g[7][7] = 'P'; c.g[4][4] = 'o'; c.g[5][4] = 'h'
c.warp(7, 1, 'ChezToi', 'haut', 'bas')
c.entree('checkevent EVENT_INITIALIZED_EVENTS\niftrue .Deja\njumpstd InitializeEventsScript\n.Deja:')
c.lire(0, 4, "Ton lit. Tu y as rédigé l'essentiel de ta thèse, soit le titre.")
c.lire(4, 4, "Ton plan de thèse. Deux parties, deux sous-parties. | Il est magnifique. Il est vide.")

c = maison('ChezToi', 'BOURG-FAIT', 'NEW_BARK_TOWN', ('BourgFait', 'toi'), 'BMFMMMFMM<\nb????????')
c.warp(9, 0, 'ChezToiHaut', 'bas', 'haut')
c.g[3][3] = c.g[3][4] = 'o'; c.g[4][3] = c.g[4][4] = 'h'
c.warps[-1] = (9, 1, 'ChezToiHaut', 'bas'); c.g[1][9] = '<'; c.g[0][9] = 'M'
c.pnj(6, 3, 'avocate', [('si', 'a_starter', [("oui", "Tu as mauvaise mine. Tu veux te reposer un peu ?", [('soin',), "Voilà. Et n'oublie pas de citer tes sources !"], ["Comme tu voudras. À ton âge, je plaidais."])],
                        ["Déjà debout ? | La professeure THÉMIS a appelé trois fois. Elle dit que le sommet de la PYRAMIDE a disparu. | De mon temps, les sommets restaient en place. | Va la voir à la FACULTÉ, au sud du bourg."])], 'gauche')

c = maison('ChezGerber', 'BOURG-FAIT', 'NEW_BARK_TOWN', ('BourgFait', 'gerber'))
c.g[4][4] = c.g[4][5] = 'o'
c.pnj(3, 4, 'vieux', ["Mon petit-fils <RIVAL> prépare le même concours que toi. | Il a déjà un site internet à son nom. C'est ça, la science, aujourd'hui."], 'droite')
c.pnj(7, 3, 'doctorante', ["Mon frère dit qu'une norme est valide quand on l'applique. | Je lui réponds qu'un feu rouge brûlé reste un feu rouge."], 'erre')

# --------------------------------------------------------------------- bourg
b = Carte('BourgFait', 'BOURG-FAIT', 'pk_dehors', 24, 20, '.', 'TOWN', 'MUSIC_NEW_BARK_TOWN', 'BOURG', 'T', pal='PALETTE_AUTO')
b.cadre('T', 2).route('c', 2, (11, 0), (11, 9)).route('c', 1, (5, 8), (19, 8)).route('c', 1, (10, 9), (10, 15))
b.tampon('maison', 4, 4).tampon('maison', 15, 4).tampon('fac', 8, 11)
b.r(16, 12, 5, 5, '~').r(16, 12, 5, 1, '-').r(3, 12, 3, 4, '*').art(3, 11, 'fff')
b.r(5, 7, 1, 2, 'c').r(16, 7, 1, 2, 'c').r(10, 15, 1, 2, 'c')
b.var()
b.warp(5, 6, 'ChezToi', 's', 'toi').warp(16, 6, 'ChezGerber', 's', 'gerber').warp(10, 14, 'Labo', 's', 'labo')
b.panneau(13, 8, "BOURG-FAIT | « Ce qui est, est. »")
b.panneau(12, 15, "FACULTÉ DE DROIT | Laboratoire de théorie du droit, Prof. THÉMIS")
b.pnj(7, 9, 'etudiant', ["Ici, on ne connaît que des faits. Il pleut, il ne pleut pas. | Si quelqu'un te dit « donc il faut », change de trottoir."], 'erre')
b.pnj(18, 9, 'vieux', ["La PYRAMIDE a perdu sa pointe et depuis, mon chien refuse d'obéir. | Je ne dis pas que c'est lié. Je constate."], 'tourne')
b.pas([11, 12], [2], [('si', 'a_starter', [('fin',)]), ('tourne', 'joueur', 'b'), "THÉMIS : attends ! | Les CONCEPTS sauvages sont lâchés dans les herbes. | Sans CONCEPT à toi, tu serais réfuté en dix secondes. | Passe d'abord à la FACULTÉ.", ('bouge', 'joueur', 'b'), ('fin',)])
b.relie('north', 'SentierFaits', 1)

# --------------------------------------------------------------------- labo
STARTERS = [('PYRAMIOU', 'NORME', 1, 'DECRETIN', "PYRAMIOU, type NORME. | Il ne regarde ni les faits ni la morale, seulement ce qui habilite. Solide et un peu raide."),
            ('JUSTIGE', 'JUSNATURALISTE', 2, 'PYRAMIOU', "JUSTIGE, type JUSNATURALISTE. | Il croit au juste en soi. On ne le changera pas, et il se soigne tout seul."),
            ('DECRETIN', 'DÉCISIONNISTE', 3, 'JUSTIGE', "DECRETIN, type DÉCISIONNISTE. | Il décide. Rapide, puissant, fragile. Ne le laisse pas seul avec une crise.")]
c = Carte('Labo', 'FACULTÉ', 'pk_interieur', 12, 12, ':', musique='MUSIC_PROF_ELM')
c.art(0, 0, 'BBBMMMMMMBBB'); c.tampon('tableau', 4, 0)
c.art(0, 6, 'BBBB????BBBB\n????????????\nbbbb????bbbb'); c.art(7, 3, 'ooo'); c.g[1][0] = 'O'; c.g[11][0] = c.g[11][11] = 'P'; c.g[1][11] = 'S'
c.r(5, 11, 2, 1, 'x').warp(5, 11, 'BourgFait', 'labo', 's').warp(6, 11, 'BourgFait', 'labo')
c.pnj(5, 2, 'themis', [
    ('si', 'fini', ["Ainsi tu l'as vue. Et tu as compris qu'on ne peut que la supposer. | Écris-le. Vite, avant que quelqu'un d'autre ne le soutienne.", ('asm', 'special ProfOaksPCBoot')],
     [('si', 'a_repertoire', ["Cinq chaires, cinq compétences. | Avec elles, tu pourras abroger les actes qui barrent les routes et entrer dans la PYRAMIDE. | La première est à TEXTOPOLIS, au nord."],
       [('si', 'a_starter', ["Fais donc un peu connaissance avec ton CONCEPT."],
         ["Ah, <PLAYER> ! Le sommet de la PYRAMIDE a disparu cette nuit. | Sans lui, chaque norme demande : « et moi, qui m'a habilitée ? » | Les panneaux se contredisent, les guichets ferment, les juges doutent. | J'ai trois CONCEPTS sur la table, à droite. Choisis-en un. | Ce n'est pas une adhésion, c'est une hypothèse de travail."])])])], 'bas', 'themis')
c.pnj(3, 3, 'rival', [('si', 'a_starter', ["<RIVAL> : pas mal. Mais j'ai déjà une communication à Bordeaux jeudi."], ["<RIVAL> : vas-y, choisis. Je prendrai celui qui te contredit."])], 'droite', 'gerber', si='gerber_labo_parti')
for i, (m, ty, n, riv, d) in enumerate(STARTERS):
    autre = {'PYRAMIOU': 1, 'JUSTIGE': 2, 'DECRETIN': 3}[riv]
    c.pnj(7 + i, 3, 'sceau', [('si', 'a_starter', ["C'est le CONCEPT de réserve de THÉMIS."], [
        ('image', m), d, ('oui', f"Prendre {m} ?", [
            ('mets', 'a_starter'), ('mets', f'starter{n}'), ('disparait', f'sceau{n}'), ('donnemon', m, 5, 'BERRY'),
            "<RIVAL> : alors je prends son contradicteur.", ('disparait', f'sceau{autre}'), ('son', 'SFX_CAUGHT_MON'),
            f"<RIVAL> prend {riv}. | <RIVAL> : on vérifie tout de suite qui a raison ?",
            ('emote', 'gerber'), ('combat', 'RIVAL1', n, "Hmm. Un premier état de la question, rien de plus.", "La discussion est close. Je publie."),
            ('asm', '!special HealParty'), "<RIVAL> : je pars devant. On se retrouve en note de bas de page.",
            ('disparait', 'gerber'), ('mets', 'gerber_labo_parti'),
            "THÉMIS : il ira loin. C'est ce qui m'inquiète. | Prends ceci : le RÉPERTOIRE. Il décrit chaque CONCEPT que tu rencontres.", ('asm', 'playsound SFX_ITEM\nwaitsfx\nsetflag ENGINE_POKEDEX'),
            "Et voici des CODES. Affaiblis un CONCEPT sauvage, puis codifie-le.", ('donne', 'POKE_BALL', 8),
            "Retiens surtout trois choses. | Un, un FAIT ne touche pas une NORME, ni l'inverse. L'être et le devoir-être ne se rencontrent pas. | Deux, une norme de rang supérieur frappe plus fort une norme inférieure. | Trois, la norme postérieure déroge : un CONCEPT qui vient d'entrer frappe plus fort à son premier tour. | Dans les OPTIONS, tu peux aussi choisir ta méthode d'interprétation. | Va à TEXTOPOLIS. Et méfie-toi de ceux qui aiment trop l'urgence.",
            ('mets', 'a_repertoire'), ('fin',)], [])])], 'fixe', f'sceau{n}', si=f'sceau_pris{n}')
c.pnj(9, 9, 'doctorante', ["Je suis en sixième année. | Ma thèse porte sur la notion de délai raisonnable."], 'gauche')
c.pnj(2, 10, 'etudiant', ["La hiérarchie des normes, ce n'est pas un rang d'honneur. | C'est juste : qui habilite qui. Le rang s'affiche au RÉPERTOIRE."], 'droite')
c.lire(4, 1, "Au tableau : « SEIN ≠ SOLLEN ». Souligné trois fois. La craie s'est cassée.".replace('≠', 'n\'est pas'))
c.lire(5, 1, "Au tableau : « Le Sein n'est pas le Sollen ». Souligné trois fois. La craie s'est cassée.")

# ------------------------------------------------------------------- sentier
s = Carte('SentierFaits', 'SENTIER FAITS', 'pk_dehors', 20, 36, '.', 'ROUTE', 'MUSIC_ROUTE_29', 'BOURG', 'T', pal='PALETTE_AUTO')
s.cadre('T', 2).r(9, 0, 2, 2, '.').r(9, 34, 2, 2, '.')
s.r(2, 26, 6, 5, '"').r(12, 22, 6, 5, '"').r(2, 14, 7, 5, '"').r(11, 5, 7, 5, '"')
s.r(2, 20, 7, 1, 'v').r(11, 20, 7, 1, 'T').r(9, 12, 9, 1, 'v').r(2, 11, 5, 1, 'T').r(4, 32, 4, 1, 'T').r(12, 30, 5, 2, 'T')
s.route('c', 2, (9, 34), (9, 21)).r(9, 20, 2, 1, 'c').route('c', 2, (9, 19), (9, 13)).r(7, 11, 2, 2, 'c').route('c', 2, (7, 13), (9, 13)).route('c', 2, (7, 4), (7, 11)).route('c', 2, (7, 3), (9, 3)).r(9, 0, 2, 4, 'c')
s.semer('T', 7, 3, 3, 14, 30).var()
s.relie('north', 'Textopolis', -3).relie('south', 'BourgFait', -1)
s.sauvages(12, [('FAITDIVER', 3), ('ALINEA', 3), ('FAITDIVER', 4), ('GLOSSOU', 4), ('ALINEA', 5), ('OPINIO', 4), ('CAVALIER', 5)], [('FAITDIVER', 3), ('GLOSSOU', 3), ('GLOSSOU', 4), ('ALINEA', 4), ('ANOMIE', 5), ('OPINIO', 4), ('CAVALIER', 5)])
s.panneau(12, 33, "SENTIER DES FAITS | Nord : TEXTOPOLIS. Sud : BOURG-FAIT. | Ceci est un constat, pas un conseil.")
s.panneau(12, 3, "Il est interdit d'interdire de marcher sur l'herbe. | (Le panneau semble hésiter.)")
s.juriste(12, 28, 'etudiant', 'g', 3, 'YOUNGSTER', 1, "Tu as lu l'énoncé en entier, toi ?", "J'aurais dû.", "Le CAVALIER est nul au début. Mais je sens qu'il cache quelque chose, vers le niveau 22.", 'GREEN')
s.juriste(6, 17, 'doctorante', 'd', 3, 'LASS', 1, "Je collecte des faits. Tu en es un !", "Je te verse au dossier.", "Un fait, ça ne prouve rien tout seul. Il faut une prémisse normative.", 'RED')
s.juriste(12, 11, 'etudiant', 'b', 2, 'YOUNGSTER', 2, "Mon FAITDIVER est têtu !", "Il a changé d'avis.", "Un FAIT n'a aucun effet sur une NORME. J'ai mis un semestre à comprendre.", 'GREEN')
s.pnj(5, 24, 'vieux', ["Toute ma vie j'ai marché ici. Tout le monde y marche. | À force, est-ce que c'est obligatoire ? | Tiens, prends ça.", ('si', 'cadeau_vieux', ["Je n'en ai plus."], [('donne', 'POTION', 2), ('mets', 'cadeau_vieux')])], 'bas')
s.objet(16, 15, 'POTION').objet(3, 9, 'POKE_BALL', 3).cache(15, 28, 'ANTIDOTE')
