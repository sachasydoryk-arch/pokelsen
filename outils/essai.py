"""Banc d'essai : pilote la ROM dans PyBoy (déplacements calculés, combats automatiques, lecture de l'écran)."""
import collections, os, re, sys
from pyboy import PyBoy
from PIL import Image
RAC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class Partie:
    def __init__(s, rom=RAC + '/build/pokelsen.gbc', etat=None):
        s.p = PyBoy(rom, window='null', cgb=True, sound_emulated=False); s.p.set_emulation_speed(0)
        s.sym = {}
        for l in open(rom.replace('.gbc', '.sym')):
            m = re.match(r'([0-9a-f]+):([0-9a-f]+) (\S+)', l)
            if m: s.sym[m[3]] = (int(m[1], 16), int(m[2], 16))
        s.cs = {0x7f: ' ', 0x50: ''}
        for l in open(RAC + '/build/pokecrystal/constants/charmap.asm', encoding='utf-8'):
            m = re.match(r'\s*charmap "(.+?)",\s+\$([0-9a-f]+)', l)
            if m and int(m[2], 16) >= 0x60: s.cs.setdefault(int(m[2], 16), m[1])
            if 'newcharmap' in l: break
        for i in range(10): s.cs[0xf6 + i] = str(i)
        s.journal = []
        if etat: s.charge(etat)

    def charge(s, f): s.p.load_state(open(f, 'rb'))
    def sauve(s, f): s.p.save_state(open(f, 'wb'))

    def t(s, n=1): s.p.tick(n, False)
    def lis(s, n, k=0):
        b, a = s.sym[n]; a += k
        return s.p.memory[b, a] if 0xd000 <= a < 0xe000 and b else s.p.memory[a]
    def ecris(s, n, v, k=0):
        b, a = s.sym[n]; a += k
        if 0xd000 <= a < 0xe000 and b: s.p.memory[b, a] = v
        else: s.p.memory[a] = v

    def b(s, k, n=8, apres=8): s.p.button_press(k); s.t(n); s.p.button_release(k); s.t(apres)

    def photo(s, f, z=3):
        s.p.tick(1, True); im = s.p.screen.image.convert('RGB'); im = im.resize((160 * z, 144 * z), 0); im.save(f); return im

    def ecran(s):
        a = s.sym['wTilemap'][1]
        return [''.join(s.cs.get(s.p.memory[a + y * 20 + x], '·') for x in range(20)) for y in range(18)]
    def texte(s): return ' '.join(x[1:19].strip('│ ') for x in s.ecran()[13:17]).strip()
    def carte(s): return s.lis('wMapGroup'), s.lis('wMapNumber')
    def pos(s): return s.lis('wXCoord'), s.lis('wYCoord')


def planche(ims, f, col=3):
    w, h = ims[0].size; r = (len(ims) + col - 1) // col
    P = Image.new('RGB', (w * col + 4 * (col - 1), h * r + 4 * (r - 1)))
    for i, im in enumerate(ims): P.paste(im, ((i % col) * (w + 4), (i // col) * (h + 4)))
    P.save(f)
