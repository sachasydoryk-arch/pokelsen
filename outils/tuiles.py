"""Tilesets originaux de Pokélsen.

Chaque « cellule » fait 16x16 pixels (4 tuiles) et porte une collision.
Les bâtiments sont des « tampons » de plusieurs cellules.
0 = papier, 1 = clair, 2 = foncé, 3 = encre.
"""
import numpy as np
from PIL import Image

PALS = ['GRAY', 'RED', 'GREEN', 'WATER', 'YELLOW', 'BROWN', 'ROOF']
P = {n: i for i, n in enumerate(PALS)}


class Toile:
    """Surface de dessin en cellules de 16x16."""

    def __init__(self, cw, ch, pal='GRAY', fond=0):
        self.cw, self.ch = cw, ch
        self.px = np.full((ch * 16, cw * 16), fond, np.uint8)
        self.pal = np.full((ch * 2, cw * 2), P[pal], np.uint8)
        self.col = [['WALL'] * cw for _ in range(ch)]

    def rect(self, x, y, w, h, c):
        self.px[max(0, y):y + h, max(0, x):x + w] = c
        return self

    def cadre(self, x, y, w, h, c=3):
        self.rect(x, y, w, 1, c).rect(x, y + h - 1, w, 1, c)
        self.rect(x, y, 1, h, c).rect(x + w - 1, y, 1, h, c)
        return self

    def pt(self, pts, c):
        for x, y in pts:
            if 0 <= y < self.px.shape[0] and 0 <= x < self.px.shape[1]:
                self.px[y, x] = c
        return self

    def art(self, x, y, s, m='.123'):
        """dessin ASCII : ' ' transparent, '.123' couleurs"""
        for j, l in enumerate(s.strip('\n').split('\n')):
            for i, k in enumerate(l):
                if k in m:
                    self.px[y + j, x + i] = m.index(k)
        return self

    def tri(self, cx, y, h, pente, c, bord=3):
        """triangle isocèle de sommet (cx,y)"""
        for j in range(h):
            r = int(j * pente)
            self.rect(cx - r - 1, y + j, 2 * r + 2, 1, c)
            self.pt([(cx - r - 1, y + j), (cx + r, y + j)], bord)
        return self

    def palette(self, x, y, w, h, p):
        """en tuiles de 8x8"""
        self.pal[y:y + h, x:x + w] = P[p]
        return self

    def coll(self, cx, cy, c):
        self.col[cy][cx] = c
        return self

    def tout(self, c):
        self.col = [[c] * self.cw for _ in range(self.ch)]
        return self


def trame(t, x, y, w, h, c, dens=2, dec=0):
    for j in range(h):
        for i in range(w):
            if (i + j * 1 + dec) % dens == 0 and (j % 2 == 0 or dens == 2):
                t.px[y + j, x + i] = c


# ------------------------------------------------------------------ dehors
def sol(var=0):
    t = Toile(1, 1, 'GREEN').tout('FLOOR')
    if var == 0:
        t.pt([(3, 4), (12, 11)], 1)
    elif var == 1:
        t.pt([(3, 4), (4, 3), (11, 12), (12, 11), (13, 12)], 1)
    return t


def herbe():
    t = Toile(1, 1, 'GREEN').tout('TALL_GRASS')
    brin = "   1  1 \n 1 2 12 \n 12 212 \n1212221 \n 222223 \n 232323 \n  3 3   "
    for x, y in ((0, 0), (8, 0), (0, 8), (8, 8)):
        t.art(x, y + 1, brin)
    return t


def fleurs():
    t = Toile(1, 1, 'RED').tout('FLOOR')
    f = " 1 \n121\n 1 \n 3 "
    t.art(2, 1, f).art(10, 9, f)
    t.palette(1, 0, 1, 1, 'GREEN').palette(0, 1, 1, 1, 'GREEN')
    t.pt([(12, 4), (3, 12)], 1)
    return t


def chemin():
    t = Toile(1, 1, 'BROWN').tout('FLOOR')
    t.rect(0, 0, 16, 16, 0)
    s = [(1, 1, 6, 4), (9, 0, 6, 5), (0, 7, 4, 5), (6, 7, 6, 4), (13, 8, 3, 5), (3, 13, 6, 3), (10, 13, 5, 3)]
    for x, y, w, h in s:
        t.rect(x, y, w, h, 1)
        t.pt([(x, y), (x + w - 1, y), (x, y + h - 1), (x + w - 1, y + h - 1)], 0)
    return t


def dalle():
    t = Toile(1, 1, 'GRAY').tout('FLOOR')
    t.rect(0, 7, 16, 1, 1).rect(0, 15, 16, 1, 1).rect(7, 0, 1, 7, 1).rect(15, 8, 1, 7, 1)
    return t


def arbre():
    """chêne de justice, rond"""
    t = Toile(1, 1, 'GREEN')
    t.art(0, 0, """
     333333     
   3322112233   
  322111111223  
 32211211121223 
 32111111211123 
3221121111112223
3221111121112223
3222111111122223
3222212112222233
 33222222222233 
  332222222333  
   3333333333   
     32123      
     32123      
    3321233     
   3 33333 3    """)
    t.palette(0, 1, 2, 1, 'GREEN')
    return t


