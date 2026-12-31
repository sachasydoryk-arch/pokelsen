"""Contrôle statique : tout est-il atteignable, même avec les dresseurs plantés là ?"""
import re, collections, sys
from robot import cartes, COLL, MUR
def controle():
    ko = 0
    for c in cartes.CARTES.values():
        obj = []
        for i, o in enumerate(c.objs):
            m = re.match(r'\tobject_event (\d+), (\d+), SPRITE_(\w+), SPRITEMOVEDATA_(\w+).*OBJECTTYPE_(\w+), \d+, \w+, (\S+)', o); obj.append((int(m[1]), int(m[2]), m[3], m[4], m[5], m[6]))
        fixe = {(x, y) for x, y, s, mv, t, e in obj if (e == '-1' or t == 'TRAINER') and mv not in ('WANDER', 'WALK_LEFT_RIGHT', 'WALK_UP_DOWN')}
        lib = lambda x, y: 0 <= x < c.w and 0 <= y < c.h and COLL[c.jeu][c.g[y][x]] not in MUR
        for x, y, s, mv, t, e in obj:
            if not lib(x, y) and mv not in ('STILL',) and COLL[c.jeu][c.g[y][x]] != 'COUNTER' and s not in ('PK_BIBLIO', 'PK_LIBRAIRE'): print(c.nom, 'objet dans un mur', x, y, s); ko += 1
        W = {(w[0], w[1]) for w in c.warps}
        dep = list(W)[:1] if W else []
        bords = {}
        for d, (a, k) in c.liens.items():
            o = cartes.CARTES[a]; b = set()
            for z in range(c.w if d in ('north', 'south') else c.h):
                p = (z, 0 if d == 'north' else c.h - 1) if d in ('north', 'south') else (0 if d == 'west' else c.w - 1, z); q = z - 2 * k
                if d in ('north', 'south'): r = (q, o.h - 1 if d == 'north' else 0)
                else: r = (o.w - 1 if d == 'west' else 0, q)
                if lib(*p) and 0 <= r[0] < o.w and 0 <= r[1] < o.h:
                    if COLL[o.jeu][o.g[r[1]][r[0]]] not in MUR: b.add(p)
                    else: print(c.nom, d, 'débouche sur un mur', p, a, r); ko += 1
            bords[d] = b
            if not b: print(c.nom, d, 'connexion fermée'); ko += 1
            if len(b) > 6: print(c.nom, d, 'large ouverture', len(b))
        if not dep: dep = list(next(iter(bords.values())))[:1]
        if 'Upsal' in c.nom and 'Chaire' in c.nom: dep = list(W)
        v = set(dep); f = collections.deque(dep)
        while f:
            x, y = f.popleft()
            if (x, y) in W and (x, y) not in dep and COLL[c.jeu][c.g[y][x]] in ('DOOR', 'CAVE', 'STAIRCASE') : continue
            for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0)):
                n = (x + dx, y + dy)
                if n in v or n in fixe or not lib(*n): continue
                if COLL[c.jeu][c.g[n[1]][n[0]]] == 'HOP_DOWN':
                    if dy != 1: continue
                    n = (n[0], n[1] + 1)
                    if n in v or not lib(*n): continue
                v.add(n); f.append(n)
        for w in W:
            if w not in v and not any((w[0] + a, w[1] + b) in v for a, b in ((0, 1), (0, -1), (1, 0), (-1, 0))): print(c.nom, 'passage inaccessible', w); ko += 1
        for w in W:
            if COLL[c.jeu][c.g[w[1]][w[0]]] in ('DOOR', 'CAVE', 'STAIRCASE') and not (lib(w[0], w[1] + 1) and (w[0], w[1] + 1) not in fixe): print(c.nom, 'sortie de porte murée', w); ko += 1
        for d, b in bords.items():
            if not b & v: print(c.nom, 'sortie inaccessible', d); ko += 1
        vois = lambda x, y: any((x + a, y + b) in v for a, b in ((0, 1), (0, -1), (1, 0), (-1, 0))) or any((x + 2 * a, y + 2 * b) in v and 0 <= y + b < c.h and COLL[c.jeu][c.g[y + b][x + a]] == 'COUNTER' for a, b in ((0, 1), (0, -1), (1, 0), (-1, 0)) if 0 <= x + a < c.w)
        for o in obj:
            if not vois(o[0], o[1]): print(c.nom, 'personnage inaccessible', o[:3]); ko += 1
        for b in c.bg:
            m = re.match(r'\tbg_event (\d+), (\d+)', b); p = int(m[1]), int(m[2])
            if not vois(*p): print(c.nom, 'panneau inaccessible', p); ko += 1
        pos = [o[:2] for o in obj]
        for p in set(pos):
            if pos.count(p) > 1: print(c.nom, 'superposés', p); ko += 1
    print('contrôle :', ko, 'anomalie(s)')
if __name__ == '__main__': controle()
