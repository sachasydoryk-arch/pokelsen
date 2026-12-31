"""Petits graphismes d'interface redessinés : héros de dos, carte, sac, codes, étiquettes françaises."""
import numpy as np
from PIL import Image
import juristes
from creatures import D

LUT = np.array([255, 170, 85, 0], np.uint8)
P3 = {'A': '.#.#.####.##.#', 'O': '####.##.##.####'}
F = {  # petites capitales 4x5
 'O': '.##.|#..#|#..#|#..#|.##.', 'B': '###.|#..#|###.|#..#|###.', 'J': '..##|...#|...#|#..#|.##.', 'E': '####|#...|###.|#...|####', 'T': '###.|.#..|.#..|.#..|.#..', 'S': '.###|#...|.##.|...#|###.',
 'C': '.###|#...|#...|#...|.###', 'L': '#...|#...|#...|#...|####', 'F': '####|#...|###.|#...|#...', 'D': '###.|#..#|#..#|#..#|###.', 'H': '#..#|#..#|####|#..#|#..#', 'È': '.#..|####|###.|#...|####', 'P': '###.|#..#|###.|#...|#...', 'U': '#..#|#..#|#..#|#..#|.##.', 'R': '###.|#..#|###.|#.#.|#..#', 'I': '#...|#...|#...|#...|#...',
}


def ecris(a, x, y, t, c):
    for k in t:
        if k == ' ': x += 3; continue
        g = F[k].split('|')
        for j, l in enumerate(g):
            for i, q in enumerate(l):
                if q == '#': a[y + j, x + i] = c
        x += (2 if k == 'I' else 4 if k == 'T' else 5)
    return x


def dos_heros():
    d = D(0, True)
    d.forme(d.pol((14, 30), (42, 30), (53, 40), (55, 55), (0, 55), (2, 40)), 2, 2, 5)
    d.forme(d.rec(23, 24, 33, 33), 0, 1, 2, False)
    d.forme(d.pol((15, 16), (17, 7), (24, 2), (33, 1), (40, 6), (42, 16), (38, 26), (28, 29), (18, 26)), 2, 2, 5)
    d.tr(1, 22, 8, 19, 18); d.tr(1, 28, 5, 28, 20); d.tr(1, 34, 7, 37, 17)
    d.forme(d.pol((18, 31), (38, 31), (33, 38), (23, 38)), 0, 1, 2, False)      # épitoge
    d.tr(3, 13, 42, 10, 55); d.tr(3, 43, 42, 46, 55)
    return d.a[8 - 7:49, 4:52]