def sapin():
    t = Toile(1, 1, 'WATER')
    t.art(0, 0, """
       33       
      3113      
      3113      
     311123     
     3 1123     
    31111223    
   3111112223   
   33 1112 33   
    31111223    
   3111112223   
  311111122223  
  33 1111122 33 
   31111122223  
  331111122233  
   3333333333   
      3223      """)
    return t


def eau():
    t = Toile(1, 1, 'WATER', 1).tout('WATER')
    t.art(1, 2, "  222 \n22   2").art(9, 6, "  222 \n22   2").art(2, 11, "  222 \n22   2")
    return t


def rive():
    t = eau()
    t.rect(0, 0, 16, 3, 0).rect(0, 3, 16, 1, 3).rect(0, 4, 16, 1, 0)
    return t


def ponton():
    t = Toile(1, 1, 'BROWN', 1).tout('FLOOR')
    for y in (0, 4, 8, 12):
        t.rect(0, y, 16, 1, 2)
    t.pt([(2, 2), (13, 6), (2, 10), (13, 14)], 3)
    return t


def falaise():
    t = Toile(1, 1, 'GRAY', 1)
    t.rect(0, 0, 16, 1, 3).rect(0, 15, 16, 1, 3)
    t.art(0, 1, """
0000000000000000
1112111111111211
1122111112112211
2221112112221112
1122112211122112
1112211221112211
2112221122111221
1221122112211122
1122112221221112
1112211122112211
2111221112211221
2222222222222222
3232323232323232""", '0123')
    return t


def corniche():
    t = Toile(1, 1, 'BROWN').tout('HOP_DOWN')
    t.rect(0, 5, 16, 1, 3).rect(0, 6, 16, 4, 1).rect(0, 10, 16, 2, 2).rect(0, 12, 16, 1, 3)
    t.pt([(i, 7) for i in range(0, 16, 4)] + [(i + 2, 9) for i in range(0, 16, 4)], 2)
    return t


def barriere():
    t = Toile(1, 1, 'BROWN')
    t.rect(0, 5, 16, 2, 1).rect(0, 4, 16, 1, 3).rect(0, 7, 16, 1, 3).rect(0, 10, 16, 2, 1).rect(0, 9, 16, 1, 3).rect(0, 12, 16, 1, 3)
    for x in (2, 10):
        t.rect(x, 2, 4, 13, 1).cadre(x, 2, 4, 13)
    return t


def panneau():
    t = Toile(1, 1, 'BROWN')
    t.rect(1, 2, 14, 9, 1).cadre(1, 2, 14, 9)
    t.rect(3, 4, 10, 1, 2).rect(3, 6, 8, 1, 2).rect(3, 8, 9, 1, 2)
    t.rect(6, 11, 4, 4, 2).cadre(6, 11, 4, 5)
    return t


def colonne():
    t = Toile(1, 1, 'GRAY')
    t.rect(1, 0, 14, 3, 1).cadre(1, 0, 14, 3).rect(3, 3, 10, 10, 0)
    for x in (3, 6, 9, 12):
        t.rect(x, 3, 1, 10, 2 if x not in (3, 12) else 3)
    t.rect(10, 3, 2, 10, 1).rect(1, 13, 14, 3, 1).cadre(1, 13, 14, 3)
    return t


def statue():
    """balance de la justice sur socle"""
    t = Toile(1, 2, 'GRAY')
    t.art(0, 0, """
       33       
      3113      
  3333333333333 
  3   3113   3  
 3 3  3113  3 3 
 3 3  3113  3 3 
3111333113331113
 333 31113  333 
     31113      
     311123     
    3111123     
    3111123     
    31111223    
   311111223    
   311111223    
   3333333333   
  321111111123  
  321111111123  
  321111111123  
 33333333333333 
 32111111111123 
 32133313331123 
 32111111111123 
 32133331333123 
 32111111111123 
 32111111111123 
33333333333333333
3211111111111123
3222222222222223
3333333333333333""".replace('33333333333333333', '3333333333333333'))
    return t


def fontaine():
    t = Toile(2, 2, 'GRAY')
    t.rect(2, 6, 28, 22, 1).cadre(2, 6, 28, 22).rect(5, 9, 22, 16, 1)
    t.cadre(5, 9, 22, 16)
    t.palette(1, 1, 2, 2, 'WATER')
    t.rect(8, 9, 16, 1, 3)
    t.rect(8, 10, 16, 14, 1)
    t.art(10, 11, "  22   22 \n 2  2 2  2\n   0 0 0  \n 2  000  2\n  0 0 0 0 \n22  000  2\n  0  0  0 \n 2 22 22  ")
    return t


