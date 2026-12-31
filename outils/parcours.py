"""Traverse le jeu entier, du lit à la GRUNDNORM. Usage : parcours.py [étape de départ]
--mesure : joue sans triche avec le seul Concept de départ et chiffre la difficulté de chaque combat"""
import sys, time
from robot import *
MESURE = '--mesure' in sys.argv
DOS = '/tmp/mesure' if MESURE else '/tmp/etapes'; os.makedirs(DOS, exist_ok=True)


def dope(g):
    """équipe de triche : le but est de vérifier les scripts, pas l'équilibre"""
    if MESURE: g.capacites(); return
    for n, v in (('wPartyMon1Level', 90),): g.ecris(n, v)
    for st in ('MaxHP', 'HP', 'Attack', 'Defense', 'Speed', 'SpclAtk', 'SpclDef'): g.ecris('wPartyMon1' + st, 3); g.ecris('wPartyMon1' + st, 200, 1)
    from especes import E
    for i, m in enumerate(('SHADOW_BALL', 'SURF', 'THUNDERBOLT', 'CRUNCH')):
        g.ecris('wPartyMon1Moves', next(k for k, v in IDCAP.items() if v == m), i); g.ecris('wPartyMon1PP', 40, i)


def badges(g): return bin(g.lis('wJohtoBadges')).count('1')
def exige(c, m):
    if not c: raise Bloque(('exigence', m))

def e0(g):
    g.calme(); g.entre('ChezToi'); g.parle(6, 3); g.entre('BourgFait'); g.entre('Labo'); g.parle(5, 2); g.photo(DOS + '/labo.png'); g.parle(7, 3)
    exige(g.lis('wPartyCount') == 1, 'starter'); g.photo(DOS + '/starter.png'); dope(g); g.parle(5, 2)
    g.entre('BourgFait'); g.entre('ChezGerber'); g.parle(3, 4); g.entre('BourgFait'); g.sort('north', 'SentierFaits')
def e1(g):
    g.parle(5, 24); g.va((16, 14), (15, 15)); g.parle(16, 15); g.sort('north', 'Textopolis'); g.entre('BuTexto'); g.parle(3, 1); g.photo(DOS + '/bu.png'); g.parle(11, 2); g.b('b'); g.b('b'); g.b('b'); g.calme(); g.entre('Textopolis')
    g.entre('AntinomiesTexto'); g.parle(4, 2); g.entre('Textopolis'); g.entre('LibTexto'); g.photo(DOS + '/lib.png'); g.entre('Textopolis')
    g.entre('ChaireTexto')
    for n, r in ((1, 1), (2, 0), (3, 1)): quiz(g, *g.objet(f'st{n}'), r)
    g.parle(6, 2); exige(badges(g) == 1, 'badge 1'); g.entre('Textopolis'); g.sort('east', 'CheminComment')
def quiz(g, x, y, rep):
    g.va((x, y + 1)); g.b('up', 4, 10); g.b('a', 4, 10)
    for _ in range(600):
        if g.lis('wMenuCursorY') and any('▶' in l for l in g.ecran()[:12]): break
        g.b('a', 2, 6) if g.lis('wScriptRunning') and '▶' not in ''.join(g.ecran()[:12]) else g.t(4)
    g.t(10)
    for _ in range(rep): g.b('down', 4, 8)
    g.photo(DOS + f'/quiz{y}.png'); g.b('a'); g.calme()
def e2(g):
    g.va((34, 9)); g.parle(35, 9); g.sort('east', 'ForetChene'); g.photo(DOS + '/foret.png')
    g.va((17, 16)); g.parle(*g.objet('agent')); g.parle(*g.objet('agent2')); g.sort('east', 'PortGrotius')
def e3(g):
    g.entre('BuGrotius'); g.parle(3, 1); g.entre('PortGrotius'); g.entre('PecheurGrotius'); g.parle(6, 3); g.entre('PortGrotius'); g.entre('ArpenteurGrotius'); g.parle(4, 3); g.entre('PortGrotius')
    g.photo(DOS + '/port.png'); g.entre('ChaireGrotius'); g.parle(7, 1); exige(badges(g) == 2, 'badge 2'); g.entre('PortGrotius'); g.parle(15, 3); g.sort('north', 'DigueService')
def e4(g):
    g.parle(*g.objet('ag1')); g.parle(*g.objet('ag2')); g.photo(DOS + '/digue.png'); g.sort('north', 'Tolosa'); g.entre('BuTolosa'); g.parle(3, 1); g.entre('Tolosa'); g.entre('DuguitTolosa'); g.parle(4, 3); g.entre('Tolosa'); g.photo(DOS + '/tolosa.png')
    g.entre('Prefecture'); g.photo(DOS + '/pref.png'); g.parle(8, 2); g.entre('Tolosa'); g.entre('ChaireTolosa')
    for p in ((2, 12), (13, 12), (2, 7), (13, 12)): g.parle(*p)
    g.parle(*g.objet('hu1')); g.photo(DOS + '/hauriou.png'); g.parle(7, 2); exige(badges(g) == 3, 'badge 3'); g.entre('Tolosa'); g.parle(3, 14); g.sort('west', 'ColDoute')
