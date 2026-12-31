"""Le monde de l'ORDRE : cartes, personnages, dialogues.

Dans les textes, « | » change de paragraphe ; le découpage en lignes est automatique.
Voir outils/cartes.py pour la liste des commandes.
"""
from cartes import Carte, CARTES

NORD = ['Tolosa', 'ColDoute', 'Upsal', 'RoutePure', 'Vienne']      # cartes du second jeu de blocs
CACHES_AU_DEPART = ['constituor_absent', 'grundnorm_absente']

# =============================================================== intérieurs communs
def maison(nom, titre, ville, retour, meubles=''):
    c = Carte(nom, titre, 'pk_interieur', 10, 8, '.', musique='MUSIC_' + ville)
    c.r(0, 0, 10, 1, 'M').r(0, 1, 10, 1, '.')
    c.art(0, 0, meubles or 'BBMFMMFMbb\nP????????P')
    c.r(4, 7, 2, 1, 'x').warp(4, 7, *retour, id='s').warp(5, 7, *retour)
    return c


def bu(nom, titre, retour, bavards):
    c = Carte(nom, titre, 'pk_interieur', 12, 8, ':', musique='MUSIC_POKEMON_CENTER', tileset='PK_BU')
    c.art(0, 0, 'BBBMMMMFMBBB\n??????C??????'[:12] + '\n??????C????O\nCCCCCCC?????')
    c.tampon('machine', 0, 1)
    c.art(8, 4, 'obob'); c.art(8, 6, 'obob'); c.g[7][0] = 'P'; c.g[7][11] = 'P'
    c.r(4, 7, 2, 1, 'x').warp(4, 7, *retour, id='s').warp(5, 7, *retour)
    c.pnj(3, 1, 'biblio', [('asm', 'jumpstd PokecenterNurseScript'), ('fin',)])
    for i, (x, y, sp, t) in enumerate(bavards): c.pnj(x, y, sp, t, 'tourne' if i else 'erre')
    return c


def librairie(nom, titre, retour, mart, bavards):
    c = Carte(nom, titre, 'pk_interieur', 12, 8, '.', musique='MUSIC_POKEMON_CENTER')
    c.art(0, 0, 'MMMMbbbbbbbb\n??C?????????\nCCC?????????'); c.art(5, 3, 'bbb??bb'[:7]); c.art(5, 5, 'bbb??bb'[:7])
    c.r(4, 7, 2, 1, 'x').warp(4, 7, *retour, id='s').warp(5, 7, *retour)
    c.pnj(1, 1, 'libraire', [('asm', f'opentext\npokemart MARTTYPE_STANDARD, {mart}\nclosetext'), ('fin',)])
    for x, y, sp, t in bavards: c.pnj(x, y, sp, t, 'tourne')
    return c


LIBRAIRIES = [
    ['POKE_BALL', 'POTION', 'ANTIDOTE', 'PARLYZ_HEAL', 'AWAKENING', 'BERRY'],
    ['POKE_BALL', 'GREAT_BALL', 'POTION', 'SUPER_POTION', 'ANTIDOTE', 'PARLYZ_HEAL', 'AWAKENING', 'BURN_HEAL', 'REPEL', 'ESCAPE_ROPE'],
    ['GREAT_BALL', 'SUPER_POTION', 'FULL_HEAL', 'REVIVE', 'REPEL', 'ESCAPE_ROPE', 'X_ATTACK', 'X_DEFEND', 'GOLD_BERRY'],
    ['GREAT_BALL', 'ULTRA_BALL', 'SUPER_POTION', 'HYPER_POTION', 'FULL_HEAL', 'REVIVE', 'ICE_HEAL', 'SUPER_REPEL', 'ESCAPE_ROPE'],
    ['ULTRA_BALL', 'HYPER_POTION', 'FULL_RESTORE', 'FULL_HEAL', 'REVIVE', 'SUPER_REPEL', 'ESCAPE_ROPE', 'X_SPECIAL', 'X_SPEED', 'ETHER'],
]
REAPPARITIONS = [('ChezToiHaut', 3, 4), ('ChezToiHaut', 3, 4), ('BourgFait', 5, 8), ('Textopolis', 6, 20), ('PortGrotius', 8, 12), ('Tolosa', 7, 22), ('Upsal', 21, 12), ('Vienne', 29, 18)]

import monde_1_faits, monde_2_textes, monde_3_nature, monde_4_institution, monde_5_lacunes, monde_6_vienne, monde_7_pyramide   # noqa
