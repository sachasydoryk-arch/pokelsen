"""Les 41 Concepts, dessinés par le code : face (2 images) et dos.

0 = blanc, 1 = teinte claire, 2 = teinte sombre, 3 = encre.
"""
import math
import numpy as np
from PIL import Image, ImageDraw

N = 56


class D:
    def __init__(s, t=0, dos=False):
        s.t, s.dos = t, dos
        s.a = np.zeros((N, N), np.uint8)
        s.m = np.zeros((N, N), bool)      # silhouette

    # --- masques
    def _m(s, f):
        im = Image.new('1', (N, N)); f(ImageDraw.Draw(im)); return np.array(im)

    def ell(s, x0, y0, x1, y1): return s._m(lambda d: d.ellipse((x0, y0, x1, y1), fill=1))
    def pol(s, *p): return s._m(lambda d: d.polygon(p, fill=1))
    def rec(s, x0, y0, x1, y1): return s._m(lambda d: d.rectangle((x0, y0, x1, y1), fill=1))
    def rond(s, x0, y0, x1, y1, r): return s._m(lambda d: d.rounded_rectangle((x0, y0, x1, y1), r, fill=1))
    def tra(s, *p, e=3):
        def f(d):
            d.line(p, fill=1, width=e, joint='curve')
            for x, y in p:
                d.ellipse((x - e // 2, y - e // 2, x + e // 2, y + e // 2), fill=1)
        return s._m(f)

    # --- rendu
    def forme(s, m, c=1, o=2, ep=3, hl=True, bord=3):
        """pose une forme ombrée (lumière en haut à gauche) et cernée"""
        s.a[m] = c
        dec = np.zeros_like(m); dec[:N - ep, :N - ep] = m[ep:, ep:]
        s.a[m & ~dec] = o
        if hl:
            dd = np.zeros_like(m); dd[2:, 2:] = m[:-2, :-2]
            d1 = np.zeros_like(m); d1[1:, 1:] = m[:-1, :-1]
            s.a[m & ~dd & d1] = 0
        s.a[s.contour(m)] = bord
        s.m |= m
        return m

    def contour(s, m):
        p = np.pad(m, 1)
        inn = p[:-2, 1:-1] & p[2:, 1:-1] & p[1:-1, :-2] & p[1:-1, 2:]
        return m & ~inn

    def plat(s, m, c, bord=None):
        s.a[m] = c
        if bord is not None:
            s.a[s.contour(m)] = bord
        s.m |= m

    def px(s, c, *pts):
        for x, y in pts:
            if 0 <= x < N and 0 <= y < N:
                s.a[y, x] = c; s.m[y, x] = True

    def tr(s, c, *p, e=1):
        im = Image.new('1', (N, N)); ImageDraw.Draw(im).line(p, fill=1, width=e)
        m = np.array(im); s.a[m] = c; s.m |= m

    # --- visage (jamais de dos)
    def oeil(s, x, y, r=3, regard=(0, 0), mechant=0):
        if s.dos: return
        if s.t == 1 and not mechant:
            s.tr(3, x - r, y, x + r, y); return
        m = s.ell(x - r, y - r, x + r, y + r)
        s.plat(m, 0, 3)
        s.plat(s.rec(x - 1 + regard[0], y - 1 + regard[1], x + regard[0], y + 1 + regard[1]), 3)
        if mechant:
            s.tr(3, x - r - 1, y - r + (0 if mechant > 0 else 2), x + r + 1, y - r + (2 if mechant > 0 else 0), e=2)

    def yeux(s, x, y, ec, r=3, regard=(0, 0), mechant=0):
        s.oeil(x - ec, y, r, regard, mechant); s.oeil(x + ec, y, r, regard, -mechant)

    def points(s, x, y, ec):
        if s.dos: return
        for k in (-1, 1):
            if s.t: s.tr(3, x + k * ec - 1, y + 1, x + k * ec + 1, y + 1)
            else: s.plat(s.rec(x + k * ec - 1, y - 1, x + k * ec, y + 1), 3)

    def bouche(s, x, y, w=4, type='sourire'):
        if s.dos: return
        if type == 'sourire': s.tr(3, x - w, y, x - w + 1, y + 1, x + w - 1, y + 1, x + w, y)
        elif type == 'triste': s.tr(3, x - w, y + 1, x - w + 1, y, x + w - 1, y, x + w, y + 1)
        elif type == 'dents':
            s.plat(s.rec(x - w, y, x + w, y + 4), 0, 3)
            for i in range(x - w + 2, x + w, 3): s.tr(3, i, y, i, y + 4)
        elif type == 'gueule':
            s.plat(s.pol((x - w, y), (x + w, y), (x + w - 2, y + 5 + s.t * 2), (x - w + 2, y + 5 + s.t * 2)), 3)
            s.px(0, (x - w + 2, y + 1), (x + w - 2, y + 1), (x - w + 3, y + 1), (x + w - 3, y + 1))

    def lunettes(s, x, y, ec=6, r=5):
        if s.dos: return
        for k in (-1, 1):
            m = s.ell(x + k * ec - r, y - r, x + k * ec + r, y + r); s.plat(m, 0, 3)
            if s.t: s.tr(3, x + k * ec - 2, y, x + k * ec + 2, y)
            else: s.plat(s.rec(x + k * ec - 1, y - 1, x + k * ec, y + 1), 3)
        s.tr(3, x - ec + r, y, x + ec - r, y)

    def para(s, x, y, c=3):
        """glyphe §"""
        for j, l in enumerate([" 333 ", "3   3", "3    ", " 33  ", "3  3 ", "3   3", " 3  3", "  33 ", "    3", "3   3", " 333 "]):
            for i, k in enumerate(l):
                if k == '3': s.px(c, (x + i, y + j))

    def texte(s, x0, y0, x1, y1, pas=3, c=3, g=1):
        for j, y in enumerate(range(y0, y1, pas)):
            fin = x1 - (j * 5 + g * 3) % 7
            s.tr(c, x0, y, max(x0 + 2, fin), y)

    def couronne(s, x, y, w=8, h=7):
        s.forme(s.pol((x - w, y), (x - w - 1, y - h), (x - w // 2, y - h // 2), (x, y - h - 2), (x + w // 2, y - h // 2), (x + w + 1, y - h), (x + w, y)), 0, 1, 2, False)

    def pied(s, x, y, w=5, h=3):
        s.forme(s.ell(x - w, y - h, x + w, y + h), 1, 2, 2, False)


C = {}
def concept(nom, clair, sombre):
    def deco(f):
        C[nom] = (f, clair, sombre); return f
    return deco


# ================= Normativistes : la pyramide
@concept('PYRAMIOU', (31, 26, 10), (24, 14, 3))
def _(d):
    y = d.t
    d.pied(20, 50); d.pied(36, 50)
    d.forme(d.pol((28, 12 + y), (48, 49), (8, 49)), ep=6)
    d.tr(3, 15, 37, 41, 37); d.tr(3, 21, 26 + y, 35, 26 + y)
    d.oeil(28, 31, 4); d.bouche(28, 42, 4)

@concept('HIERARKE', (31, 26, 10), (24, 12, 3))
def _(d):
    y = d.t
    d.forme(d.tra((12, 36), (4, 30 - 3 * y), e=5)); d.forme(d.tra((44, 36), (52, 30 - 3 * y), e=5))
    d.pied(18, 51, 6); d.pied(38, 51, 6)
    d.forme(d.pol((14, 34), (42, 34), (50, 50), (6, 50)), ep=5)
    d.forme(d.pol((20, 20 - y), (36, 20 - y), (42, 32 - y), (14, 32 - y)), ep=4)
    d.forme(d.pol((28, 3 - y), (35, 17 - y), (21, 17 - y)), ep=4)
    d.yeux(28, 27 - y, 6, 3); d.oeil(28, 12 - y, 2)
    d.bouche(28, 40, 6); d.texte(12, 45, 44, 49, 3)

@concept('STUFENBAU', (31, 27, 12), (22, 10, 4))
def _(d):
    y = d.t
    for k in (-1, 1):
        d.forme(d.tra((28 + k * 14, 34), (28 + k * 23, 28), (28 + k * 24, 18 - 3 * y), e=5))
        d.forme(d.ell(28 + k * 24 - 4, 10 - 3 * y, 28 + k * 24 + 4, 18 - 3 * y), 0, 1)
    for i, (w, y0) in enumerate(((25, 44), (19, 34), (13, 24), (8, 14))):
        d.forme(d.pol((28 - w + 3, y0), (28 + w - 3, y0), (28 + w, y0 + 9), (28 - w, y0 + 9)), ep=4)
    d.forme(d.pol((28, 1 - y), (34, 12 - y), (22, 12 - y)), 0, 1, 3, False)
    d.oeil(28, 8 - y, 2)
    d.yeux(28, 28, 6, 3, mechant=1); d.bouche(28, 37, 7, 'dents')
    d.para(14, 45 - 3 + 0) if False else None
    d.texte(9, 47, 47, 52, 3)

# ================= Jusnaturalistes : l'arbre
@concept('JUSTIGE', (17, 28, 10), (6, 17, 6))
def _(d):
    y = d.t
    d.forme(d.ell(16, 30, 40, 52), 1, 2, 4)
    d.forme(d.tra((28, 30), (28, 18 - y), e=3))
    d.forme(d.pol((28, 20 - y), (18, 8 - y), (6, 10), (12, 20)), 1, 2)
    d.forme(d.pol((28, 20 - y), (38, 8 - y), (50, 10), (44, 20)), 1, 2)
    d.tr(3, 26, 19 - y, 12, 13); d.tr(3, 30, 19 - y, 44, 13)
    d.pied(21, 52, 4, 2); d.pied(35, 52, 4, 2)
    d.points(28, 40, 6); d.bouche(28, 45, 3)

@concept('EQUITRONC', (18, 28, 10), (15, 10, 5))
def _(d):
    y = d.t
    d.forme(d.pol((20, 24), (36, 24), (38, 48), (46, 53), (10, 53), (18, 48)), 0, 2, 5)
    # fléau de balance
    d.forme(d.tra((6, 22 + 2 * y), (28, 18), (50, 22 - 2 * y), e=3), 1, 2)
    for x, yy in ((6, 22 + 2 * y), (50, 22 - 2 * y)):
        d.tr(3, x, yy, x - 5, yy + 11); d.tr(3, x, yy, x + 5, yy + 11)
        d.forme(d.pol((x - 6, yy + 11), (x + 5, yy + 11), (x + 3, yy + 15), (x - 4, yy + 15)), 1, 2, 2, False)
    d.forme(d.ell(14, 4, 30, 20)); d.forme(d.ell(26, 4, 42, 20)); d.forme(d.ell(19, 1 - y, 37, 18))
    d.points(28, 32, 5); d.bouche(28, 38, 4)
    d.tr(2, 23, 44, 23, 50); d.tr(2, 32, 43, 33, 49)

@concept('CHENELOUIS', (16, 26, 9), (15, 9, 4))
def _(d):
    y = d.t
    d.forme(d.pol((20, 28), (36, 28), (39, 46), (50, 53), (6, 53), (17, 46)), 0, 2, 6)
    d.forme(d.tra((19, 36), (8, 32), (4, 38 - 3 * y), e=4), 0, 2); d.forme(d.tra((37, 36), (48, 32), (52, 38 + y), e=4), 0, 2)
    for b in ((3, 14, 21, 32), (35, 14, 53, 32), (9, 6, 27, 25), (29, 6, 47, 25), (16, 9, 40, 30)):
        d.forme(d.ell(*b))
    d.a[d.ell(17, 10, 39, 29) & (d.a == 3)] = 1
    d.couronne(28, 9 - y, 9, 6)
    d.yeux(28, 20, 7, 3, mechant=1)
    if not d.dos: d.forme(d.pol((22, 26), (34, 26), (31, 40), (28, 45), (25, 40)), 0, 1, 3, False)
    d.bouche(28, 27, 4, 'triste')
    d.tr(3, 14, 52, 20, 47); d.tr(3, 42, 52, 36, 47)

# ================= Décisionnistes : flamme et couronne
def flamme(d, x, y, w, h, c=1, o=2):
    t = d.t * 2 - 1
    d.forme(d.pol((x - w, y), (x - w, y - h // 3), (x - w // 2 - 1, y - h // 2), (x - w // 2 + t, y - h * 3 // 4), (x - 1, y - h * 3 // 5), (x + t, y - h),
                  (x + w // 2, y - h * 3 // 5), (x + w - 2, y - h * 3 // 4 - t), (x + w, y - h // 3), (x + w, y)), c, o)

@concept('DECRETIN', (31, 18, 8), (24, 5, 4))
def _(d):
    flamme(d, 28, 30, 14, 28)
    d.forme(d.ell(13, 20, 43, 48), 1, 2, 5)
    d.plat(d.ell(20, 34, 36, 47), 0)
    d.pied(20, 49, 5); d.pied(36, 49, 5)
    d.forme(d.rond(38, 32 - d.t * 3, 47, 45 - d.t * 3, 1), 0, 1, 2, False); d.texte(40, 35 - d.t * 3, 46, 43 - d.t * 3, 3)
    d.yeux(28, 29, 6, 4, (1, 0)); d.bouche(28, 38, 3, 'gueule')

@concept('ORDONNEAU', (31, 17, 7), (22, 4, 4))
def _(d):
    y = d.t
    flamme(d, 28, 22, 15, 21)
    d.forme(d.pol((10, 28), (3, 46), (14, 50), (18, 34)), 1, 2); d.forme(d.pol((46, 28), (53, 46), (42, 50), (38, 34)), 1, 2)
    d.forme(d.ell(15, 24, 41, 53), 0, 1, 6)
    d.forme(d.ell(14, 12, 42, 36), 1, 2, 5)
    d.couronne(28, 14 - y, 8, 6)
    d.yeux(28, 23, 7, 3, mechant=1); d.bouche(28, 29, 6, 'gueule')
    d.forme(d.tra((46, 44), (46, 16 - y), e=3), 0, 1, 1, False); d.forme(d.ell(42, 9 - y, 50, 17 - y), 1, 2, 2)
    d.pied(20, 52, 6); d.pied(36, 52, 6)

@concept('LEVIATHAN', (30, 14, 8), (17, 3, 6))
def _(d):
    y = d.t
    # corps fait de petits sujets
    d.forme(d.pol((14, 24), (42, 24), (52, 54), (4, 54)), 1, 2, 7)
    for j in range(4):
        for i in range(6 + j):
            x = 28 + (i - (5 + j) / 2) * 6; yy = 30 + j * 6
            d.plat(d.ell(int(x) - 2, yy - 2, int(x) + 1, yy + 1), 0, 3)
    d.forme(d.tra((14, 28), (5, 22), (5, 4 - y), e=3), 0, 1, 1, False)       # épée
    d.forme(d.pol((3, 14), (5, 0), (8, 14)), 0, 1, 2, False); d.tr(3, 0, 15, 11, 15, e=2)
    d.forme(d.tra((42, 28), (50, 22), (50, 8 + y), e=4), 1, 2); d.forme(d.ell(46, 2 + y, 55, 11 + y), 0, 1, 3)
    d.forme(d.ell(17, 8, 39, 30), 1, 2, 5)
    d.couronne(28, 10, 10, 8)
    d.yeux(28, 18, 6, 3, mechant=1); d.bouche(28, 24, 5, 'dents')

# ================= Faits
@concept('FAITDIVER', (26, 26, 24), (16, 16, 18))
def _(d):
    y = d.t * 2
    d.forme(d.pol((12, 22), (18, 14 + y), (27, 19), (38, 12 + y), (45, 21), (43, 34), (47, 44), (36, 48), (24, 46), (13, 49), (10, 36)), 0, 1, 5)
    d.texte(17, 26, 40, 27); d.texte(16, 41, 38, 46, 3, 2)
    d.tr(2, 20, 18 + y, 25, 24); d.tr(2, 40, 17, 36, 24)
    d.yeux(28, 32, 6, 4, (1, 1)); d.pied(19, 50, 4, 2); d.pied(37, 50, 4, 2)

@concept('FACTUM', (28, 24, 18), (15, 11, 10))
def _(d):
    y = d.t
    d.forme(d.tra((12, 32), (4, 40 - y * 4), e=6)); d.forme(d.tra((44, 32), (52, 24 + y * 3), e=6))
    d.pied(18, 51, 7); d.pied(38, 51, 7)
    d.forme(d.rond(9, 10, 47, 48, 3), 1, 2, 6)
    d.plat(d.rec(13, 14, 41, 18), 3); d.texte(15, 16, 40, 17, 3, 0)
    d.forme(d.rec(13, 33, 25, 44), 0, 1, 2, False); d.texte(30, 34, 43, 45, 3)
    d.yeux(28, 25, 8, 4, mechant=1); d.bouche(28, 31, 3, 'triste')

# ================= Textualistes
@concept('ALINEA', (18, 24, 31), (7, 11, 24))
def _(d):
    y = d.t
    d.forme(d.tra((32, 20), (32, 48), e=5)); d.forme(d.tra((41, 20), (41, 48), e=5))
    d.forme(d.rec(28, 9, 46, 14), 1, 2, 2, False)
    d.forme(d.ell(9, 9 - y, 35, 34 - y), 1, 2, 5)
    d.points(20, 20 - y, 5); d.bouche(20, 26 - y, 3)
    d.pied(32, 50, 5, 3); d.pied(43, 50, 5, 3)

@concept('ARTICLON', (18, 24, 31), (6, 10, 24))
def _(d):
    y = d.t
    d.forme(d.tra((14, 30), (5, 22 + 4 * y), e=4)); d.forme(d.tra((42, 30), (51, 22 - 2 * y), e=4))
    d.pied(20, 51, 6); d.pied(36, 51, 6)
    m = d.pol((12, 6), (38, 6), (45, 13), (45, 49), (12, 49)); d.forme(m, 0, 1, 4, False)
    d.forme(d.pol((38, 6), (45, 13), (38, 13)), 1, 2, 2, False)
    if not d.dos: d.tr(3, 17, 11, 20, 11); d.tr(3, 17, 11, 17, 15); d.texte(23, 11, 35, 15, 3)
    d.yeux(28, 25, 7, 4, mechant=1); d.bouche(28, 32, 5, 'gueule'); d.texte(17, 42, 41, 48, 3)

@concept('CODEX', (28, 9, 9), (14, 3, 8))
def _(d):
    y = d.t * 2
    d.pied(16, 51, 6); d.pied(40, 51, 6)
    d.forme(d.pol((5, 34), (50, 34), (52, 49), (7, 49)), 1, 2, 4)
    d.forme(d.pol((9, 30), (49, 30), (49, 37), (9, 37)), 0, 1, 2, False)
    for yy in (32, 34): d.tr(2, 11, yy, 47, yy)
    if not d.dos:
        for x in range(10, 48, 6): d.forme(d.pol((x, 32), (x + 5, 32), (x + 2, 25)), 0, 1, 2, False)
        d.forme(d.pol((24, 34), (33, 34), (37, 47), (30, 50), (27, 44)), 1, 2)
    d.forme(d.pol((7, 8 - y), (48, 4 - y), (51, 20 - y), (8, 24 - y)), 1, 2, 4)
    d.forme(d.pol((10, 23 - y), (50, 19 - y), (50, 23 - y), (10, 27 - y)), 0, 1, 2, False)
    if not d.dos:
        for x in range(12, 48, 6): d.forme(d.pol((x, 26 - y - (x - 12) // 9), (x + 5, 26 - y - (x - 12) // 9), (x + 2, 31 - y)), 0, 1, 2, False)
    d.yeux(29, 13 - y, 9, 4, mechant=1)

# ================= Sociologiques
@concept('ANOMIE', (24, 17, 29), (12, 7, 19))
def _(d):
    y = d.t
    d.forme(d.pol((14, 20), (28, 9 + y), (42, 20), (46, 44), (40, 50), (34, 44), (28, 51), (22, 44), (15, 50), (10, 44)), 1, 2, 5)
    for x, yy in ((19, 25), (36, 22), (27, 33), (17, 38), (38, 35)):
        d.points(x, yy + (x % 2) * y, 2)
        if not d.dos: d.tr(3, x - 1, yy + 4, x + 1, yy + 4)

@concept('COLLECTIF', (25, 17, 29), (12, 6, 19))
def _(d):
    y = d.t
    P = [(13, 18, 8), (42, 17, 8), (28, 11, 9), (8, 34, 8), (48, 34, 8), (20, 30, 9), (37, 30, 9), (28, 44, 10), (14, 47, 7), (42, 47, 7)]
    for i, (x, yy, r) in enumerate(P):
        yy += y * (1 if i % 2 else -1)
        d.forme(d.ell(x - r, yy - r, x + r, yy + r), 1, 2, 3)
        d.points(x, yy - 1, 3)
        d.bouche(x, yy + 3, 2, ['sourire', 'triste'][i % 2])

# ================= Réalistes : le maillet
@concept('JUGEOT', (27, 19, 11), (15, 8, 4))
def _(d):
    y = d.t
    d.forme(d.tra((28, 28), (28, 44), e=7))
    d.pied(20, 50, 6); d.pied(36, 50, 6)
    d.forme(d.rond(6, 10 + y, 49, 32 + y, 3), 1, 2, 5)
    d.forme(d.rec(6, 10 + y, 13, 32 + y), 2, 2, 2, False); d.forme(d.rec(42, 10 + y, 49, 32 + y), 2, 2, 2, False)
    d.yeux(28, 20 + y, 6, 3); d.bouche(28, 27 + y, 3)

@concept('COURSUPREM', (28, 20, 11), (14, 6, 6))
def _(d):
    y = d.t
    d.forme(d.pol((14, 24), (42, 24), (50, 54), (6, 54)), 2, 2, 5)
    if not d.dos: d.forme(d.pol((24, 26), (32, 26), (34, 40), (28, 38), (22, 40)), 0, 1, 2, False)
    d.forme(d.tra((14, 30), (8, 40), e=6), 2, 2); d.forme(d.tra((42, 30), (49, 24 - 4 * y), e=6), 2, 2)
    d.forme(d.tra((49, 24 - 4 * y), (49, 10 - 4 * y), e=3), 1, 2, 1, False); d.forme(d.rond(40, 2 + 0 * y, 55, 11, 1), 1, 2, 3)
    d.forme(d.ell(10, 6, 24, 28), 0, 1, 3); d.forme(d.ell(30, 6, 44, 28), 0, 1, 3)
    for yy in (12, 17, 22): d.tr(1, 13, yy, 20, yy); d.tr(1, 34, yy, 41, yy)
    d.forme(d.ell(16, 5, 38, 28), 1, 2, 4); d.forme(d.ell(15, 2, 39, 13), 0, 1, 3)
    d.yeux(27, 17, 5, 3, mechant=1); d.bouche(27, 23, 4, 'triste')
    d.texte(12, 48, 44, 53, 3, 1)

# ================= Critiques
@concept('SOUPCON', (17, 15, 24), (8, 6, 14))
def _(d):
    y = d.t
    d.forme(d.tra((40, 42), (49, 36), (47, 22 - 3 * y), e=4), 2, 2)
    d.forme(d.ell(15, 28, 43, 52), 2, 2, 4)
    d.forme(d.pol((12, 5), (22, 15), (12, 24)), 2, 2); d.forme(d.pol((44, 5), (34, 15), (44, 24)), 2, 2)
    d.forme(d.ell(11, 11, 45, 38), 2, 2, 4)
    d.oeil(21, 24, 5, (y, 0)); d.oeil(36, 24, 5, (y, 0))
    if not d.dos: d.tr(1, 30, 18, 42, 16, e=2)
    d.bouche(28, 32, 4, 'triste'); d.pied(21, 52, 4, 2); d.pied(35, 52, 4, 2)

@concept('DECONSTRUX', (19, 15, 25), (8, 5, 15))
def _(d):
    y = d.t * 2
    d.forme(d.pol((8, 6 - y // 2), (24, 9), (22, 24), (6, 22)), 2, 2, 4)
    d.forme(d.pol((30, 7), (48, 4 - y), (50, 21 - y), (31, 23)), 1, 2, 4)
    d.forme(d.pol((14, 28), (42, 26), (39, 42), (17, 43)), 2, 2, 5)
    d.forme(d.pol((2, 28 + y), (10, 27 + y), (11, 41 + y), (4, 43 + y)), 1, 2, 3); d.forme(d.pol((46, 26 - y), (54, 28 - y), (52, 42 - y), (45, 40 - y)), 1, 2, 3)
    d.forme(d.pol((12, 47), (26, 46), (24, 54), (9, 54)), 1, 2, 3); d.forme(d.pol((31, 45), (44, 47), (48, 54), (32, 54)), 2, 2, 3)
    d.oeil(16, 15, 4, mechant=1); d.oeil(40, 14 - y // 2, 4, mechant=-1)
    d.bouche(28, 32, 7, 'dents')
    d.tr(3, 24, 14, 30, 15); d.tr(3, 26, 24, 27, 27)

# ================= Institutions
@concept('GUICHETON', (22, 24, 27), (11, 13, 18))
def _(d):
    y = d.t
    d.pied(17, 51, 6); d.pied(39, 51, 6)
    d.forme(d.rond(9, 8, 47, 49, 2), 1, 2, 5)
    d.forme(d.rec(7, 5, 49, 12), 0, 1, 3, False); d.texte(18, 8, 38, 10)
    d.plat(d.rec(14, 16, 42, 32), 3)
    if not d.dos:
        d.plat(d.ell(20, 18, 36, 38), 0); d.plat(d.rec(14, 32, 42, 38), 1)
        d.yeux(28, 24, 4, 3); d.tr(3, 14, 32, 42, 32)
        if y: d.plat(d.rec(14, 16, 42, 21), 2); d.tr(3, 14, 21, 42, 21)
    d.forme(d.rec(5, 33, 51, 38), 0, 1, 2, False); d.texte(15, 42, 40, 47, 3)

@concept('ADMINOTAUR', (21, 23, 27), (11, 9, 15))
def _(d):
    y = d.t
    d.forme(d.pol((8, 26), (48, 26), (43, 50), (13, 50)), 1, 2, 6)
    d.forme(d.tra((9, 30), (4, 42 - 2 * y), e=8)); d.forme(d.tra((47, 30), (52, 42 + y), e=8))
    d.pied(17, 52, 7, 3); d.pied(39, 52, 7, 3)
    if not d.dos:                     # labyrinthe sur le torse
        d.plat(d.rec(17, 32, 39, 47), 0, 3)
        for p in ((20, 35, 36, 35), (20, 35, 20, 44), (20, 44, 33, 44), (36, 35, 36, 47), (24, 38, 33, 38), (24, 38, 24, 41), (24, 41, 29, 41), (33, 38, 33, 44)): d.tr(3, *p)
    d.forme(d.tra((17, 12), (7, 11), (4, 2), e=5), 0, 1); d.forme(d.tra((39, 12), (49, 11), (52, 2), e=5), 0, 1)
    d.forme(d.pol((16, 6), (40, 6), (38, 22), (34, 30), (22, 30), (18, 22)), 1, 2, 5)
    d.yeux(28, 14, 6, 3, mechant=1); d.plat(d.ell(22, 22, 34, 29), 2, 3)
    if not d.dos: d.px(3, (25, 25), (31, 25)); d.plat(d.ell(26, 27, 30, 32) & ~d.ell(27, 27, 29, 30), 0, 3)

@concept('SCEAULIDE', (30, 12, 10), (19, 4, 6))
def _(d):
    y = d.t
    d.forme(d.pol((18, 38), (12, 54), (19, 51), (23, 55), (27, 40)), 0, 1, 3); d.forme(d.pol((38, 38), (44, 54), (37, 51), (33, 55), (29, 40)), 0, 1, 3)
    m = d.ell(10, 8 + y, 46, 43 + y)
    for k in range(10):
        a = k * math.pi / 5; x, yy = 28 + 18 * math.cos(a), 25.5 + y + 17 * math.sin(a); m |= d.ell(x - 4, yy - 4, x + 4, yy + 4)
    d.forme(m, 1, 2, 5); d.plat(d.ell(15, 13 + y, 41, 38 + y) & ~d.ell(17, 15 + y, 39, 36 + y), 2)
    d.yeux(28, 23 + y, 6, 3); d.bouche(28, 30 + y, 4)

@concept('GARDESCEAU', (30, 13, 10), (16, 4, 8))
def _(d):
    y = d.t
    d.forme(d.pol((18, 26), (38, 26), (45, 53), (11, 53)), 2, 2, 5)
    m = d.ell(10, 2 + y, 46, 32 + y)
    for k in range(10):
        a = k * math.pi / 5; m |= d.ell(28 + 18 * math.cos(a) - 4, 17 + y + 15 * math.sin(a) - 4, 28 + 18 * math.cos(a) + 4, 17 + y + 15 * math.sin(a) + 4)
    d.forme(m, 1, 2, 5)
    d.yeux(28, 14 + y, 7, 4, mechant=1); d.bouche(28, 22 + y, 5, 'triste')
    d.forme(d.rond(1, 26 - y, 17, 50 - y, 5), 0, 1, 4); d.para(7, 33 - y, 2)
    d.forme(d.tra((46, 54), (46, 22), e=3), 1, 2, 1, False); d.forme(d.rond(41, 14, 51, 24, 2), 0, 1, 3)

# ================= Coutume : la pierre
@concept('OPINIO', (25, 21, 16), (14, 11, 9))
def _(d):
    y = d.t
    d.forme(d.pol((14, 28 + y), (22, 19 + y), (36, 18 + y), (45, 29 + y), (46, 44), (38, 50), (17, 50), (9, 42)), 1, 2, 6)
    d.points(27, 34, 6); d.bouche(27, 40, 3)
    d.tr(2, 33, 21 + y, 36, 27); d.tr(2, 15, 41, 20, 44)

@concept('COUTUMULUS', (25, 21, 15), (13, 10, 9))
def _(d):
    y = d.t
    d.forme(d.rond(2, 38, 27, 53, 6), 1, 2, 4); d.forme(d.rond(29, 38, 54, 53, 6), 1, 2, 4)
    d.forme(d.rond(9, 23, 47, 40, 7), 1, 2, 5)
    d.forme(d.rond(13, 5 - y, 42, 25 - y, 8), 1, 2, 5)
    d.forme(d.pol((14, 7 - y), (24, 2 - y), (36, 3 - y), (42, 9 - y), (34, 11 - y), (22, 9 - y)), 0, 1, 2, False)
    d.yeux(28, 15 - y, 6, 3, mechant=1); d.bouche(28, 29, 9, 'dents')
    d.tr(2, 8, 43, 14, 49); d.tr(2, 45, 42, 40, 48)

@concept('PALIMPSEST', (29, 24, 15), (17, 11, 6))
def _(d):
    y = d.t
    d.forme(d.tra((44, 50), (18, 50), (10, 44), (16, 36), (40, 36), (47, 29), (40, 22), (28, 22), e=11), 1, 2, 4)
    d.texte(18, 34, 40, 38, 3, 2); d.texte(20, 49, 42, 53, 3, 2)
    d.forme(d.ell(39, 44, 51, 56), 0, 1, 3); d.tr(3, 45, 50, 47, 50)
    d.forme(d.rond(8, 6 - y, 34, 26 - y, 5), 1, 2, 4); d.forme(d.ell(4, 6 - y, 13, 26 - y), 0, 1, 2)
    d.yeux(23, 14 - y, 5, 3, mechant=1); d.bouche(23, 20 - y, 4, 'gueule')

@concept('TUTU', (28, 28, 30), (18, 20, 26))
def _(d):
    y = d.t
    m = d.pol((28, 8 + y), (40, 13), (44, 28), (50, 46), (42, 50), (35, 46), (28, 51), (21, 46), (14, 50), (6, 46), (12, 28), (16, 13)); c = d.contour(m)
    d.plat(m, 0); d.a[c] = 3
    yy, xx = np.where(c)
    for a, b in zip(yy, xx):                     # contour en pointillés : un mot sans référence
        if (a + b) % 6 < 2: d.a[a, b] = 0
    d.yeux(28, 24, 6, 4); d.plat(d.ell(25, 33, 31, 40), 0, 3) if not d.dos else None

# ================= Exception
@concept('URGENTIN', (31, 22, 6), (26, 6, 4))
def _(d):
    y = d.t
    d.forme(d.pol((28, 5), (50, 45), (6, 45)), 1, 2, 5)
    d.plat(d.pol((28, 14), (42, 41), (14, 41)), 0)
    if not d.dos: d.plat(d.pol((25, 19), (31, 19), (29, 30), (27, 30)), 3); d.plat(d.rec(26, 32 , 30, 35), 3)
    d.oeil(20, 38, 3, mechant=1); d.oeil(36, 38, 3, mechant=-1)
    for k in (-1, 1):
        d.tr(3, 28 + k * 10, 45, 28 + k * (12 + 2 * y), 53, e=2); d.tr(3, 28 + k * (12 + 2 * y), 53, 28 + k * (17 + 2 * y), 53, e=2)
        d.tr(3, 28 + k * 17, 30, 28 + k * 25, 22 + k * y * 3, e=2)

@concept('EXCEPTOR', (28, 8, 8), (8, 4, 10))
def _(d):
    y = d.t
    flamme(d, 28, 34, 24, 34, 1, 2)
    d.forme(d.pol((16, 22), (40, 22), (52, 54), (4, 54)), 2, 2, 5)
    d.forme(d.tra((12, 34), (3, 26 - 3 * y), e=5), 2, 2); d.forme(d.tra((44, 34), (53, 26 - 3 * y), e=5), 2, 2)
    d.forme(d.pol((14, 10), (42, 10), (40, 26), (28, 33), (16, 26)), 0, 1, 4)
    d.oeil(21, 18, 4, mechant=1); d.oeil(35, 18, 4, mechant=-1)
    if not d.dos: d.tr(3, 23, 26, 33, 26, e=2)
    for x in (16, 28, 40): d.tr(1, x, 40, x + (x - 28) // 4, 52)

@concept('DROIDELOM', (31, 28, 14), (12, 14, 26))
def _(d):
    y = d.t
    for k in (-1, 1):
        d.forme(d.pol((28 + k * 12, 26), (28 + k * 27, 14 - 4 * y), (28 + k * 26, 30), (28 + k * 14, 38)), 0, 1, 3)
    d.forme(d.rond(13, 12, 43, 50, 13), 2, 2, 4)
    d.plat(d.rec(18, 25, 38, 46), 0, 3); d.tr(3, 28, 25, 28, 46)
    d.texte(20, 36, 27, 45, 3); d.texte(31, 36, 37, 45, 3)
    d.yeux(28, 20, 5, 3); d.bouche(28, 29, 3)
    d.forme(d.ell(16, 2 - y, 40, 8 - y) & ~d.ell(20, 4 - y, 36, 6 - y), 1, 2, 1, False)

@concept('SERVIPUBLI', (28, 11, 8), (14, 12, 18))
def _(d):
    y = d.t
    d.tr(3, 28, 1, 20, 8, e=2); d.tr(3, 28, 1, 36, 8, e=2)
    d.forme(d.rond(7, 8, 49, 47, 5), 1, 2, 5)
    d.plat(d.rec(12, 14, 44, 30), 0, 3); d.tr(3, 28, 14, 28, 17)
    d.yeux(28, 23, 8, 4); d.bouche(28, 27, 3)
    d.forme(d.rec(10, 9, 46, 13), 0, 1, 1, False); d.texte(16, 11, 40, 12)
    d.plat(d.ell(10, 34, 18, 42), 0, 3); d.plat(d.ell(38, 34, 46, 42), 0, 3); d.tr(3, 22, 36, 34, 36); d.tr(3, 22, 39, 34, 39)
    d.plat(d.rec(9, 47, 47, 50), 2, 3)
    for x in (16, 40): d.forme(d.ell(x - 5, 46 , x + 5, 55), 2, 2, 2); d.px(0, (x - 1 + y, 50), (x + 1 - y, 51))

# ================= Cavalier législatif et loi-fleuve
@concept('CAVALIER', (30, 22, 12), (18, 9, 5))
def _(d):
    y = d.t
    d.forme(d.rond(14, 47, 44, 54, 2), 1, 2, 3)
    d.forme(d.pol((18, 47), (22, 36), (16, 31), (8, 32), (6, 25), (20, 12 + y), (24, 5 + y), (29, 11 + y), (39, 17), (43, 32), (40, 47)), 1, 2, 6)
    d.oeil(22, 21, 3, (-1, 0)); d.tr(3, 8, 29, 14, 28)
    for k in range(4): d.tr(2, 33 + k * 2, 15 + k * 6, 40 + k, 19 + k * 6)

@concept('LOIFLEUVE', (18, 25, 31), (5, 10, 22))
def _(d):
    y = d.t
    d.forme(d.tra((48, 52), (30, 53), (10, 50), (8, 41), (24, 37), (42, 38), (49, 30), (40, 22), (24, 24), e=10), 0, 1, 4)
    for x0, x1, yy in ((14, 40, 51), (14, 40, 37), (28, 44, 24)):
        d.texte(x0, yy - 1, x1, yy + 3, 3, 2)
    d.forme(d.pol((30, 5), (40, 0), (36, 12)), 1, 2); d.forme(d.pol((9, 6), (3, 0), (14, 4)), 1, 2)
    d.forme(d.pol((5, 14 - y), (14, 4 - y), (30, 4 - y), (38, 14 - y), (34, 22 - y), (8, 20 - y)), 1, 2, 4)
    d.forme(d.pol((8, 22 + y), (34, 23 + y), (28, 31 + y), (12, 30 + y)), 1, 2, 3)
    if not d.dos:
        for x in range(9, 32, 5): d.forme(d.pol((x, 19 - y), (x + 4, 19 - y), (x + 2, 25 - y)), 0, 1, 1, False)
    d.oeil(14, 12 - y, 3, mechant=1); d.oeil(28, 12 - y, 3, mechant=-1)

@concept('SYLLOGIS', (17, 26, 22), (6, 13, 14))
def _(d):
    y = d.t
    d.forme(d.pol((28, 26), (46, 52), (10, 52)), 1, 2, 5)
    d.forme(d.tra((20, 38), (12, 26), e=5)); d.forme(d.tra((36, 38), (44, 26), e=5)); d.forme(d.tra((28, 32), (28, 18), e=5))
    d.forme(d.ell(1, 14 + y, 21, 32 + y), 1, 2, 4); d.forme(d.ell(35, 14 + y, 55, 32 + y), 1, 2, 4); d.forme(d.ell(17, 1 - y, 39, 21 - y), 0, 1, 4)
    d.points(11, 21 + y, 4); d.bouche(11, 26 + y, 3); d.points(45, 21 + y, 4); d.bouche(45, 26 + y, 3)
    d.yeux(28, 10 - y, 5, 3); d.bouche(28, 15 - y, 3)
    if not d.dos:
        for x, yy in ((28, 38), (23, 46), (33, 46)): d.plat(d.rec(x - 1, yy - 1, x, yy), 3)      # donc

@concept('LACUNE', (20, 20, 24), (9, 9, 14))
def _(d):
    y = d.t
    d.forme(d.rond(6, 8, 50, 50, 4), 0, 1, 4); d.texte(10, 13, 47, 48, 4, 1)
    m = d.pol((28, 13 - y), (41, 18), (44, 31), (38, 43), (26, 46 + y), (14, 40), (12, 26), (18, 16)); d.plat(m, 3)
    if not d.dos:
        d.plat(d.ell(19, 23, 25, 29), 0); d.plat(d.ell(31, 23, 37, 29), 0)
        d.plat(d.rec(22 + y, 26, 23 + y, 27), 3); d.plat(d.rec(33 + y, 26, 34 + y, 27), 3); d.tr(0, 24, 37, 28, 35, 32, 37)

# ================= Doctrine : la chouette
@concept('GLOSSOU', (28, 21, 14), (15, 9, 6))
def _(d):
    y = d.t
    d.forme(d.ell(13, 18, 43, 52), 1, 2, 5); d.plat(d.ell(20, 32, 36, 50), 0)
    d.forme(d.pol((12, 28), (4, 40 - 6 * y), (15, 44)), 2, 2); d.forme(d.pol((44, 28), (52, 40 - 6 * y), (41, 44)), 2, 2)
    d.forme(d.pol((13, 10), (22, 14), (34, 14), (43, 10), (43, 30), (13, 30)), 1, 2, 3)
    d.lunettes(28, 22, 7, 6)
    if not d.dos: d.plat(d.pol((26, 27), (30, 27), (28, 32)), 2, 3)
    d.texte(23, 38, 34, 47, 3, 2); d.pied(22, 53, 4, 2); d.pied(34, 53, 4, 2)

@concept('DOCTRIBOU', (27, 20, 13), (13, 6, 9))
def _(d):
    y = d.t
    d.forme(d.pol((10, 24), (0, 44 - 8 * y), (6, 50 - 6 * y), (17, 48)), 2, 2, 4); d.forme(d.pol((46, 24), (55, 44 - 8 * y), (50, 50 - 6 * y), (39, 48)), 2, 2, 4)
    d.forme(d.ell(10, 16, 46, 54), 2, 2, 5)
    if not d.dos: d.forme(d.pol((20, 32), (36, 32), (33, 52), (23, 52)), 0, 1, 3, False); d.para(26, 37, 2)
    d.forme(d.pol((8, 8), (20, 13), (36, 13), (48, 8), (45, 32), (28, 36), (11, 32)), 1, 2, 4)
    d.forme(d.pol((28, 1), (46, 7), (28, 13), (10, 7)), 2, 2, 2, False); d.tr(3, 44, 8, 47, 16); d.plat(d.rec(46, 15, 48, 19), 1, 3)
    d.lunettes(28, 22, 8, 7)
    if not d.dos: d.plat(d.pol((25, 28), (31, 28), (28, 35)), 0, 3)
    d.pied(20, 54, 5, 2); d.pied(36, 54, 5, 2)

# ================= Légendaires
@concept('NEGALEX', (24, 28, 31), (10, 14, 26))
def _(d):
    y = d.t
    for k in (-1, 1):
        for i in range(3):
            d.forme(d.pol((28 + k * 10, 20 + i * 7), (28 + k * 27, 6 + i * 11 - 3 * y), (28 + k * 26, 14 + i * 11 - 3 * y), (28 + k * 10, 28 + i * 6)), 0, 1, 2)
    d.forme(d.pol((28, 14), (40, 26), (36, 50), (28, 55), (20, 50), (16, 26)), 1, 2, 5)
    d.forme(d.ell(17, 3, 39, 25), 0, 1, 4)
    d.yeux(28, 13, 5, 3, mechant=1); d.tr(3, 24, 19, 32, 19) if not d.dos else None
    if not d.dos: d.plat(d.ell(20, 30, 36, 46), 0, 3); d.tr(3, 24, 34, 32, 42, e=3); d.tr(3, 32, 34, 24, 42, e=3)

@concept('CONSTITUOR', (31, 20, 8), (20, 5, 9))
def _(d):
    y = d.t
    for k in range(12):
        a = k * math.pi / 6 + y * .26
        d.forme(d.pol((28 + 16 * math.cos(a - .2), 26 + 16 * math.sin(a - .2)), (28 + 27 * math.cos(a), 26 + 26 * math.sin(a)), (28 + 16 * math.cos(a + .2), 26 + 16 * math.sin(a + .2))), 0, 1, 2, False)
    d.forme(d.ell(9, 7, 47, 45), 1, 2, 6)
    d.forme(d.tra((14, 38), (8, 52), e=6), 1, 2); d.forme(d.tra((42, 38), (48, 52), e=6), 1, 2)
    d.yeux(28, 22, 9, 5, mechant=1); d.oeil(28, 13, 2, mechant=0)
    d.bouche(28, 32, 9, 'dents')
    d.forme(d.rond(18, 41, 38, 54, 2), 0, 1, 3); d.texte(21, 44, 36, 53, 3)

@concept('GRUNDNORM', (29, 29, 31), (16, 18, 28))
def _(d):
    y = d.t
    m = d.pol((28, 54), (6, 16), (50, 16))                       # pyramide renversée
    d.forme(m, 0, 1, 6)
    for yy, w in ((26, 16), (36, 10), (45, 5)): d.tr(2, 28 - w, yy, 28 + w, yy)
    d.forme(d.ell(12, 2 - y, 44, 9 - y) & ~d.ell(15, 4 - y, 41, 7 - y), 0, 1, 1, False)
    if not d.dos:
        e = d.pol((14, 21), (28, 14), (42, 21), (28, 28)); d.plat(e, 0, 3)
        if y: d.tr(3, 14, 21, 42, 21)
        else: d.plat(d.ell(23, 16, 33, 26), 2, 3); d.plat(d.ell(26, 19, 30, 23), 3); d.px(0, (26, 19))
    for i, (x, yy) in enumerate(((4, 34), (50, 38), (9, 46), (46, 50), (2, 24), (54, 26))): d.px(3, (x, yy + (y if i % 2 else -y)), (x + 1, yy + (y if i % 2 else -y)))


ORDRE = ['PYRAMIOU', 'HIERARKE', 'STUFENBAU', 'JUSTIGE', 'EQUITRONC', 'CHENELOUIS', 'DECRETIN', 'ORDONNEAU', 'LEVIATHAN',
         'FAITDIVER', 'FACTUM', 'GLOSSOU', 'DOCTRIBOU', 'ALINEA', 'ARTICLON', 'CODEX', 'ANOMIE', 'COLLECTIF', 'JUGEOT', 'COURSUPREM',
         'SOUPCON', 'DECONSTRUX', 'GUICHETON', 'ADMINOTAUR', 'SCEAULIDE', 'GARDESCEAU', 'OPINIO', 'COUTUMULUS', 'PALIMPSEST', 'TUTU',
         'URGENTIN', 'EXCEPTOR', 'DROIDELOM', 'SERVIPUBLI', 'CAVALIER', 'LOIFLEUVE', 'SYLLOGIS', 'LACUNE', 'NEGALEX', 'CONSTITUOR', 'GRUNDNORM']


def rendu(nom, t=0, dos=False):
    d = D(t, dos); C[nom][0](d); return d.a


def couleurs(nom):
    f = lambda c: tuple(v * 255 // 31 for v in c)
    return [(255, 255, 255), f(C[nom][1]), f(C[nom][2]), (0, 0, 0)]


def rvb(a, nom):
    return Image.fromarray(np.array(couleurs(nom), np.uint8)[a])


def dos(nom):
    a = rendu(nom, 0, True)[:, ::-1]
    ys = np.where((a > 0).any(1))[0]
    y0 = min(max(0, ys[0] - 1), N - 48)
    return a[y0:y0 + 48, 4:52]


def ecrire(racine):
    import os
    for nom in ORDRE:
        p = f'{racine}/gfx/pokemon/pk_{nom.lower()}'; os.makedirs(p, exist_ok=True)
        f = np.vstack([rendu(nom, 0), rendu(nom, 1)])
        _pal(f, nom).save(p + '/front.png'); _pal(dos(nom), nom).save(p + '/back.png')
        open(p + '/anim.asm', 'w').write('\tframe 0, 12\n\tframe 1, 08\n\tframe 0, 10\n\tframe 1, 08\n\tframe 0, 08\n\tendanim\n')
        open(p + '/anim_idle.asm', 'w').write('\tframe 1, 08\n\tframe 0, 05\n\tendanim\n')
        c, s = C[nom][1], C[nom][2]
        open(p + '/shiny.pal', 'w').write(f'\n\tRGB {s[2]:02}, {c[0]:02}, {c[1]:02}\n\tRGB {s[1]:02}, {s[2]:02}, {s[0]:02}\n')


def _pal(a, nom):
    im = Image.fromarray(a, 'P'); im.putpalette(sum((list(c) for c in couleurs(nom)), [])); return im


if __name__ == '__main__':
    col = 9
    W = Image.new('RGB', (col * 58, 5 * 58), (120, 130, 120))
    for i, n in enumerate(ORDRE): W.paste(rvb(rendu(n, 0), n), ((i % col) * 58 + 1, (i // col) * 58 + 1))
    W.resize((W.width * 3, W.height * 3), 0).save('/tmp/cr.png')
    W = Image.new('RGB', (14 * 50, 3 * 50), (120, 130, 120))
    for i, n in enumerate(ORDRE): W.paste(rvb(dos(n), n), ((i % 14) * 50 + 1, (i // 14) * 50 + 1))
    W.resize((W.width * 2, W.height * 2), 0).save('/tmp/crd.png')
