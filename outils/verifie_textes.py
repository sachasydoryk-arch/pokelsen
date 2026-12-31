"""Contrôle la fin de chaque texte : un « done » ou un « prompt » hors d'une chaîne ouverte est lu comme une commande et plante le jeu."""
import glob, os, re, sys
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/build/pokecrystal/'
CMD = {'text_ram', 'text_bcd', 'text_move', 'text_box', 'text_low', 'text_promptbutton', 'text_scroll', 'text_decimal', 'text_pause', 'text_dots', 'text_today', 'text_waitbutton', 'text_linkpromptbutton',
       'sound_dex_fanfare_50_79', 'sound_dex_fanfare_20_49', 'sound_item', 'sound_caught_mon', 'sound_dex_fanfare_80_109', 'sound_fanfare', 'sound_slot_machine_start'}
SUITE = {'line', 'para', 'cont', 'next', 'next1', 'page'}


def controle(f):
    pb = []; nom = '?'; etat = None        # None : rien ; 'ouvert' : dans une chaîne ; 'cmd' : on attend une commande
    for n, l in enumerate(open(f, encoding='utf-8'), 1):
        q = re.sub(r'"[^"]*"', lambda m: m[0].replace(';', ' '), l).split(';')[0].strip()
        if not q: continue
        m = re.match(r'(\.?\w+):{1,2}\s*(.*)', q)
        if m and '"' not in m[1]:
            if etat: pb.append((f, n, nom, 'texte sans fin avant ' + m[1]))
            nom = m[1]; etat = None; q = m[2]
            if not q: continue
        k = q.split()[0]; s = re.search(r'"(.*)"', q); clos = bool(s and s[1].endswith('@'))
        if k in ('text', 'text_start'):
            if etat == 'ouvert': pb.append((f, n, nom, 'text dans une chaîne ouverte'))
            etat = 'cmd' if clos else 'ouvert'
        elif k in SUITE and etat:
            if etat == 'cmd': pb.append((f, n, nom, k + ' hors chaîne'))
            etat = 'cmd' if clos else 'ouvert'
        elif k in CMD:
            if etat == 'ouvert': pb.append((f, n, nom, k + ' dans une chaîne ouverte'))
            etat = 'cmd'
        elif k in ('done', 'prompt') and etat:
            if etat == 'cmd': pb.append((f, n, nom, k + ' hors chaîne'))
            etat = None
        elif k in ('text_end', 'text_asm', 'text_far') and etat:
            if etat == 'ouvert' and k != 'text_far': pb.append((f, n, nom, k + ' dans une chaîne ouverte'))
            etat = 'cmd' if k == 'text_far' else None
    return pb


def tout():
    r = []
    for d in ('data', 'engine', 'home', 'maps'):
        for f in glob.glob(B + d + '/**/*.asm', recursive=True): r += controle(f)
    return r


if __name__ == '__main__':
    r = tout()
    for f, n, nom, p in r: print(f[len(B):], n, nom, ':', p)
    print('textes :', len(r), 'anomalie(s)'); sys.exit(bool(r))
