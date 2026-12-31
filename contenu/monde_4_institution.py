"""TOLOSA : l'institution, le service public, et la préfecture occupée."""
from cartes import Carte
from monde import maison, bu, librairie

LIGNES = [('BOURG-FAIT', 'BourgFait', 13, 10), ('PORT-GROTIUS', 'PortGrotius', 16, 14), ('TOLOSA', 'Tolosa', 20, 16), ('UPSAL', 'Upsal', 16, 14), ('VIENNE', 'Vienne', 22, 24)]
def tram(ici):
    ch = [(n, [('warp', c, x, y)]) for n, c, x, y in LIGNES if n != ici and not (n == 'VIENNE') and not (n == 'UPSAL' and ici != 'VIENNE')]
    base = [('menu', "Quelle station ?", ch + [('RESTER', ["Le service attend."])])]
    plus = [('menu', "Quelle station ?", [(n, [('warp', c, x, y)]) for n, c, x, y in LIGNES if n != ici][:4] + [('RESTER', ["Le service attend."])])]
    return [('si', 'prefecture_libre', [('si', 'vienne_atteinte', plus, base)], ["TRAM DU SERVICE PUBLIC | Le trafic est interrompu sur l'ensemble du réseau. | Motif : absence de motif."])]

t = Carte('Tolosa', 'TOLOSA', 'pk_dehors', 36, 30, '.', 'TOWN', 'MUSIC_GOLDENROD_CITY', 'TOLOSA', 'T', pal='PALETTE_AUTO')
t.cadre('T', 2).r(17, 28, 2, 2, 'd').r(0, 14, 2, 2, 'd')
t.route('d', 2, (0, 14), (33, 14)).route('d', 2, (17, 8), (17, 28)).r(12, 9, 14, 11, 'd').route('d', 1, (6, 21), (30, 21)).r(28, 12, 3, 4, 'd').r(6, 11, 2, 5, 'd')
t.tampon('fac', 15, 4).tampon('chaire', 26, 8).tampon('bu', 6, 18).tampon('librairie', 25, 18).tampon('maison', 5, 8).tampon('maison', 6, 23).tampon('fontaine', 14, 11).tampon('statue', 22, 11)
t.r(23, 23, 9, 4, '~').r(23, 23, 9, 1, '-').r(3, 3, 9, 3, '*').r(23, 3, 9, 3, '*').r(4, 6, 1, 1, 'T')
t.r(3, 12, 1, 2, 'f').r(3, 16, 1, 2, 'f').r(2, 12, 1, 1, 'f').r(2, 17, 1, 1, 'f'); t.g[15][3] = 'f'
t.r(7, 26, 1, 1, 'd').route('d', 1, (7, 26), (17, 26))
t.var()
t.warp(17, 7, 'Prefecture', 's', 'pref').warp(28, 11, 'ChaireTolosa', 's', 'chaire').warp(7, 20, 'BuTolosa', 's', 'bu').warp(26, 20, 'LibTolosa', 's', 'lib').warp(6, 10, 'DuguitTolosa', 's', 'dug').warp(7, 25, 'BriqueTolosa', 's', 'bri')
t.panneau(20, 26, "TOLOSA | « Les gouvernements passent, l'administration reste. »")
t.panneau(20, 8, "PRÉFECTURE | Ouvert de 9 h 00 à 9 h 20.")
t.panneau(31, 12, "CHAIRE DE L'INSTITUTION | Titulaire : HAURIOU | « L'idée d'oeuvre. »")
t.lire(22, 12, "La Justice. Un pigeon s'est posé sur chaque plateau. Équilibre parfait.")
t.pnj(20, 15, 'huissier', tram('TOLOSA'), 'droite', pal='GREEN')
t.pnj(28, 12, 'huissier', [('si', 'prefecture_libre', ["Le maître est rentré. La CHAIRE est ouverte."], ["La CHAIRE est fermée. HAURIOU est retenu à la PRÉFECTURE par des gens en capuche. | Ils veulent lui faire signer un arrêté sans visa. Sans visa !"])], 'bas', 'garde', si='garde_tolosa')
t.pnj(12, 17, 'etudiant', ["TOLOSA, ses briques, son DOYEN. | Ici, tout est institution. Même la boulangerie a une idée d'oeuvre."], 'erre')
t.pnj(24, 16, 'doctorante', ["La TEAM EXCEPTION tient la PRÉFECTURE. | Leur chef dit que celui qui décide de l'exception est souverain. Du coup il décide de tout, tout le temps. C'est épuisant."], 'tourne')
t.pnj(30, 22, 'vieux', ["À l'ouest, il y a un traité en travers de la route. | Un traité, ça ne s'abroge pas comme une loi. Il faut une troisième compétence."], 'gd')
t.norme(3, 14, 3, "« TRAITÉ de non-circulation réciproque. Les hautes parties contractantes ne se souviennent plus pourquoi. »", 'col')
t.relie('south', 'DigueService', 4).relie('west', 'ColDoute', 3)

