#!/usr/bin/env python3
"""Construit Pokélsen : copie pokecrystal, applique le moteur modifié, injecte le contenu, assemble."""
import os, shutil, subprocess, sys
ICI = os.path.dirname(os.path.abspath(__file__)); RAC = os.path.dirname(ICI)
sys.path[:0] = [ICI, RAC + '/contenu']
B = RAC + '/build/pokecrystal'
SRC = os.environ.get('POKECRYSTAL', RAC + '/build/pristine')
COMMIT = 'cd787f948bdf0d9b3ecf63912e98511fe5c96d66'


GEN = ('.o', '.2bpp', '.1bpp', '.lz', '.gbcpal', '.dimensions', '.animated.tilemap', '.sgb.tilemap', '.gbc', '.sym', '.map')


def synchro(src, dst, neuf):
    """Recopie src sur dst en ne touchant que ce qui diffère (les dates servent à make)."""
    if not os.path.isdir(src): return
    for d, ds, fs in os.walk(src):
        ds[:] = [x for x in ds if x not in ('.git', '.github')]
        rel = os.path.relpath(d, src); q = os.path.join(dst, rel); os.makedirs(q, exist_ok=True)
        for f in fs:
            if f.endswith(GEN) or f in ('frames.asm', 'bitmask.asm') and 'unown/' not in d + '/': continue
            a, b = os.path.join(d, f), os.path.join(q, f)
            APRES[os.path.normpath(b)] = open(a, 'rb').read()
            MODE[os.path.normpath(b)] = os.stat(a).st_mode


APRES, MODE = {}, {}


def verser():
    for b, c in APRES.items():
        if os.path.exists(b) and open(b, 'rb').read() == c: continue
        open(b, 'wb').write(c); os.chmod(b, MODE[b])


def main():
    os.makedirs(RAC + '/build', exist_ok=True)
    if not os.path.isdir(SRC):
        subprocess.check_call(['git', 'clone', 'https://github.com/pret/pokecrystal.git', SRC])
        subprocess.check_call(['git', '-C', SRC, 'checkout', '-q', COMMIT])
    synchro(SRC, B, True)
    synchro(RAC + '/moteur', B, False)
    verser()
    import moteur, donnees, cartes, textes, titre, graphismes
    moteur.tout(B)
    donnees.tout(B)
    textes.tout(B)
    titre.ecrire(B)
    graphismes.tout(B)
    cartes.tout(B)
    if os.path.exists(ICI + '/musiques.py'):
        import musiques; musiques.tout(B)
    # make n'enchaîne deux règles implicites que si le fichier intermédiaire est cité quelque part : on cite les palettes.
    m = open(B + '/Makefile').read()
    if 'pokelsen_palettes' not in m: open(B + '/Makefile', 'a').write('\npokelsen_palettes: $(patsubst %.png,%.gbcpal,$(wildcard gfx/trainers/*.png gfx/pokemon/*/front.png gfx/pokemon/*/back.png))\n')
    import verifie_textes
    pb = verifie_textes.tout()
    if pb: print('TEXTES MAL TERMINÉS (plantage assuré) :', *pb, sep='\n'); sys.exit(1)
    r = subprocess.run(['make', '-j4'], cwd=B, capture_output=True, text=True)
    if r.returncode:
        print((r.stdout + r.stderr)[-6000:]); sys.exit(1)
    av = [l for l in r.stderr.split('\n') if 'warning' in l.lower()]
    if av: print('\n'.join(av[:20]))
    os.makedirs(RAC + '/sortie', exist_ok=True)
    shutil.copy(B + '/pokecrystal.gbc', RAC + '/build/pokelsen.gbc'); shutil.copy(B + '/pokecrystal.sym', RAC + '/build/pokelsen.sym')
    print('OK :', RAC + '/build/pokelsen.gbc')


if __name__ == '__main__': main()