def e5(g):
    g.parle(*g.objet('gerber')); g.photo(DOS + '/col.png'); g.entre('Caverne'); g.photo(DOS + '/cave.png')
    g.va((12, 13)) if False else None
    g.parle(*g.objet('agc')); g.parle(*g.objet('agc2')); g.parle(5, 24); g.entre('Upsal'); g.entre('BuUpsal'); g.parle(3, 1); g.entre('Upsal'); g.photo(DOS + '/upsal.png'); g.entre('TutuUpsal'); g.parle(5, 3); g.entre('Upsal')
    g.entre('ChaireUpsal')
    for x, y in ((13, 15), (14, 13)) if False else ESC: saute(g, x, y)
    g.photo(DOS + '/ross.png'); g.parle(7, 1); exige(badges(g) == 4, 'badge 4')
    saute(g, 2, 2)
    for x, y in RET: saute(g, x, y)
    g.entre('Upsal'); g.parle(13, 3); g.sort('north', 'RoutePure')
ESC, RET = [], []
def saute(g, x, y):
    av = g.pos(); g.va((x, y)); g.t(90); g.calme()
    if g.pos() == (x, y): raise Bloque(('escalier', x, y))
def e6(g):
    g.sort('north', 'Vienne'); g.photo(DOS + '/vienne.png'); g.entre('BuVienne'); g.parle(3, 1); g.entre('Vienne'); g.entre('CafeVienne'); g.parle(4, 2); g.parle(1, 3); g.photo(DOS + '/cafe.png'); g.entre('Vienne'); g.entre('ChaireVienne'); g.photo(DOS + '/chairev.png')
    for y in (18, 13, 8): g.parle(6, y)
    g.parle(6, 1); exige(badges(g) == 5, 'badge 5'); g.entre('Vienne'); g.parle(19, 8); g.va((19, 9)); g.photo(DOS + '/pyr.png'); g.entre('Pyr1')
def e7(g):
    g.photo(DOS + '/pyr1.png'); g.entre('Pyr2'); g.photo(DOS + '/pyr2.png'); g.entre('Pyr3'); g.parle(*g.objet('gerber')); g.parle(9, 7); g.entre('Pyr4'); g.photo(DOS + '/schmitt.png'); g.parle(5, 4); g.entre('Sommet'); g.photo(DOS + '/sommet.png')
    g.va((5, 8)); g.calme(); g.photo(DOS + '/grund.png'); g.parle(*g.objet('grundnorm')); g.t(120); g.calme(); exige(g.nom() == 'BourgFait', 'fin'); g.photo(DOS + '/fin.png')
ETAPES = [e0, e1, e2, e3, e4, e5, e6, e7]


def cherche_esc():
    """résout le dédale d'escaliers d'Upsal"""
    c = cartes.CARTES['ChaireUpsal']; W = {(x, y): (d, i) for x, y, d, i in c.warps}; inv = {v: k for k, v in c.idw.items()}; P = [w[:2] for w in c.warps]
    lib = lambda x, y: 0 <= x < c.w and 0 <= y < c.h and COLL[c.jeu][c.g[y][x]] not in MUR
    def zone(p):
        v = {p}; f = [p]
        while f:
            x, y = f.pop()
            for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0)):
                n = (x + dx, y + dy)
                if n not in v and lib(*n): v.add(n); (None if n in W else f.append(n))
        return v
    def bfs(d, but):
        f = collections.deque([(d, [])]); vus = {d}
        while f:
            p, r = f.popleft(); z = zone(p)
            if but(z): return r
            for w in z:
                if w in W and W[w][0] == 'ChaireUpsal' and w != p:
                    n = P[c.idw[W[w][1]] - 1]
                    if n not in vus: vus.add(n); f.append((n, r + [w]))
        return None
    return bfs((7, 18), lambda z: (7, 2) in z), bfs(P[c.idw['e1'] - 1], lambda z: (7, 18) in z)


if __name__ == '__main__':
    r = cherche_esc(); print('escaliers :', r); ESC[:], RET[:] = r
    d = next((int(a) for a in sys.argv[1:] if a.isdigit()), 0)
    g = Robot(etat=f'{DOS}/{d}.st' if d else '/tmp/debut.st'); g.triche = 'mesure' if MESURE else 'fort'; g.verbeux = '-v' in sys.argv
    for i in range(d, len(ETAPES)):
        t = time.time()
        try: ETAPES[i](g)
        except Bloque as e:
            print('BLOQUÉ étape', i, e); g.photo('/tmp/bloque.png'); print('\n'.join(g.ecran())); print(g.journal[-4:]); g.sauve('/tmp/bloque.st'); sys.exit(1)
        g.sauve(f'{DOS}/{i + 1}.st'); print('étape', i, 'ok', round(time.time() - t), 's', g.nom(), g.pos(), 'compétences', badges(g), flush=True)