def tout(racine):
    g = racine + '/gfx/'
    save = lambda a, p: Image.fromarray(LUT[a], 'L').save(g + p)
    h = juristes.rendu('heros')
    for q in ('chris', 'kris'):
        save(h, f'player/{q}.png'); save(dos_heros(), f'player/{q}_back.png'); save(h[:, 8:48], f'trainer_card/{q}_card.png')
    # réduction du héros avant l'entrée en scène
    for n, s in (('shrink1', 36), ('shrink2', 20)):
        a = np.zeros((56, 56), np.uint8); r = h[np.arange(s) * 56 // s][:, np.arange(s) * 56 // s]; a[52 - s:52, 28 - s // 2:28 - s // 2 + s] = r; save(a, f'new_game/{n}.png')
    # sac : un cartable, poche ouverte en surbrillance
    a = np.zeros((96, 40), np.uint8)
    for k in range(4):
        d = D(0); d.forme(d.rond(8, 1, 30, 9, 3), 0, 1, 1, False); d.plat(d.rec(13, 4, 25, 8), 0, 3)
        d.forme(d.rond(3, 6, 36, 22, 2), 1, 2, 2)
        d.plat(d.rec(4, 7, 35, 13), 2, 3); d.plat(d.rec(10, 11, 13, 16), 0, 3); d.plat(d.rec(26, 11, 29, 16), 0, 3)
        z = [(4, 7, 35, 13), (4, 14, 12, 21), (27, 14, 35, 21), (14, 15, 25, 21)][k]; d.plat(d.rec(*z), 3)
        d.para(18, 11, 0) if k == 0 and False else None
        a[k * 24:k * 24 + 24] = d.a[:24, :40]
    for p in ('pack.png', 'pack_f.png'): save(a, 'pack/' + p)
    im = np.array(Image.open(g + 'pack/pack_menu.png').convert('L')); clair, fonce = 255, 0
    def etiq(x0, y0, x1, y1, t, x, y): im[y0:y1, x0:x1] = fonce; ecris(im, x, y, t, clair)
    etiq(54, 0, 84, 8, 'OBJETS', 55, 2); etiq(90, 0, 126, 8, 'CLEFS', 95, 2); etiq(2, 8, 36, 14, 'THÈSES', 5, 8); etiq(44, 8, 76, 14, 'CODES', 50, 9)
    etiq(82, 17, 112, 24, 'POCHE', 83, 18); etiq(39, 25, 64, 31, 'TRIER', 40, 25)
    Image.fromarray(im).save(g + 'pack/pack_menu.png')
    # STATUS -> STATUT
    im = np.array(Image.open(g + 'trainer_card/card_status.png').convert('L')); im[2:8, 32:38] = 255; im[3, 32:37] = 0; im[3:8, 34] = 0
    Image.fromarray(im).save(g + 'trainer_card/card_status.png')
    # le CODE lancé au combat : livre vu de face, symétrique comme l'original
    b = np.zeros((56, 16), np.uint8)
    demi = ["........", "...33333", "..322222", "..321111", "..321333", "..321311", "..321333", "..321111", "..321333", "..321131", "..321333", "..321111", "..322222", "..300000", "...33333", "........"]
    G = np.array([['.123'.index(c) if c in '.123' else 0 for c in l] for l in demi], np.uint8); b[0:16, :8] = G; b[0:16, 8:] = G[:, ::-1]
    # incliné (non symétrique) : mêmes tuiles uniques que l'original
    inc = ["......33........", "....33223.......", "...32222333.....", "..322112222333..", ".32211112222223.", ".3211331112222.3".replace('.3', '23'), "3221133331112223", "3221113333311223", ".322111133331123", ".322111111111223", "..32211111112223", "..32221111122203", "...3222111222003", "...3300332220033", "......330000333.", "........33333..."]
    b[16:32] = np.array([['.0123'.index(c) - 1 if c != '.' else 0 for c in l.ljust(16, '.')[:16]] for l in inc], np.uint8)
    ouv = ["........", ".3333333", "32222222", "32000000", "32033330", "32000000", "32033330", "32000000", "32033330", "32000000", "32033330", "32000000", "32222222", ".3333333", "........", "........"]
    O = np.array([['0123'.index(c) if c in '0123' else 0 for c in l] for l in ouv], np.uint8); b[32:48, :8] = O; b[32:48, 8:] = O[:, ::-1]
    c = np.zeros((8, 8), np.uint8); c[1:7, 1:7] = 3; c[2:6, 2:6] = 1; b[48:56, :8] = c; b[48:56, 8:] = c
    save(b, 'battle_anims/pokeball.png')
    # machine à relier : petits livres
    m = np.array(Image.open(g + 'overworld/heal_machine.png').convert('L')); v = np.zeros((8, 8), np.uint8); v[1:7, 1:7] = 3; v[2:6, 2:6] = 2; v[2:6, 3] = 1; m[8:16] = LUT[v]; Image.fromarray(m).save(g + 'overworld/heal_machine.png')
    # « HP: » devient « COH »
    e = np.array(Image.open(g + 'font/font_battle_extra.png').convert('L')); bloc = e[0:8, 0:16]
    bloc[1:7] = 0
    for x, l in zip((1, 6, 11), (('1111', '1...', '1...', '1111'), ('1111', '1..1', '1..1', '1111'), ('1..1', '1111', '1..1', '1..1'))):
        for j, r in enumerate(l):
            for i, k in enumerate(r):
                if k == '1': bloc[2 + j, x + i] = 170
    Image.fromarray(e).save(g + 'font/font_battle_extra.png')
    # icône de champ du poké ball au sol -> déjà remplacée par le livre


if __name__ == '__main__':
    im = Image.fromarray(LUT[dos_heros()]); im.resize((288, 288), 0).save('/tmp/dos.png')
    e = np.array(Image.open('/home/claude/src/pokecrystal/gfx/font/font_battle_extra.png').convert('L'))
    print('\n'.join(''.join(str(3 - v // 85) for v in r) for r in e[0:8, 0:24]))
