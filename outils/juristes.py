"""Portraits de juristes (56x56), même moteur de dessin que les créatures."""
import numpy as np
from creatures import D, N
from PIL import Image

J = {}
def jur(nom, clair, sombre):
    def deco(f): J[nom] = (f, clair, sombre); return f
    return deco


def corps(d, robe=2, rabat=True, large=0):
    d.forme(d.pol((19, 27), (37, 27), (45 + large, 34), (49 + large, 55), (7 - large, 55), (11 - large, 34)), robe, 2, 5)
    if robe == 2: d.tr(3, 17, 40, 14, 55); d.tr(3, 39, 40, 42, 55)
    if rabat: d.forme(d.pol((24, 27), (32, 27), (34, 40), (28, 38), (22, 40)), 0, 1, 2, False)


def costume(d, c=2, cravate=True):
    d.forme(d.pol((19, 28), (37, 28), (46, 33), (48, 55), (8, 55), (10, 33)), c, 2, 5)
    d.forme(d.pol((23, 27), (33, 27), (28, 44)), 0, 1, 1, False)
    if cravate: d.plat(d.pol((26, 30), (30, 30), (31, 40), (28, 43), (25, 40)), 2 if c == 1 else 1, 3)
    d.tr(3, 28, 44, 28, 55); d.px(3, (31, 47), (31, 51)); d.tr(3, 15, 40, 14, 55); d.tr(3, 41, 40, 42, 55)


def tete(d, peau=0, y=0, w=9, h=22):
    d.forme(d.rec(25, 22 + y, 31, 29 + y), peau, 1, 2, False)
    d.forme(d.ell(28 - w - 2, 13 + y, 28 - w + 3, 19 + y), peau, 1, 1, False); d.forme(d.ell(28 + w - 3, 13 + y, 28 + w + 2, 19 + y), peau, 1, 1, False)
    d.forme(d.rond(28 - w, 4 + y, 28 + w, 4 + h + y, 8), peau, 1, 3, False)


def visage(d, y=0, sourcil=0, lun=False, bouche='triste', w=3):
    if lun: d.lunettes(28, 15 + y, 5, 4)
    else:
        for k in (-1, 1): d.plat(d.rec(28 + k * 4 - 1, 14 + y, 28 + k * 4, 16 + y), 3)
    for k in (-1, 1):
        d.tr(3, 28 + k * 2, 11 + y + (sourcil > 0) - (1 if lun else 0), 28 + k * 7, 11 + y - (sourcil > 0) - (1 if lun else 0))
    d.tr(3, 28, 16 + y, 27, 19 + y, 29, 19 + y) if not lun else d.tr(3, 27, 20 + y, 29, 20 + y)
    d.bouche(28, 22 + y, w, bouche)


def bras(d, cote, *p, robe=2, e=7):
    d.forme(d.tra(*p, e=e), robe, 2, 3); x, y = p[-1]
    d.forme(d.ell(x - 3, y - 3, x + 3, y + 3), 0, 1, 2, False)


def livre(d, x, y, w=12, h=15, c=1):
    d.forme(d.rec(x, y, x + w, y + h), c, 2, 3); d.tr(3, x + 3, y, x + 3, y + h); d.tr(3, x + 6, y + 4, x + w - 3, y + 4)


@jur('themis', (30, 21, 15), (19, 6, 8))
def _(d):
    corps(d); d.forme(d.ell(20, 0, 36, 9), 2, 2, 3); tete(d)
    d.forme(d.pol((18, 16), (17, 8), (23, 3), (33, 3), (39, 8), (38, 16), (35, 9), (24, 10)), 2, 2, 3)
    visage(d, lun=True, bouche='sourire'); bras(d, 1, (42, 38), (46, 47), (36, 46)); livre(d, 24, 40)

@jur('heros', (31, 20, 14), (24, 6, 6))
def _(d):
    corps(d); tete(d)
    d.forme(d.pol((17, 15), (15, 6), (22, 1), (34, 0), (41, 6), (39, 15), (36, 9), (30, 10), (26, 7), (22, 11)), 2, 2, 3)
    visage(d, bouche='sourire'); bras(d, 1, (12, 38), (8, 48), (20, 47)); livre(d, 14, 40, 13, 13)

@jur('rival', (29, 21, 17), (6, 10, 24))
def _(d):
    d.forme(d.pol((16, 6), (40, 6), (43, 34), (13, 34)), 2, 2, 4); costume(d); tete(d)
    d.forme(d.pol((17, 18), (16, 6), (25, 1), (38, 3), (40, 18), (35, 9), (26, 8)), 2, 2, 3)
    visage(d, sourcil=1); bras(d, 1, (13, 38), (22, 46), (36, 42)); bras(d, -1, (43, 38), (34, 47), (20, 43))