def tombe():
    t = Toile(1, 1, 'GRAY')
    t.art(2, 1, """
   333333   
  31111113  
 3111111123 
 3112222123 
 3111111123 
 3122222123 
 3111111123 
 3112221123 
 3111111123 
 3111111123 
 3111111223 
333333333333
322222222223
333333333333""")
    return t


def _porte(t, x, y, h=14, w=12):
    """porte 12 px centrée dans la cellule x (px)"""
    t.rect(x + 2, y, w, h, 2).cadre(x + 2, y, w, h)
    t.rect(x + 4, y + 2, w - 4, h - 3, 3)
    t.rect(x + 5, y + 3, w - 6, h - 4, 2)
    t.pt([(x + w - 1, y + h // 2 + 1)], 0)


def _fenetre(t, x, y, w=10, h=9):
    t.rect(x, y, w, h, 1).cadre(x, y, w, h)
    t.rect(x + w // 2 - 1, y, 1, h, 3).rect(x + 1, y + h // 2, w - 2, 1, 3)


def _toit(t, w, h, motif='tuile'):
    """toit de w tuiles sur h rangées, motif répété à la tuile"""
    for x in range(0, w * 8, 8):
        for y in range(0, h * 8, 8):
            t.rect(x, y, 8, 8, 1).rect(x, y + 7, 8, 1, 2).rect(x, y + 3, 8, 1, 2)
            t.rect(x + 1, y, 1, 4, 2).rect(x + 5, y + 4, 1, 4, 2)
    t.rect(0, 0, w * 8, 2, 3).rect(0, h * 8 - 2, w * 8, 2, 3).rect(0, 0, 1, h * 8, 3).rect(w * 8 - 1, 0, 1, h * 8, 3)


def _facade(t, y0, w, h):
    t.rect(0, y0, w * 8, h * 8, 0).rect(1, y0, 1, h * 8, 3).rect(w * 8 - 2, y0, 1, h * 8, 3)
    t.rect(1, y0 + h * 8 - 3, w * 8 - 2, 2, 1).rect(1, y0 + h * 8 - 1, w * 8 - 2, 1, 3)


def _fen8(t, tx, ty):
    """fenêtre 16x8 alignée sur les tuiles"""
    t.rect(tx * 8 + 1, ty * 8, 14, 8, 1).cadre(tx * 8 + 1, ty * 8, 14, 8).rect(tx * 8 + 7, ty * 8, 2, 8, 3)


def maison():
    """4x3, porte en (1,2)"""
    t = Toile(4, 3, 'ROOF')
    _toit(t, 8, 3)
    t.palette(0, 3, 8, 3, 'BROWN')
    _facade(t, 24, 8, 3)
    _fen8(t, 4, 4); _fen8(t, 6, 4)
    t.px[32:40, 48:64] = t.px[32:40, 32:48]
    t.rect(62, 32, 1, 8, 3).rect(63, 32, 1, 8, 0)
    _porte(t, 16, 34)
    return t.coll(1, 2, 'DOOR')


def bibliotheque():
    """4x3, enseigne en livre ouvert ; porte en (1,2)"""
    t = Toile(4, 3, 'RED')
    _toit(t, 8, 3)
    t.rect(16, 4, 32, 15, 0).cadre(16, 4, 32, 15).rect(31, 4, 2, 16, 3)
    for y in (7, 10, 13):
        t.rect(19, y, 10, 1, 3).rect(35, y, 10, 1, 3)
    t.palette(0, 3, 8, 3, 'BROWN')
    _facade(t, 24, 8, 3)
    _fen8(t, 4, 4); _fen8(t, 6, 4)
    t.rect(62, 32, 1, 8, 3).rect(63, 32, 1, 8, 0)
    _porte(t, 16, 34)
    return t.coll(1, 2, 'DOOR')


def librairie():
    """4x3, vitrine de livres ; porte en (1,2)"""
    t = Toile(4, 3, 'WATER')
    _toit(t, 8, 3)
    for x in range(0, 64, 8):
        t.rect(x, 14, 4, 9, 0).rect(x + 4, 14, 4, 9, 2)
    t.rect(0, 13, 64, 1, 3).rect(0, 23, 64, 1, 3).rect(0, 2, 1, 22, 3).rect(63, 2, 1, 22, 3)
    t.palette(0, 3, 8, 3, 'BROWN')
    _facade(t, 24, 8, 3)
    for x in range(32, 56, 8):
        t.rect(x, 30, 8, 1, 3).rect(x, 31, 8, 9, 2)
        t.rect(x, 33, 2, 7, 1).rect(x + 2, 32, 1, 8, 3).rect(x + 3, 34, 2, 6, 0).rect(x + 5, 33, 1, 7, 3).rect(x + 6, 35, 2, 5, 1)
        t.rect(x, 40, 8, 1, 3)
    _porte(t, 16, 34)
    return t.coll(1, 2, 'DOOR')


def temple(pal='GRAY'):
    """chaire : temple à fronton, 6x4, porte en (2,3)"""
    t = Toile(6, 4, pal)
    for j in range(24):
        r = (j + 1) * 2
        t.rect(48 - r, j, 2 * r, 1, 1)
        t.rect(48 - r, j, 4, 1, 3).rect(48 + r - 4, j, 4, 1, 3)
    t.rect(40, 8, 16, 14, 0).cadre(40, 8, 16, 14)
    t.art(45, 10, " 3333 \n3     \n 333  \n3   3 \n3   3 \n 333  \n    3 \n    3 \n3333  ")
    t.rect(0, 24, 96, 8, 1).rect(0, 24, 96, 1, 3).rect(0, 31, 96, 1, 3).rect(0, 24, 1, 8, 3).rect(95, 24, 1, 8, 3)
    for x in range(2, 96, 8):
        t.rect(x, 26, 4, 3, 2)
    for x in range(0, 96, 16):            # colonnes de 16 px
        t.rect(x, 32, 16, 24, 2)
        t.rect(x + 2, 32, 12, 24, 0).rect(x + 2, 32, 1, 24, 3).rect(x + 13, 32, 1, 24, 3)
        t.rect(x + 5, 34, 1, 22, 2).rect(x + 9, 34, 1, 22, 2).rect(x + 11, 34, 2, 22, 1)
        t.rect(x + 1, 32, 14, 3, 1).cadre(x + 1, 32, 14, 3)
    t.rect(0, 56, 96, 8, 1).rect(0, 56, 96, 1, 3).rect(0, 59, 96, 1, 3).rect(0, 63, 96, 1, 3)
    t.rect(32, 40, 16, 24, 2).cadre(32, 40, 16, 24).rect(34, 42, 12, 22, 3).rect(36, 44, 8, 20, 2)
    t.pt([(42, 54)], 0)
    return t.coll(2, 3, 'DOOR')


def faculte():
    """6x4, porte en (2,3)"""
    t = Toile(6, 4, 'RED')
    _toit(t, 12, 4)
    t.palette(5, 0, 2, 3, 'YELLOW')
    t.rect(40, 0, 16, 24, 1).cadre(40, 0, 16, 24)
    t.art(44, 5, "  3333  \n 300003 \n30003003\n30003003\n30033003\n30000003\n 300003 \n  3333  ", '0123')
    t.palette(0, 4, 12, 4, 'BROWN')
    _facade(t, 32, 12, 4)
    for tx in (1, 7, 9):
        _fen8(t, tx, 5)
    t.rect(32, 42, 16, 22, 2).cadre(32, 42, 16, 22).rect(34, 44, 12, 20, 3).rect(36, 46, 8, 18, 2)
    t.pt([(42, 54)], 0)
    return t.coll(2, 3, 'DOOR')


def pyramide():
    """la Grande Pyramide normative, 10x5, porte en (4,4) et (5,4)"""
    t = Toile(10, 5, 'YELLOW')
    for j in range(80):
        r = j + 1
        t.rect(80 - r, j, r, 1, 1).rect(80, j, r, 1, 2)
        for x in range(80 - r, 80 + r):      # assises de pierre, motif de 16
            if j % 16 == 15:
                t.px[j, x] = 3
            elif j % 16 == 0:
                t.px[j, x] = 0 if x < 80 else 1
            elif (x + (8 if (j // 16) % 2 else 0)) % 16 == 0 and False:
                t.px[j, x] = 3
        t.rect(80 - r, j, 2, 1, 3).rect(80 + r - 2, j, 2, 1, 3)
    t.rect(76, 8, 8, 6, 0).cadre(76, 8, 8, 6).rect(79, 9, 2, 4, 3)
    t.rect(64, 58, 32, 22, 3).rect(66, 60, 28, 20, 2).rect(68, 62, 24, 18, 3)
    return t.coll(4, 4, 'DOOR').coll(5, 4, 'DOOR')


def grotte():
    """entrée de caverne 2x2, porte en (0,1)"""
    t = Toile(2, 2, 'GRAY', 1)
    f = falaise().px
    t.px[:16, :16] = f; t.px[:16, 16:] = f; t.px[16:, :16] = f; t.px[16:, 16:] = f
    t.rect(2, 14, 14, 18, 3).rect(1, 17, 1, 15, 3)
    t.rect(4, 12, 10, 2, 3)
    return t.coll(0, 1, 'CAVE')


def kiosque():
    """arrêt du tram du service public, 2x2"""
    t = Toile(2, 2, 'RED')
    t.rect(0, 1, 32, 8, 2).cadre(0, 1, 32, 8)
    t.art(4, 3, "000 00  00 0 0\n 0  0 0 00 000\n 0  00  00 0 0\n 0  0 0 00 0 0", '0123')
    t.rect(2, 9, 2, 22, 3).rect(28, 9, 2, 22, 3).rect(4, 9, 24, 12, 1)
    t.rect(5, 21, 22, 3, 2).cadre(5, 21, 22, 4).rect(7, 25, 2, 6, 3).rect(23, 25, 2, 6, 3)
    return t


def neige():
    t = Toile(1, 1, 'WATER').tout('FLOOR')
    t.pt([(4, 3), (11, 7), (6, 12), (13, 13)], 1)
    return t


DEHORS = {
    '.': sol(0), ',': sol(1), '"': herbe(), '*': fleurs(), 'c': chemin(), 'd': dalle(),
    'T': arbre(), 'S': sapin(), '~': eau(), '-': rive(), '=': ponton(), '#': falaise(),
    'v': corniche(), 'f': barriere(), 'p': panneau(), 'I': colonne(), 't': tombe(), 'n': neige(),
}
TAMPONS_DEHORS = {
    'maison': maison(), 'bu': bibliotheque(), 'librairie': librairie(), 'chaire': temple(),
    'fac': faculte(), 'pyramide': pyramide(), 'grotte': grotte(), 'statue': statue(),
    'fontaine': fontaine(),
}


# --------------------------------------------------------------- intérieur
def parquet():
    t = Toile(1, 1, 'BROWN').tout('FLOOR')
    for y in (3, 7, 11, 15):
        t.rect(0, y, 16, 1, 1)
    t.rect(5, 0, 1, 3, 1).rect(12, 4, 1, 3, 1).rect(3, 8, 1, 3, 1).rect(10, 12, 1, 3, 1)
    return t


def carrelage():
    t = Toile(1, 1, 'GRAY').tout('FLOOR')
    t.rect(0, 0, 8, 8, 1).rect(8, 8, 8, 8, 1)
    return t


def tapis():
    t = Toile(1, 1, 'RED', 1).tout('FLOOR')
    t.pt([(3, 3), (11, 3), (7, 7), (15, 7), (3, 11), (11, 11), (7, 15), (15, 15)], 2)
    return t


def mur():
    t = Toile(1, 1, 'GRAY', 0)
    t.rect(0, 0, 16, 1, 3).rect(0, 9, 16, 1, 3).rect(0, 10, 16, 5, 1).rect(0, 15, 16, 1, 3)
    for x in (3, 11):
        t.rect(x, 11, 1, 3, 2)
    t.pt([(4, 4), (12, 4)], 1)
    return t


def noir():
    t = Toile(1, 1, 'GRAY', 3)
    return t


def rayonnage():
    t = Toile(1, 1, 'BROWN', 1)
    t.cadre(0, 0, 16, 16)
    for y in (1, 8):
        t.rect(1, y, 14, 6, 2)
        k = 0
        for x in range(1, 15, 2):
            h = [5, 6, 4, 6, 5, 6, 4][k % 7]
            t.rect(x, y + 6 - h, 2, h, [0, 1, 3, 0, 1, 2, 0][(k + y) % 7])
            t.rect(x + 1, y + 6 - h, 1, h, 3)
            k += 1
        t.rect(0, y + 6, 16, 1, 3)
    return t.coll(0, 0, 'BOOKSHELF')


def fenetre_int():
    t = mur()
    t.palette(0, 0, 2, 1, 'WATER')
    t.rect(2, 1, 12, 7, 1).cadre(2, 1, 12, 7).rect(7, 1, 1, 7, 3)
    t.pt([(4, 3), (5, 2), (10, 4), (11, 3)], 0)
    return t


def tableau_noir():
    """2x1"""
    t = Toile(2, 1, 'GREEN')
    t.px[:, :16] = mur().px; t.px[:, 16:] = mur().px
    t.palette(0, 1, 4, 1, 'GRAY')
    t.rect(1, 1, 30, 7, 2).cadre(1, 1, 30, 8)
    t.art(4, 3, "0 00  0   00 0 0 0  000\n00 0 00 0  0 000 00  0 \n0  00  00  00 0  00 0  ", '0123')
    return t


def table():
    t = Toile(1, 1, 'BROWN', 1)
    t.cadre(0, 1, 16, 13).rect(1, 11, 14, 2, 2).rect(1, 10, 14, 1, 3).rect(1, 13, 2, 3, 3).rect(13, 13, 2, 3, 3)
    t.rect(4, 4, 7, 5, 0).cadre(4, 4, 7, 5).rect(6, 6, 3, 1, 2)
    return t


def bureau():
    t = Toile(1, 1, 'BROWN', 1)
    t.rect(0, 0, 16, 1, 3).rect(0, 8, 16, 1, 3).rect(0, 9, 16, 6, 2).rect(0, 15, 16, 1, 3)
    t.pt([(4, 11), (12, 11)], 3)
    return t.coll(0, 0, 'COUNTER')


def chaise():
    t = Toile(1, 1, 'BROWN').tout('FLOOR')
    t.px[:] = parquet().px
    t.art(3, 2, "3333333333\n3111111113\n3122222213\n3111111113\n3333333333\n 3222222 3\n 3333333 3\n 3 3  3 3 "[:0] or "3333333333\n3111111113\n3122222213\n3111111113\n3222222223\n3333333333\n3 3    3 3\n3 3    3 3")
    return t


def paillasson():
    t = Toile(1, 1, 'RED', 2).tout('WARP_CARPET_DOWN')
    t.cadre(0, 1, 16, 14).rect(2, 3, 12, 10, 1)
    t.art(4, 4, "   33   \n   33   \n   33   \n 333333 \n  3333  \n   33   ")
    return t


def escalier(monte=True):
    t = Toile(1, 1, 'GRAY', 1).tout('STAIRCASE')
    t.cadre(0, 0, 16, 16)
    for k in range(4):
        x = 1 + k * 4
        if monte:
            t.rect(x, 1, 4, 14, [2, 1, 1, 0][k]).rect(x, 1, 1, 14, 3)
        else:
            t.rect(x, 1, 4, 14, [0, 1, 2, 3][k]).rect(x, 1, 1, 14, 3)
    return t


def plante():
    t = Toile(1, 1, 'GREEN')
    t.px[:] = 0
    t.art(1, 0, """
   33 33 33   
  3123123123  
 312212213223 
3123122123123 
 32123122123  
 312312213223 
3123 32 31223 
 33  32  333  
   333333333  
   322222223  
    3111123   
    3111123   
    3111123   
    3333333   """)
    t.palette(0, 1, 2, 1, 'BROWN')
    return t


def ordinateur():
    t = Toile(1, 1, 'GRAY', 1)
    t.cadre(1, 0, 14, 10).rect(3, 2, 10, 6, 3).rect(4, 3, 6, 1, 1).rect(4, 5, 4, 1, 1)
    t.rect(0, 10, 16, 5, 2).cadre(0, 10, 16, 6).rect(3, 12, 10, 1, 1)
    return t.coll(0, 0, 'PC')


def machine():
    """machine de reliure (soins), 2x1"""
    t = Toile(2, 1, 'YELLOW', 1)
    t.cadre(0, 0, 32, 16).rect(2, 2, 28, 7, 2).cadre(2, 2, 28, 7)
    for i in range(3):
        for j in range(2):
            t.rect(6 + i * 8, 3 + j * 3, 5, 2, 0)
    t.rect(2, 11, 28, 1, 3).pt([(5, 13), (9, 13), (13, 13)], 3)
    return t


def gradin():
    """banc d'amphithéâtre"""
    t = Toile(1, 1, 'BROWN', 1)
    t.rect(0, 2, 16, 1, 3).rect(0, 3, 16, 4, 1).rect(0, 7, 16, 1, 3).rect(0, 8, 16, 6, 2).rect(0, 14, 16, 1, 3)
    t.rect(0, 0, 16, 2, 0).rect(0, 15, 16, 1, 0)
    t.rect(4, 4, 6, 2, 0)
    return t


def guichet():
    t = Toile(1, 1, 'GRAY', 1)
    t.rect(0, 0, 16, 1, 3).rect(1, 1, 14, 6, 0)
    for x in range(2, 15, 3):
        t.rect(x, 1, 1, 6, 3)
    t.rect(0, 7, 16, 2, 3).rect(0, 9, 16, 6, 2).rect(0, 15, 16, 1, 3).rect(5, 5, 6, 3, 3).rect(6, 5, 4, 2, 0)
    return t.coll(0, 0, 'COUNTER')


def caisse():
    t = Toile(1, 1, 'BROWN', 1)
    t.cadre(0, 0, 16, 16).cadre(2, 2, 12, 12, 2)
    for i in range(3, 13):
        t.pt([(i, i), (15 - i, i)], 2)
    return t


def lit():
    """1x2"""
    t = Toile(1, 2, 'RED', 1)
    t.cadre(1, 0, 14, 31).rect(2, 1, 12, 8, 0).cadre(3, 2, 10, 6).rect(2, 10, 12, 1, 3).rect(2, 11, 12, 18, 1)
    for y in range(13, 28, 4):
        t.rect(2, y, 12, 1, 2)
    t.rect(2, 28, 12, 2, 2)
    return t


def buste():
    t = Toile(1, 1, 'GRAY')
    t.art(2, 0, """
    3333    
   311123   
   312123   
   311113   
    3112 3  
   3311133  
  311111123 
  3111111223
  3333333333
   3111123  
   3133123  
   3111123  
   3133123  
   3111123  
  333333333 
  322222223 """)
    return t


def etagere_livres():
    t = rayonnage()
    t.pal[:] = P['WATER']
    return t.coll(0, 0, 'BOOKSHELF')


def piano():
    """cage d'ascenseur / rideau"""
    t = Toile(1, 1, 'RED', 2)
    for x in range(0, 16, 4):
        t.rect(x, 0, 1, 14, 3).rect(x + 1, 0, 1, 14, 1)
    t.rect(0, 14, 16, 2, 3)
    return t


def porte_int():
    t = Toile(1, 1, 'BROWN', 1).tout('WALL')
    t.px[:] = mur().px
    _porte(t, 0, 1, 14)
    return t


INTERIEUR = {
    '.': parquet(), ':': carrelage(), 'r': tapis(), 'M': mur(), ' ': noir(), 'B': rayonnage(), 'b': etagere_livres(),
    'F': fenetre_int(), 'o': table(), 'C': bureau(), 'h': chaise(), 'x': paillasson(), '<': escalier(True), '>': escalier(False),
    'P': plante(), 'O': ordinateur(), 'g': gradin(), 'G': guichet(), 'K': caisse(), 'S': buste(), 'R': piano(), 'D': porte_int(),
    'I': colonne(),
}
TAMPONS_INTERIEUR = {'tableau': tableau_noir(), 'machine': machine(), 'lit': lit()}


# ---------------------------------------------------- caverne et pyramide
def sol_pyr():
    t = Toile(1, 1, 'YELLOW').tout('FLOOR')
    t.rect(0, 15, 16, 1, 1).rect(15, 0, 1, 16, 1)
    t.pt([(2, 2), (12, 5), (5, 11)], 1)
    return t


def sol_glyphe():
    t = sol_pyr()
    t.art(5, 3, " 111 \n1    \n 11  \n1  1 \n1  1 \n 11  \n   1 \n111  ")
    return t


def mur_pyr():
    t = Toile(1, 1, 'YELLOW', 1)
    t.rect(0, 0, 16, 1, 3).rect(0, 7, 16, 1, 2).rect(0, 15, 16, 1, 3).rect(4, 1, 1, 6, 2).rect(12, 8, 1, 7, 2)
    t.rect(0, 1, 16, 1, 0).rect(0, 13, 16, 2, 2)
    return t


def mur_gravé():
    t = mur_pyr()
    t.rect(3, 2, 10, 11, 0).cadre(3, 2, 10, 11)
    t.art(5, 4, "333 3 \n3  3 3\n33 3 3\n  3 3 \n33  3 \n 3 333\n3   3 ")
    return t


def sol_grotte():
    t = Toile(1, 1, 'GRAY').tout('CAVE_74' if False else 'FLOOR')
    t.pt([(3, 3), (4, 3), (10, 6), (6, 12), (13, 11), (14, 11)], 1)
    return t


def gravier():
    """terrain à rencontres dans la caverne : tout le sol en caverne en donne déjà"""
    t = Toile(1, 1, 'BROWN').tout('FLOOR')
    t.pt([(2, 2), (3, 2), (8, 4), (12, 3), (5, 8), (10, 9), (11, 9), (2, 12), (7, 13), (14, 13)], 1)
    t.pt([(3, 3), (9, 5), (6, 9), (11, 10), (8, 14)], 2)
    return t


def rocher():
    t = Toile(1, 1, 'GRAY')
    t.art(0, 1, """
    33333333    
   3111111223   
  311111111223  
 31111211112223 
 31112111112223 
3111211111122223
3111111121122223
3211111211222223
3221112112222233
3222222222222233
 32222222222233 
 33222222222333 
  333333333333  """)
    return t


def abime():
    t = Toile(1, 1, 'GRAY', 3)
    t.pt([(4, 4), (11, 10)], 2)
    return t


def trone():
    """1x2"""
    t = Toile(1, 2, 'YELLOW')
    t.art(1, 0, """
33    33    33
313  3113  313
31133111133113
32111111111123
32111133111123
32113111131123
32113111131123
32111311311123
32111133111123
32111111111123
32222222222223
32222222222223
33222222222233
31322222222313
31333333333313
31311111111313
31311111111313
31311111111313
31322222222313
31333333333313
31312222221313
31312222221313
33312222221333
  333333333333""")
    return t


def flamme():
    t = Toile(1, 1, 'RED')
    t.art(3, 0, """
    33    
   3113   
   3113   
  311213  
 31121113 
 31222113 
 31222213 
  322223  
 33333333 
 32222223 
  322223  
   3223   
   3223   
  322223  
 33333333 """)
    return t


PYRAMIDE = {
    '.': sol_pyr(), '§': sol_glyphe(), 'M': mur_pyr(), 'G': mur_gravé(), ' ': noir(), 'g': sol_grotte(), 'k': gravier(),
    '#': falaise(), 'R': rocher(), 'a': abime(), 'I': colonne(), 'F': flamme(), '<': escalier(True), '>': escalier(False),
    'x': paillasson(), '=': ponton(), '~': eau(), 'S': buste(), 'r': tapis(),
}
TAMPONS_PYRAMIDE = {'trone': trone(), 'statue': statue()}

JEUX = {
    'pk_dehors': (DEHORS, TAMPONS_DEHORS),
    'pk_dehors2': (DEHORS, TAMPONS_DEHORS),     # mêmes tuiles, autres blocs (limite de 256)
    'pk_interieur': (INTERIEUR, TAMPONS_INTERIEUR),
    'pk_pyramide': (PYRAMIDE, TAMPONS_PYRAMIDE),
}


VERBEUX = __name__ == '__main__'


class Jeu:
    """Compile un tileset : tuiles uniques, blocs 32x32 créés à la demande."""

    def __init__(self, nom):
        self.nom = nom
        cells, tamp = JEUX[nom]
        self.tuiles = {}          # (octets, pal) -> index
        self.liste = []
        self.cellules = {}        # clé -> (4 tuiles, collision)
        for k, t in cells.items():
            self._ajoute(k, t, 0, 0)
        for k, t in tamp.items():
            if VERBEUX:
                print('  ', k, len(self.liste))
            for y in range(t.ch):
                for x in range(t.cw):
                    self._ajoute((k, x, y), t, x, y)
        if VERBEUX:
            print(nom, len(self.liste))
        assert len(self.liste) <= 192, (nom, len(self.liste))
        self.blocs = {}
        self.bl = []

    def _ajoute(self, k, t, cx, cy):
        ids = []
        for j in range(2):
            for i in range(2):
                a = t.px[cy * 16 + j * 8:cy * 16 + j * 8 + 8, cx * 16 + i * 8:cx * 16 + i * 8 + 8]
                p = int(t.pal[cy * 2 + j, cx * 2 + i])
                key = (a.tobytes(), p)
                if key not in self.tuiles:
                    self.tuiles[key] = len(self.liste)
                    self.liste.append((a.copy(), p))
                n = self.tuiles[key]
                ids.append(n if n < 96 else n + 32)
        self.cellules[k] = (ids, t.col[cy][cx])

    def bloc(self, cs):
        """cs = 4 clés (hg, hd, bg, bd)"""
        cs = tuple(cs)
        if cs not in self.blocs:
            self.blocs[cs] = len(self.bl)
            self.bl.append(cs)
            pass
        return self.blocs[cs]

    def ecrire(self, racine):
        im = np.zeros((96, 128), np.uint8)
        for n, (a, p) in enumerate(self.liste):
            y, x = divmod(n, 16)
            im[y * 8:y * 8 + 8, x * 8:x * 8 + 8] = a
        lut = np.array([255, 170, 85, 0], np.uint8)
        Image.fromarray(lut[im], 'L').save(f'{racine}/gfx/tilesets/{self.nom}.png')
        assert len(self.bl) <= 256, (self.nom, len(self.bl))
        meta, coll = bytearray(), []
        for cs in self.bl:
            t = [self.cellules[c] for c in cs]
            for r in range(4):
                for c in range(4):
                    q = (r // 2) * 2 + c // 2
                    meta.append(t[q][0][(r % 2) * 2 + c % 2])
            coll.append('\ttilecoll ' + ', '.join(c[1] for c in t))
        open(f'{racine}/data/tilesets/{self.nom}_metatiles.bin', 'wb').write(meta)
        open(f'{racine}/data/tilesets/{self.nom}_collision.asm', 'w').write('\n'.join(coll) + '\n')
        out = []
        for ban in (0, 1):
            ps = [p for a, p in self.liste][ban * 96:ban * 96 + 96]
            ps += [0] * (96 - len(ps))
            for i in range(0, 96, 8):
                out.append(f'\ttilepal {ban}, ' + ', '.join(PALS[p] for p in ps[i:i + 8]))
            if ban == 0:
                out.append('\nrept 16\n\tdb $ff\nendr\n')
        open(f'{racine}/gfx/tilesets/{self.nom}_palette_map.asm', 'w').write('\n'.join(out) + '\n')


# ---- aperçu
APERCU = {
    'GRAY': [(247, 239, 214), (184, 178, 168), (112, 108, 112), (33, 30, 48)], 'RED': [(247, 239, 214), (222, 128, 104), (160, 52, 52), (33, 30, 48)],
    'GREEN': [(247, 239, 214), (150, 186, 92), (66, 116, 62), (33, 30, 48)], 'WATER': [(247, 239, 214), (122, 168, 214), (58, 92, 164), (33, 30, 48)],
    'YELLOW': [(247, 239, 214), (232, 194, 92), (178, 124, 44), (33, 30, 48)], 'BROWN': [(247, 239, 214), (206, 158, 104), (134, 84, 50), (33, 30, 48)],
    'ROOF': [(247, 239, 214), (140, 150, 200), (80, 82, 150), (33, 30, 48)]}


def apercu(nom, f):
    cells, tamp = JEUX[nom]
    im = Image.new('RGB', (330, 420), (90, 90, 90))

    def rend(t):
        a = np.zeros(t.px.shape + (3,), np.uint8)
        for y in range(t.px.shape[0]):
            for x in range(t.px.shape[1]):
                a[y, x] = APERCU[PALS[t.pal[y // 8, x // 8]]][t.px[y, x]]
        return Image.fromarray(a)
    x = y = 2; h = 0
    for t in list(cells.values()) + list(tamp.values()):
        i = rend(t)
        if x + i.width > 328:
            x = 2; y += h + 2; h = 0
        im.paste(i, (x, y)); x += i.width + 2; h = max(h, i.height)
    im.crop((0, 0, 330, y + h + 2)).resize((990, 3 * (y + h + 2)), 0).save(f)


if __name__ == '__main__':
    for n in JEUX:
        j = Jeu(n); print(n, len(j.liste), 'tuiles')
        apercu(n, f'/tmp/{n}.png')
