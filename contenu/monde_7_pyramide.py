"""LA PYRAMIDE : la montée, SCHMITT, le SOUVERAIN, la GRUNDNORM."""
from cartes import Carte

def etage(n, titre, art, musique='MUSIC_TIN_TOWER'):
    h = len(art.strip('\n').split('\n')); w = len(art.strip('\n').split('\n')[0])
    c = Carte(n, titre, 'pk_pyramide', w, h, '.', 'DUNGEON', musique, 'DONJON', ' '); return c.art(0, 0, art)

# § = glyphe ; M/G murs ; < monte ; > descend
c = etage('Pyr1', 'PYRAMIDE', """
MMGMMMMMMMMMMMMGMM
M<...M......M....M
M....M......M....M
M....M..II..M....M
MM.MMM......MMM.MM
M..........§.....M
M................M
M..§...II...§....M
M................M
MMMMMM.MM.MMMMMMMM
M................M
M..F..........F..M
M......§..§......M
M................M
MMMMMMMMxxMMMMMMMM
                  """)
c.r(6, 9, 1, 1, '.').warp(8, 14, 'Vienne', 'pyr', 's').warp(9, 14, 'Vienne', 'pyr2').warp(1, 1, 'Pyr2', 'bas', 'haut')
c.lire(2, 0, "Gravé : « Premier degré. Règlements et décisions. J'exécute, donc je suis valide. »")
c.lire(15, 0, "Gravé : « Valide parce que conforme. Conforme parce que valide. » | Quelqu'un a barré la seconde phrase.")
c.juriste(6, 10, 'exception', 'b', 3, 'GRUNTM', 10, "Tu montes ? Par dérogation, c'est non !", "Par dérogation, c'est oui...", "SCHMITT est tout en haut. Il parle à une chaise vide.")
c.juriste(12, 6, 'exception', 'g', 5, 'GRUNTM', 11, "Le règlement, c'est moi !", "Je me rapporte.", "Avant j'étais agent d'accueil. L'exception paie mieux.")
c.juriste(2, 6, 'huissier', 'h', 2, 'OFFICER', 5, "Je garde le premier degré depuis toujours !", "Relevé de mes fonctions.", "Les cagoulés m'ont montré un papier sans signature. J'aurais dû me méfier.")
c.objet(15, 2, 'HYPER_POTION').objet(1, 12, 'TM_HEADBUTT')

c = etage('Pyr2', 'PYRAMIDE', """
MMMMMMMMGMMMMMMMMM
M>...M.......M..<M
M....M..FF...M...M
M....M.......M...M
MM.MMMMM..MMMMM.MM
M................M
M..aaaaaaaaaaa...M
M..a.........a...M
M..a..§...§..a...M
M..a.........a...M
M..aaaa..aaaaa...M
M................M
MMMMMMMMMMMMMMMMMM
                  """)
c.r(7, 10, 2, 1, '.').r(8, 6, 1, 1, '.')
c.warp(1, 1, 'Pyr1', 'haut', 'bas').warp(16, 1, 'Pyr3', 'bas', 'haut')
c.lire(8, 0, "Gravé : « Deuxième degré. Lois. Générales et impersonnelles, sauf amendement. »")
c.juriste(8, 5, 'exception', 'b', 2, 'GRUNTM', 12, "La loi est lente. L'ordonnance est belle !", "Non ratifié.", "On nous avait promis que ce serait bref.")
c.juriste(14, 8, 'exception', 'g', 1, 'GRUNTM', 13, "Je suspends ! Je suspends tout !", "Suspendu moi-même.", "Le chef dit que toute norme suppose une situation normale. Et lui décide si elle est normale.")
c.juriste(14, 3, 'magistrat', 'd', 1, 'COOLTRAINERM', 5, "Je juge selon la loi, faute de mieux !", "Au bénéfice du doute.", "Reposez-vous plus haut. Quelqu'un a laissé une machine à café.")
c.objet(8, 8, 'TM_SUNNY_DAY').objet(7, 1, 'FULL_HEAL')

c = etage('Pyr3', 'PYRAMIDE', """
MMMMMMGMMMMMMM
M<....M.....>M
M.....M......M
M..I..M..I...M
M.....M......M
MMM.MMM......M
M............M
M..§......§..M
M............M
MMMMMMMMMMMMMM""")
c.r(6, 6, 1, 3, '.').warp(12, 1, 'Pyr2', 'haut', 'bas').warp(1, 1, 'Pyr4', 'bas', 'haut')
c.lire(3, 0, "Gravé : « Troisième degré. Traités et constitutions. Ici, l'air se raréfie. »")
c.pnj(9, 7, 'biblio', ["Je suis la conservatrice de l'étage. J'ai du café et de la colle. | Je répare tes CONCEPTS ?", ('soin',), "Voilà. Plus haut, il n'y a plus de rayonnages."], 'bas')
c.pnj(3, 5, 'rival', ["<RIVAL> : te voilà. J'ai soutenu, moi. Mention très honorable. | J'ai voulu voir le sommet le premier. Il n'y a qu'un homme qui crie. | Il m'a proposé un poste. J'ai failli dire oui. | Montre-moi que j'ai eu raison d'hésiter.",
    ('si', 'starter1', [('combat', 'RIVAL1', 7, "D'accord. Je reste du côté des notes de bas de page.")], [('si', 'starter2', [('combat', 'RIVAL1', 8, "D'accord. Je reste du côté des notes de bas de page.")], [('combat', 'RIVAL1', 9, "D'accord. Je reste du côté des notes de bas de page.")])]),
    ('soin',), "<RIVAL> : va. Et si tu trouves la réponse, cite-moi en remerciements.", ('disparait', 'gerber')], 'bas', 'gerber', si='gerber_pyr')