@jur('bugnet', (29, 21, 15), (9, 12, 24))
def _(d):
    costume(d); tete(d)
    for k in (-1, 1): d.forme(d.pol((28 + k * 9, 7), (28 + k * 14, 10), (28 + k * 13, 25), (28 + k * 8, 24)), 0, 1, 2)
    d.forme(d.ell(20, 1, 36, 8), 0, 1, 2); visage(d, sourcil=1); d.forme(d.rec(22, 27, 34, 33), 0, 1, 2, False)
    bras(d, 1, (12, 40), (16, 49), (24, 48)); bras(d, -1, (44, 40), (40, 49), (32, 48)); livre(d, 18, 36, 20, 16, 1)

@jur('grotius', (30, 20, 12), (13, 7, 5))
def _(d):
    corps(d, rabat=False); d.forme(d.ell(12, 23, 44, 35), 0, 1, 3)
    for x in range(15, 43, 4): d.tr(1, x, 26, x + (28 - x) // 5, 33)
    tete(d); d.forme(d.pol((18, 14), (17, 6), (24, 2), (33, 2), (39, 6), (38, 14), (34, 8), (22, 8)), 2, 2, 3)
    visage(d); d.tr(2, 23, 21, 33, 21, e=2); d.forme(d.pol((25, 24), (31, 24), (28, 32)), 2, 2, 2)
    bras(d, -1, (44, 40), (47, 50), (38, 48)); d.forme(d.rond(20, 42, 42, 48, 2), 0, 1, 2); d.texte(23, 45, 39, 46)

@jur('hauriou', (29, 21, 15), (16, 12, 12))
def _(d):
    costume(d); tete(d); d.forme(d.pol((18, 13), (18, 5), (25, 2), (33, 2), (38, 5), (38, 13), (35, 8), (22, 8)), 2, 2, 3)
    visage(d); d.forme(d.pol((18, 17), (22, 19), (34, 19), (38, 17), (38, 27), (32, 34), (24, 34), (18, 27)), 0, 1, 4); d.tr(3, 25, 24, 31, 24)
    bras(d, 1, (12, 40), (14, 50), (26, 49)); d.forme(d.ell(26, 40, 40, 54), 1, 2, 3); d.para(31, 42)

@jur('ross', (30, 23, 17), (7, 14, 20))
def _(d):
    costume(d, 1); tete(d); d.forme(d.pol((18, 12), (19, 4), (28, 1), (39, 5), (38, 14), (35, 7), (24, 8)), 0, 1, 2)
    visage(d, lun=True, bouche='sourire'); bras(d, -1, (44, 40), (51, 32), (49, 22), robe=1)
    d.forme(d.rond(41, 6, 55, 19, 2), 0, 1, 1, False); d.tr(3, 44, 10, 48, 10); d.tr(3, 46, 10, 46, 14); d.tr(3, 50, 10, 53, 10); d.tr(3, 51, 10, 51, 14)
    d.tr(3, 45, 8, 46, 7); d.tr(3, 50, 8, 51, 7)

@jur('kelsen', (30, 21, 14), (13, 11, 17))
def _(d):
    costume(d); tete(d)
    for k in (-1, 1): d.forme(d.pol((28 + k * 8, 9), (28 + k * 12, 12), (28 + k * 11, 19), (28 + k * 8, 18)), 0, 1, 1)
    d.tr(1, 22, 6, 34, 6); visage(d, lun=True); d.tr(2, 25, 20, 31, 20, e=2)
    bras(d, 1, (12, 40), (12, 50), (22, 48)); bras(d, -1, (44, 40), (44, 50), (34, 48))
    d.forme(d.pol((28, 33), (41, 54), (15, 54)), 0, 1, 4); d.tr(3, 24, 40, 32, 40); d.tr(3, 20, 47, 36, 47)

@jur('schmitt', (29, 21, 17), (12, 4, 7))
def _(d):
    d.forme(d.pol((4, 55), (8, 28), (20, 22), (36, 22), (48, 28), (52, 55)), 2, 2, 5); costume(d); tete(d)
    d.forme(d.pol((18, 13), (18, 5), (24, 2), (34, 2), (38, 5), (38, 13), (36, 6), (24, 7), (21, 10)), 2, 2, 3)
    visage(d, sourcil=1); bras(d, -1, (44, 38), (50, 30), (50, 16)); d.forme(d.tra((50, 14), (50, 2), e=2), 1, 2, 1, False)
    bras(d, 1, (12, 40), (10, 50), (20, 50))

@jur('exception', (28, 9, 9), (9, 6, 14))
def _(d):
    corps(d, rabat=False); d.forme(d.pol((14, 28), (13, 10), (28, 0), (43, 10), (42, 28), (28, 34)), 2, 2, 4)
    d.plat(d.ell(18, 8, 38, 28), 3)
    d.plat(d.pol((20, 15), (26, 18), (21, 19)), 1); d.plat(d.pol((36, 15), (30, 18), (35, 19)), 1)
    d.forme(d.pol((28, 34), (38, 50), (18, 50)), 1, 2, 2, False); d.plat(d.rec(27, 39, 29, 44), 3); d.plat(d.rec(27, 46, 29, 48), 3)
    bras(d, 1, (11, 38), (4, 46), (12, 52)); bras(d, -1, (45, 38), (52, 46), (44, 52))

@jur('etudiant', (30, 22, 14), (6, 16, 10))
def _(d):
    costume(d, 1, False); tete(d); d.forme(d.pol((17, 14), (16, 5), (23, 0), (29, 3), (36, 0), (40, 6), (39, 14), (34, 8), (28, 10), (22, 8)), 2, 2, 3)
    visage(d, bouche='sourire'); d.tr(3, 20, 29, 14, 55, e=2); d.tr(3, 36, 29, 42, 55, e=2); bras(d, -1, (44, 40), (48, 50), (38, 48), robe=1); livre(d, 26, 41, 12, 13, 2)

@jur('doctorante', (30, 21, 15), (22, 7, 9))
def _(d):
    d.forme(d.pol((15, 8), (41, 8), (45, 38), (11, 38)), 2, 2, 5); costume(d, 1, False); tete(d)
    d.forme(d.pol((17, 18), (16, 6), (24, 1), (34, 1), (40, 6), (39, 18), (37, 9), (22, 7)), 2, 2, 3); visage(d, lun=True, bouche='triste')
    for i in range(4): d.forme(d.rec(14 + i % 2 * 2, 49 - i * 4, 40 + i % 2 * 2, 53 - i * 4), [0, 1, 0, 2][i], 2, 1, False)

@jur('professeur', (29, 21, 14), (13, 9, 7))
def _(d):
    costume(d, 1); tete(d); d.forme(d.pol((18, 16), (16, 9), (20, 7), (21, 14)), 0, 1, 1); d.forme(d.pol((38, 16), (40, 9), (36, 7), (35, 14)), 0, 1, 1)
    visage(d, lun=True); d.forme(d.pol((21, 20), (35, 20), (33, 29), (28, 32), (23, 29)), 0, 1, 3); d.tr(3, 26, 23, 30, 23)
    bras(d, -1, (44, 40), (50, 32), (47, 24), robe=1); d.tr(3, 47, 20, 47, 14, e=2)

@jur('avocate', (30, 21, 15), (8, 8, 16))
def _(d):
    d.forme(d.ell(21, -3, 35, 8), 2, 2, 3); corps(d); tete(d); d.forme(d.pol((18, 14), (17, 7), (24, 2), (33, 2), (39, 7), (38, 14), (28, 7)), 2, 2, 3)
    visage(d, sourcil=1, bouche='gueule', w=3); bras(d, -1, (44, 38), (51, 32), (52, 20)); bras(d, 1, (12, 38), (7, 47), (16, 50))

@jur('magistrat', (30, 20, 14), (24, 5, 6))
def _(d):
    corps(d, large=3); d.forme(d.pol((14, 28), (42, 28), (46, 36), (28, 42), (10, 36)), 0, 1, 2)
    for x, y in ((18, 32), (24, 35), (32, 35), (38, 32)): d.plat(d.rec(x, y, x + 1, y + 2), 3)
    tete(d); d.forme(d.pol((15, 8), (41, 8), (39, 1), (17, 1)), 2, 2, 3); d.forme(d.rec(15, 6, 41, 9), 1, 1, 1, False); visage(d, sourcil=1)

@jur('huissier', (29, 20, 14), (9, 11, 18))
def _(d):
    costume(d); d.tr(1, 14, 32, 40, 54, e=2); tete(d); d.forme(d.rec(19, 0, 37, 7), 2, 2, 3); d.forme(d.rec(14, 7, 42, 10), 2, 2, 1)
    visage(d); d.tr(3, 23, 21, 33, 21, e=2); bras(d, -1, (44, 40), (50, 46), (42, 46)); d.forme(d.rec(32, 34, 46, 52), 0, 1, 2, False); d.texte(35, 38, 45, 49)

@jur('canoniste', (29, 20, 14), (17, 9, 20))
def _(d):
    corps(d, rabat=False, large=2); d.forme(d.pol((13, 28), (43, 28), (28, 43)), 2, 2, 3); tete(d)
    d.forme(d.pol((17, 9), (28, 1), (39, 9)), 2, 2, 2); visage(d); d.forme(d.pol((20, 19), (36, 19), (32, 36), (28, 40), (24, 36)), 0, 1, 3); d.tr(3, 26, 23, 30, 23)
    bras(d, -1, (44, 40), (40, 50), (30, 49)); livre(d, 20, 42, 16, 12)

@jur('sociologue', (30, 22, 15), (15, 8, 20))
def _(d):
    costume(d, 2, False); d.forme(d.rond(18, 25, 38, 33, 4), 1, 2, 2); tete(d); d.forme(d.pol((15, 15), (14, 6), (21, 0), (35, 0), (42, 7), (41, 16), (36, 8), (22, 8)), 2, 2, 3)
    visage(d, lun=True, bouche='sourire'); d.forme(d.rec(28, 38, 46, 54), 0, 1, 2, False); d.tr(3, 31, 51, 35, 46, 38, 48, 43, 41); bras(d, -1, (44, 42), (50, 48), (45, 50))

@jur('marin', (30, 21, 15), (6, 12, 22))
def _(d):
    costume(d, 0, False); d.forme(d.pol((16, 27), (40, 27), (28, 42)), 2, 2, 2); tete(d); d.forme(d.rond(17, 1, 39, 9, 3), 0, 1, 2); d.plat(d.rec(18, 7, 38, 9), 2, 3)
    visage(d, bouche='sourire'); d.forme(d.pol((19, 20), (37, 20), (33, 28), (23, 28)), 2, 2, 2); d.tr(0, 26, 23, 30, 23)
    bras(d, 1, (12, 38), (18, 47), (34, 45), robe=0); bras(d, -1, (44, 38), (36, 49), (22, 46), robe=0)

@jur('greffier', (29, 21, 15), (11, 15, 15))
def _(d):
    corps(d, 2); tete(d); d.forme(d.pol((18, 11), (20, 3), (36, 3), (38, 11), (30, 7)), 2, 2, 2); visage(d, lun=True)
    for i in range(6): d.forme(d.rec(10 + (i * 5) % 4, 50 - i * 3, 42 + (i * 5) % 4, 54 - i * 3), i % 2, 1, 1, False)
    d.tr(3, 44, 34, 50, 22, e=2); bras(d, -1, (44, 42), (48, 38), (45, 34))

@jur('souverain', (31, 21, 9), (19, 4, 9))
def _(d):
    corps(d, rabat=False, large=5); d.forme(d.pol((10, 28), (46, 28), (50, 36), (28, 46), (6, 36)), 0, 1, 3)
    for x, y in ((14, 33), (21, 37), (28, 40), (35, 37), (42, 33)): d.plat(d.rec(x, y, x + 1, y + 2), 3)
    d.plat(d.rond(19, 6, 37, 27, 7), 3); d.plat(d.rec(22, 14, 25, 15), 0); d.plat(d.rec(31, 14, 34, 15), 0)     # visage vide
    d.couronne(28, 9, 11, 7)
    bras(d, 1, (8, 40), (3, 30), (6, 20)); d.forme(d.ell(1, 8, 11, 18), 1, 2, 3); bras(d, -1, (48, 40), (53, 30), (50, 20)); d.forme(d.tra((50, 20), (50, 4), e=3), 1, 2, 1, False)


def rendu(n, t=0):
    d = D(t); J[n][0](d); return d.a


def couleurs(n):
    f = lambda c: tuple(v * 255 // 31 for v in c)
    return [(255, 255, 255), f(J[n][1]), f(J[n][2]), (0, 0, 0)]


def png(a, n):
    im = Image.fromarray(a, 'P'); im.putpalette(sum((list(c) for c in couleurs(n)), [])); return im


def ecrire(racine):
    for n in J: png(rendu(n), n).save(f'{racine}/gfx/trainers/pk_{n}.png')


if __name__ == '__main__':
    W = Image.new('RGB', (8 * 58, 3 * 58), (120, 130, 120))
    for i, n in enumerate(J): W.paste(png(rendu(n), n).convert('RGB'), ((i % 8) * 58 + 1, (i // 8) * 58 + 1))
    W.resize((W.width * 3, W.height * 3), 0).save('/tmp/ju.png')