bu('BuTolosa', 'TOLOSA', ('Tolosa', 'bu'), [(7, 3, 'professeur', ["La BU a brûlé trois fois. Le règlement intérieur a survécu trois fois."]), (9, 5, 'etudiant', ["Le TRAM du service public permet de retourner en arrière. Quand il roule."])])
librairie('LibTolosa', 'TOLOSA', ('Tolosa', 'lib'), 'MART_VIOLET', [(8, 4, 'huissier', ["Une QPC soigne toutes les altérations. | Il faut juste que la question soit sérieuse et nouvelle. Enfin, à peu près."])])

c = maison('DuguitTolosa', 'TOLOSA', 'GOLDENROD_CITY', ('Tolosa', 'dug'))
c.pnj(4, 3, 'maitre', ["DUGUIT, de Bordeaux. Je suis ici incognito. | HAURIOU voit des institutions partout. Moi, je n'ai jamais rencontré que des individus et des services.", ('si', 'duguit_battu', ["La solidarité sociale, mon jeune ami. Le reste est métaphysique."],
    [('oui', "Une petite dispute amicale ?", [('combat', 'SCIENTIST', 3, "Voilà qui est solidaire !"), ('mets', 'duguit_battu'), "Prenez cette thèse. FAIT SOCIAL. Elle porte loin.", ('donne', 'TM_PSYCHIC_M')], ["Je comprends. J'ai déjeuné trop lourd, moi aussi."])])], 'bas', pal='BLUE')
c = maison('BriqueTolosa', 'TOLOSA', 'GOLDENROD_CITY', ('Tolosa', 'bri'))
c.pnj(6, 3, 'biblio', ["Mon mari a créé une association, puis une fédération, puis un comité de suivi. | Ils ne sont que deux.", ('si', 'cadeau_orga', ["L'organigramme est très beau."], ["Voici leur organigramme.", ('donne', 'METAL_COAT'), ('mets', 'cadeau_orga')])], 'gauche')

# ------------------------------------------------------------------ préfecture
q = Carte('Prefecture', 'PRÉFECTURE', 'pk_interieur', 16, 18, ':', musique='MUSIC_ROCKET_HIDEOUT')
q.r(0, 0, 16, 1, 'M').r(0, 6, 16, 1, 'M').r(0, 12, 16, 1, 'M').art(0, 1, 'bbb??????????bbb').art(1, 9, 'GGG?GGG??GGG?GGG'[:15])
q.r(13, 12, 1, 1, ':').r(2, 6, 1, 1, ':').art(3, 3, 'CC????????CC').r(0, 17, 1, 1, 'P').r(15, 17, 1, 1, 'P').art(1, 14, 'gggg??????gggg')
q.r(7, 17, 2, 1, 'x').warp(7, 17, 'Tolosa', 'pref', 's').warp(8, 17, 'Tolosa', 'pref')
q.juriste(12, 11, 'exception', 'd', 1, 'GRUNTM', 4, "Guichet fermé ! État d'urgence administrative !", "Rouvert...", "On devait partir en mars. Puis en juin. Puis on a pris un bail.", si='prefecture_libre')
q.juriste(4, 8, 'exception', 'd', 4, 'GRUNTM', 5, "Votre dossier est incomplet. Le mien aussi !", "Classé sans suite.", "Sans PYRAMIDE, plus besoin de base légale. C'est ce que dit le chef.", si='prefecture_libre')
q.juriste(3, 5, 'exception', 'h', 1, 'GRUNTM', 6, "Personne ne dérange le Commandeur !", "Dérangez-le.", "Il est derrière. Il réunit tous les pouvoirs. Ça prend de la place.", si='prefecture_libre')
q.pnj(8, 2, 'exception', ["Je suis le COMMANDEUR de la TEAM EXCEPTION, délégué du SOUVERAIN. | La norme fondamentale a disparu ? Quelle aubaine ! Plus de validité, plus de contrôle. Seule reste la décision. | HAURIOU signera notre plein pouvoir. Et toi, tu seras notre premier cas limite.",
    ('combat', 'GRUNTM', 7, "La situation... n'est plus exceptionnelle..."),
    "Le SOUVERAIN t'attend au sommet, là où il n'y a plus rien au-dessus de lui. | Repli ! Repli ordonné ! Par ordonnance !", ('mets', 'prefecture_libre'), ('mets', 'garde_tolosa'), ('ote', 'chaire_tolosa_ouverte'),
    ('asm', '!special FadeOutToBlack\nspecial ReloadSpritesNoPalettes'), ('disparait', 'cdr'), ('asm', 'special FadeInFromBlack'),
    ('emote', 'hauriou'), "HAURIOU : merci. Ils voulaient un acte sans visas, sans motifs et sans date. | Même une institution naissante mérite mieux. | Je rentre à ma CHAIRE. Venez m'y voir, avec le formulaire. | Quel formulaire ? Vous verrez bien.", ('disparait', 'hauriou')], 'bas', 'cdr', si='cdr_parti')