c.objet(5, 2, 'FULL_RESTORE').objet(11, 8, 'CHARCOAL')

c = etage('Pyr4', 'ANTICHAMBRE', """
MMMMMMMMMMMM
MM...  ...MM
MM........MM
M<........>M
M..F....F..M
M..........M
M..§rrrr§..M
M...rrrr...M
MMMMMMMMMMMM
            """, 'MUSIC_ROCKET_HIDEOUT')
c.art(5, 1, '..'); c.tampon('trone', 5, 1); c.tampon('trone', 6, 1) if False else None
c.warp(10, 3, 'Pyr3', 'haut', 'bas').warp(1, 3, 'Sommet', 'bas', 'haut')
c.pnj(2, 3, 'exception', ["On ne passe pas. Il réfléchit. | Il en est à la première phrase. Elle est très réussie, d'ailleurs."], 'droite', 'gardien', si='schmitt_battu')
c.pnj(5, 4, 'maitre', ["SCHMITT : enfin un public. | Ils ont bâti un escalier de normes, chacune pendue à la suivante. Et en haut ? Un crochet dans le vide. | Moi, j'y mets un homme. Celui qui décide quand la règle ne vaut plus. | Vous voulez une norme au sommet. Elle ne vous sauvera pas un soir d'émeute.",
    ('menu', "Que réponds-tu ?", [('QUI L\'HABILITE ?', ["SCHMITT : toujours cette question. Elle est petite, et elle ne s'arrête jamais."]), ('VOUS CONFONDEZ', ["SCHMITT : fait et norme, oui, oui. J'ai lu Vienne. J'ai même aidé à la faire taire."]), ('...', ["SCHMITT : le silence aussi est une décision."])]),
    ('combat', 'EXECUTIVEM', 1, "Une décision contraire. Je n'avais pas prévu qu'on puisse en prendre une."),
    "Vous croyez avoir gagné. Mais mon SOUVERAIN est déjà là-haut, et lui ne discute pas. | On vous dira que je n'étais qu'un théoricien. N'en croyez rien : j'ai servi, et j'ai signé.", ('mets', 'schmitt_battu'), ('disparait', 'gardien'), ('disparait', 'schmitt')], 'bas', 'schmitt', si='schmitt_parti')

c = etage('Sommet', 'LE SOMMET', """
            
   a....a   
  a......a  
 a...§§...a 
 a..§..§..a 
 a..§..§..a 
 a...§§...a 
  a......a  
   a....a   
   >....    
   .....    
            """, 'MUSIC_DARK_CAVE')
c.warp(3, 9, 'Pyr4', 'haut', 'bas')
c.pas([4, 5, 6, 7], [8], [('si', 'souverain_battu', [('fin',)]), ('emote', 'joueur'), ('bouge', 'joueur', 'h'),
    "Une silhouette couronnée occupe la place vide. Sous la couronne, il n'y a pas de visage.",
    "LE CONSTITUANT : je suis ce qui précède. Je fonde et je ne suis pas fondé. | J'étais là avant la première constitution. Personne ne m'a élu, tout le monde m'invoque. | Assieds-toi sous moi, et tes normes auras enfin un auteur.".replace('auras', 'auront'),
    ('combat', 'CHAMPION', 1, "Mais alors... si je t'obéis, à toi... c'est qu'une norme t'habilitait déjà..."),
    "La couronne tombe. Elle était creuse. | À la place du trône, quelque chose qu'on ne voit qu'en y pensant.", ('mets', 'souverain_battu'), ('disparait', 'souverain'), ('apparait', 'grundnorm'), ('emote', 'joueur'), ('fin',)])
c.pnj(5, 5, 'magistrat', ["..."], 'bas', 'souverain', si='souverain_parti')
c.pnj(6, 4, 'sceau', [("si", 'fini', ["Elle n'est plus là. Elle n'y a jamais été. Tout tient."], [
    ('image', 'GRUNDNORM'), "La GRUNDNORM t'observe. Elle ne dit rien. Elle n'a jamais rien dit. | Si tu la codifies, elle ne sera plus fondamentale. Si tu la réfutes, plus rien ne tient. | Il faut pourtant bien la rencontrer une fois.",
    ('sauvage', 'GRUNDNORM', 45),
    "Le silence revient. Tu regardes le sommet. Il n'y a rien. | Il n'y a jamais rien eu : on l'avait supposé, et cela suffisait. | Ce n'était pas une norme posée. C'était une hypothèse, puis une fiction. Mais une fiction nécessaire. | Tu supposes, à ton tour. | Très loin en bas, un guichet rouvre. Un juge cesse d'hésiter. Un panneau ne se contredit plus.",
    ('mets', 'fini'), ('disparait', 'grundnorm'), ('ote', 'constituor_absent'),
    "POKÉLSEN, VERSION PURE | FIN | D'après une discussion du soir et une vieille théorie. | Merci d'avoir joué, <PLAYER>. | On raconte qu'un CONSTITUOR rôde encore dans la FORÊT DU CHÊNE, près de la statue. Et que le CAFÉ de VIENNE organise un COLLOQUE.",
    ('asm', '!special HealParty'), ('warp', 'BourgFait', 5, 8)])], 'fixe', 'grundnorm', si='grundnorm_absente')
f = __import__('cartes').CARTES['ForetChene']
f.pnj(14, 33, 'sceau', ["Une lumière tremble derrière la statue. Le pouvoir originaire n'aime pas être vu.", ('image', 'CONSTITUOR'), ('mets', 'constituor_fait'), ('sauvage', 'CONSTITUOR', 50), "Il est reparti fonder ailleurs.", ('disparait', 'constituor')], 'fixe', 'constituor', si='constituor_absent')
