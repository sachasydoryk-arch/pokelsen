"""Écran titre : dessine l'image 160x144, la découpe en tuiles et en palettes."""
import numpy as np
from PIL import Image, ImageDraw, ImageFont

PAL = [  # 0 est toujours le ciel
    [(3, 3, 9), (8, 9, 18), (18, 19, 27), (31, 31, 31)],          # 0 ciel, étoiles
    [(3, 3, 9), (31, 26, 11), (25, 15, 4), (1, 1, 3)],            # 1 lettres hautes / pyramide claire
    [(3, 3, 9), (29, 20, 7), (19, 9, 4), (1, 1, 3)],              # 2 lettres basses
    [(3, 3, 9), (24, 26, 31), (12, 14, 26), (31, 31, 31)],        # 3 la pointe absente
    [(3, 3, 9), (28, 21, 9), (17, 10, 5), (1, 1, 3)],             # 4 pyramide
    [(3, 3, 9), (31, 31, 31), (20, 12, 27), (1, 1, 3)],           # 5 bandeau
    [(3, 3, 9), (12, 9, 10), (7, 5, 8), (1, 1, 3)],               # 6 sol
    [(3, 3, 9), (31, 31, 28), (3, 3, 9), (3, 3, 9)],              # 7 start
]


def image():
    a = np.zeros((144, 160), np.uint8); p = np.zeros((18, 20), np.uint8)
    rng = np.random.RandomState(1958)
    for _ in range(46):
        x, y = rng.randint(0, 160), rng.randint(0, 112); a[y, x] = rng.choice([1, 2, 2, 3])
    for x, y in ((20, 60), (138, 66), (12, 92), (150, 20 + 72)):
        a[y, x - 1:x + 2] = 2; a[y - 1:y + 2, x] = 2; a[y, x] = 3
    etoiles = a.copy()
    # pyramide tronquée : pentes 1:1 calées sur les tuiles
    cx = 80
    for j in range(72, 128):
        r = j - 72 + 16 - 8 + 1 + 8
        if r > 76: r = 76
        a[j, cx - r:cx] = 1; a[j, cx:cx + r] = 2
        a[j, cx - r:cx - r + 2] = 3; a[j, cx + r - 2:cx + r] = 3
        if (j - 72) % 16 == 15: a[j, cx - r:cx + r] = 3
        if (j - 72) % 16 == 0: a[j, cx - r + 2:cx] = 0 if False else 1
        for x in range(cx - r + 3, cx + r - 3):
            if (x + (8 if (j - 72) // 16 % 2 else 0)) % 32 == 0: a[j, x] = 3
    p[9:16, 1:19] = 4
    a[72, cx - 17:cx + 17] = 3
    a[112:127, 72:88] = 3
    # la pointe manquante : contour pointillé et œil
    for k in range(18):
        if k % 4 < 2:
            for s in (-1, 1): a[50 + k, cx + s * k - (s > 0)] = 1
    for x in range(cx - 18, cx + 18):
        if x % 4 < 2: a[68, x] = 1
    d = Image.fromarray(a); g = ImageDraw.Draw(d)
    g.polygon([(74, 61), (80, 57), (86, 61), (80, 65)], fill=1); g.ellipse((78, 59, 82, 63), fill=2); g.point((80, 61), fill=3)
    # sol
    g.rectangle((0, 128, 159, 143), fill=0); g.line((0, 128, 159, 128), fill=2)
    a = np.array(d); p[6:9, 7:13] = 3; p[16, :] = 6
    # logo
    f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf', 34)
    t = 'Pokélsen'
    m = Image.new('L', (400, 60)); ImageDraw.Draw(m).text((10, 2), t, 255, f); m = m.crop(m.getbbox())
    m = m.resize((148, 36), Image.LANCZOS); m = np.array(m) > 110
    M = np.zeros((144, 160), bool); M[5:41, 6:154] = m
    om = M.copy()
    for dx in (-2, -1, 0, 1, 2):
        for dy in (-1, 0, 1, 2, 3): om |= np.roll(np.roll(M, dx, 1), dy, 0)
    a[om] = 3; a[M] = 1
    omb = M & ~np.roll(np.roll(M, -2, 0), -1, 1); a[omb] = 2
    p[0:3, :] = 1; p[3:6, :] = 2
    for y in range(16):
        for x in range(20):
            z = (slice(y * 8, y * 8 + 8), slice(x * 8, x * 8 + 8))
            if (a[z] == etoiles[z]).all(): p[y, x] = 0
    # bandeau
    f2 = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 8)
    return a, p, f2


def police(a, s, x, y, c, racine):
    F = np.array(Image.open(racine + '/gfx/font/font.png').convert('L'))
    for k in s:
        if k != ' ':
            n = {'.': 0x68, "'": 0x60, '-': 0x63}.get(k, ord(k) - 65); j, i = divmod(n, 16)
            g = F[j * 8:j * 8 + 8, i * 8:i * 8 + 8] < 128; a[y:y + 8, x:x + 8][g] = c
        x += 8


def ecrire(racine):
    import os
    os.makedirs(racine + '/gfx/title', exist_ok=True)
    a, p, _ = image()
    a[44:48, 28:132] = 0
    police(a, 'VERSION PURE', 32, 48 - 8 + 4 - 4 + 4, 1, racine) if False else None
    a[128:144] = 0
    police(a, 'APPUIE SUR START', 16, 136, 1, racine); p[17, :] = 7
    police(a, 'VERSION PURE', 32, 128, 1, racine); p[16, :] = 5
    ts, idx, tm, am = [], {}, bytearray(), bytearray()
    for y in range(18):
        for x in range(20):
            t = a[y * 8:y * 8 + 8, x * 8:x * 8 + 8]; k = t.tobytes()
            if k not in idx: idx[k] = len(ts); ts.append(t)
            n = idx[k]; tm.append(n & 255); am.append(int(p[y, x]) | (8 if n > 255 else 0))
    assert len(ts) <= 512
    b = [bytearray() for _ in range(4)]
    for n in range(512):
        t = ts[n] if n < len(ts) else np.zeros((8, 8), np.uint8)
        for r in t:
            b[n // 128].append(sum(int(v & 1) << (7 - i) for i, v in enumerate(r))); b[n // 128].append(sum(int(v >> 1) << (7 - i) for i, v in enumerate(r)))
    for i in range(4): open(f'{racine}/gfx/title/pk_{i + 1}.2bpp', 'wb').write(b[i])
    open(f'{racine}/gfx/title/pk.tilemap', 'wb').write(tm); open(f'{racine}/gfx/title/pk.attrmap', 'wb').write(am)
    f = lambda c: '%02d,%02d,%02d' % c
    s = ''.join('\tRGB ' + ', '.join(f(c) for c in q) + '\n' for q in PAL)
    open(f'{racine}/gfx/title/pk.pal', 'w').write(s + 'PkTitrePalEteinte:\n\tRGB ' + ', '.join(f((3, 3, 9)) for _ in range(4)) + '\n')
    im = np.zeros((144, 160, 3), np.uint8)
    for y in range(144):
        for x in range(160): im[y, x] = [v * 255 // 31 for v in PAL[p[y // 8, x // 8]][a[y, x]]]
    Image.fromarray(im).resize((640, 576), 0).save('/tmp/titre.png'); print('titre :', len(ts), 'tuiles')


if __name__ == '__main__': ecrire('/home/claude/pokelsen/build/pokecrystal')