q.pnj(10, 2, 'professeur', ["HAURIOU : pas de visa, pas de signature !"], 'gauche', 'hauriou', si='hauriou_sorti')

# ------------------------------------------------------ chaire de l'institution
c = Carte('ChaireTolosa', 'CHAIRE INSTIT.', 'pk_interieur', 16, 20, ':', musique='MUSIC_GYM')
c.r(0, 0, 16, 1, 'M').r(7, 1, 2, 18, 'r').r(0, 5, 16, 1, 'M').r(7, 5, 2, 1, 'r'); c.g[2][5] = c.g[2][10] = 'I'
c.art(0, 8, 'GGGGG??????GGGGG'); c.art(0, 13, 'GGGGG??????GGGGG'); c.g[8][5] = c.g[8][10] = c.g[13][5] = c.g[13][10] = 'P'
c.r(7, 19, 2, 1, 'x').r(0, 19, 7, 1, 'M').r(9, 19, 7, 1, 'M').warp(7, 19, 'Tolosa', 'chaire', 's').warp(8, 19, 'Tolosa', 'chaire')
gu = lambda n, t, suite: ["GUICHET " + n + ". | " + t] + suite
c.pnj(2, 12, 'biblio', gu('A', "Vous voulez voir le DOYEN ? Il faut le FORMULAIRE. Il se retire au guichet B, en face.", [('si', 'form3', ["Ah, vous l'avez. Alors pourquoi venir me voir ?"], [('mets', 'form1')])]), 'bas')
c.pnj(13, 12, 'biblio', gu('B', "Le FORMULAIRE ? Il faut d'abord l'attestation du guichet C, au fond à gauche.", [('si', 'form2', [('si', 'form3', ["Suivant !"], ["Ah, vous avez l'attestation ! Voici le FORMULAIRE, en trois exemplaires.", ('donne', 'PASS'), ('mets', 'form3')])], [('si', 'form1', ["Dites bien que vous venez de ma part. Ça ne servira à rien."], ["Vous êtes passé au guichet A ? Il faut commencer par A."])])]), 'bas')
c.pnj(2, 7, 'biblio', gu('C', "L'attestation ? Pour quoi faire ?", [('si', 'form1', [('si', 'form2', ["Vous l'avez déjà. Retour au B."], ["Pour le guichet B ? Fallait le dire. Tenez. | (Tu reçois une attestation. Elle atteste qu'elle existe.)", ('mets', 'form2')])], ["Revenez quand vous saurez."])]), 'bas')
c.pnj(13, 7, 'biblio', gu('D', "Ici on ne fait rien. Mais on le fait bien.", []), 'bas')
c.pnj(7, 4, 'huissier', [('siobjet', 'PASS', ["Formulaire en règle. Trois exemplaires. Un pour vous, un pour nous, un pour personne.", ('reprends', 'PASS'), ('mets', 'huissier_passe2'), ('disparait', 'hu2'), ('disparait', 'hu1')], ["On ne passe pas sans FORMULAIRE. | Guichet A pour commencer."])], 'bas', 'hu1', si='huissier_passe')
c.pnj(8, 4, 'huissier', ["Voyez avec mon collègue. Moi je suis la symétrie."], 'bas', 'hu2', si='huissier_passe2')
c.juriste(5, 10, 'huissier', 'd', 3, 'OFFICER', 3, "Prenez un ticket !", "Vous étiez le numéro suivant.", "Une institution, c'est une idée d'oeuvre, un pouvoir organisé et une machine à café.")
c.juriste(10, 15, 'professeur', 'g', 3, 'GENTLEMAN', 2, "L'Institut a voté : vous combattez.", "Procès-verbal adopté.", "HAURIOU a un ADMINOTAUR. La SOCIOLOGIE et la CRITIQUE lui font mal. La DÉCISION aussi, je l'avoue.")
c.pnj(7, 2, 'professeur', [('si', 'badge3', ["Vous voilà habilité. L'institution vous survivra, ne le prenez pas mal."],
    ["Ah, vous avez le formulaire. Remarquable. Peu y parviennent. | Une institution est une idée d'oeuvre qui se réalise et dure dans un milieu social. | Vous, qui ne jurez que par la validité, voyez comme cela dure !",
     ('combat', 'BUGSY', 1, "L'idée demeure. Le combat, lui, est clos."), ('badge', 'ENGINE_PLAINBADGE', 'CONVENTIONNELLE'), ('mets', 'badge3'),
     "Vous pouvez à présent dénoncer les TRAITÉS, dans les formes. | Et cette thèse, CIRCULAIRE. Elle n'a aucune force obligatoire, c'est pourquoi tout le monde lui obéit.", ('donne', 'TM_STEEL_WING')])], 'bas', 'hauriou')
