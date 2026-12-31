"""Joueur automatique : marche, parle, combat. Sert à vérifier que le jeu se termine."""
import sys, os, random
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [ICI, ICI + '/../contenu']
import cartes, monde, tuiles
from essai import *
from especes import E as ESP
from capacites import M as CAP
from types_droit import TYPES, TABLE, IMMUNITES, F as FAIT
MUR = {'WALL', 'WATER', 'COUNTER', 'BOOKSHELF', 'PC'}
COLL = {j: {k: v[1] for k, v in tuiles.Jeu(j).cellules.items()} for j in tuiles.JEUX}
IDC = {}
for z_, z in enumerate(cartes.ZONES):
    for i, n in enumerate([c.nom for c in cartes.CARTES.values() if c.zone == z]): IDC[(27 + z_, i + 1)] = n


class Bloque(Exception): pass


class Robot(Partie):
    triche = True; verbeux = False; niveau = 60; photos = None; mes = []

    def nom(s): return IDC.get(s.carte(), str(s.carte()))
    def c(s): return cartes.CARTES[s.nom()]

    def objets(s):
        o = set(); b = s.sym['wObjectStructs'][1]
        for i in range(1, 13):
            a = b + i * 40
            if s.p.memory[1, a] and not s.p.memory[1, a + 5] & 0: o.add((s.p.memory[1, a + 0x10] - 4, s.p.memory[1, a + 0x11] - 4))
        return o

    def libre(s, x, y):
        c = s.c()
        return 0 <= x < c.w and 0 <= y < c.h and COLL[c.jeu][c.g[y][x]] not in MUR

    def chemin(s, but, evite=()):
        """BFS ; but = ensemble de cases"""
        d0 = s.pos(); c = s.c(); prec = {d0: None}; f = collections.deque([d0])
        warps = {(w[0], w[1]) for w in c.warps}
        while f:
            q = f.popleft()
            if q in but:
                r = []
                while prec[q]: q, k = prec[q]; r.append(k)
                return r[::-1]
            for k, (dx, dy) in dict(up=(0, -1), down=(0, 1), left=(-1, 0), right=(1, 0)).items():
                n = (q[0] + dx, q[1] + dy)
                if n in prec or n in evite or not s.libre(*n): continue
                if n in warps and n not in but: continue
                co = COLL[c.jeu][c.g[n[1]][n[0]]]
                if co == 'HOP_DOWN':
                    if k != 'down': continue
                    n2 = (n[0], n[1] + 1)
                    if n2 in prec or not s.libre(*n2): continue
                    prec[n2] = (q, k); f.append(n2); continue
                prec[n] = (q, k); f.append(n)
        return None

    # --- boucle d'attente : gère textes, combats
    def calme(s, limite=4000):
        """avance jusqu'à ce que le joueur ait la main"""
        n = 0; repos = 0
        while n < limite:
            n += 1
            if s.lis('wBattleMode'): s.combat(); repos = 0; continue
            if s.lis('wScriptRunning') or s.lis('wMapStatus') != 2 or s.lis('wMapEventStatus') != 0:
                repos = 0; s.note(); s.b('a', 3, 5); continue
            s.t(2); repos += 1
            if repos > 6: return True
        raise Bloque(('script sans fin', s.nom(), s.pos(), s.texte()))

    def note(s):
        t = s.texte()
        if not t or '·' in t: return
        if s.journal and t.startswith(s.journal[-1].rstrip()): s.journal[-1] = t
        else:
            if s.verbeux and s.journal: print('   «', s.journal[-1])
            s.journal.append(t)

    def pas(s, k):
        av, cav = s.pos(), s.carte()
        s.p.button_press(k)
        for _ in range(40):
            s.t(1)
            if s.pos() != av or s.carte() != cav or s.lis('wBattleMode') or s.lis('wScriptRunning'): break
        s.p.button_release(k); s.t(10)
        return s.pos() != av or s.carte() != cav

    def va(s, *but, essais=400):
        """marche jusqu'à une des cases"""
        but = set(but); ca = s.carte(); bloc = set(); vide = 0; rate = {}
        for i in range(essais):
            s.calme()
            if s.carte() != ca: return True
            if s.pos() in but: return True
            obj = s.objets()
            ch = s.chemin(but, obj | bloc) or s.chemin(but, bloc)
            if ch is None:
                bloc.clear(); s.t(30); vide += 1
                if vide > 20: raise Bloque(('pas de chemin', s.nom(), s.pos(), but))
                continue
            if not ch: return True
            p0 = s.pos(); bouge = s.pas(ch[0])
            s.t(4); p1 = s.pos()
            if s.carte() == ca and abs(p0[0] - p1[0]) + abs(p0[1] - p1[1]) > 2: s.t(60); return True      # téléporté
            if not bouge and not s.lis('wScriptRunning'):
                p = s.pos(); d = dict(up=(0, -1), down=(0, 1), left=(-1, 0), right=(1, 0))[ch[0]]
                q = (p[0] + d[0], p[1] + d[1]); rate[q] = rate.get(q, 0) + 1
                if rate[q] > 4: bloc.add(q); rate[q] = 0
        raise Bloque(('trop long', s.nom(), s.pos(), but))

    def parle(s, x, y, distance=1):
        """va devant (x,y) et appuie sur A"""
        c = s.c(); L = []
        for k, (dx, dy) in dict(up=(0, 1), down=(0, -1), left=(1, 0), right=(-1, 0)).items():
            n = (x + dx, y + dy)
            if s.libre(*n): L.append((n, k))
            elif 0 <= n[0] < c.w and 0 <= n[1] < c.h and COLL[c.jeu][c.g[n[1]][n[0]]] == 'COUNTER' and s.libre(x + 2 * dx, y + 2 * dy): L.append(((x + 2 * dx, y + 2 * dy), k))
        o = s.objets()
        L = [l for l in L if l[0] == s.pos() or (l[0] not in o and s.chemin({l[0]}, o | {(x, y)}) is not None)] or L
        if not L: raise Bloque(('inaccessible', s.nom(), (x, y)))
        s.va(*[l[0] for l in L]); k = dict((a, b) for a, b in L).get(s.pos())
        if not k: return False
        s.b(k, 4, 10); s.b('a', 4, 10); s.calme(); return True

    def objet(s, id):
        """position actuelle d'un objet nommé"""
        c = s.c(); i = c.noms[id] + 1; b = s.sym['wObjectStructs'][1]
        for k in range(1, 13):
            a = b + k * 40
            if s.p.memory[1, a] and s.p.memory[1, a + 1] == i + 0: return s.p.memory[1, a + 0x10] - 4, s.p.memory[1, a + 0x11] - 4
        import re
        return tuple(map(int, re.search(r'object_event (\d+), (\d+)', c.objs[i - 1]).groups()))

    def entre(s, dest):
        """prend le passage vers la carte dest"""
        c = s.c(); w = [(x, y) for x, y, d, _ in c.warps if d == dest]; av = s.carte()
        s.va(*w)
        for essai in range(8):
            if s.carte() != av: break
            if s.pos() not in w: s.va(*w); continue
            x, y = s.pos()
            for k in (('down',) if c.g[y][x] == 'x' else ('up', 'down', 'left', 'right')):
                s.p.button_press(k)
                for _ in range(90):
                    s.t(1)
                    if s.carte() != av or s.pos() != (x, y): break
                s.p.button_release(k); s.t(12)
                if s.carte() != av or s.pos() != (x, y): break
        s.t(60); s.calme()
        if s.nom() != dest: raise Bloque(('warp', c.nom, dest, s.nom()))

    def sort(s, d, dest):
        c = s.c(); a, k = c.liens[d]; o = cartes.CARTES[dest]
        if d in ('north', 'south'):
            y = 0 if d == 'north' else c.h - 1; but = [(x, y) for x in range(c.w) if s.libre(x, y) and 0 <= x - 2 * k < o.w and COLL[o.jeu][o.g[o.h - 1 if d == 'north' else 0][x - 2 * k]] not in MUR]
        else:
            x = 0 if d == 'west' else c.w - 1; but = [(x, y) for y in range(c.h) if s.libre(x, y) and 0 <= y - 2 * k < o.h and COLL[o.jeu][o.g[y - 2 * k][o.w - 1 if d == 'west' else 0]] not in MUR]
        s.va(*but); t = dict(north='up', south='down', west='left', east='right')[d]
        for _ in range(10):
            if s.nom() == dest: break
            s.pas(t); s.calme()
        s.t(30); s.calme()
        if s.nom() != dest: raise Bloque(('sortie', c.nom, d, s.nom(), s.pos()))

    # --- combat
    def gonfle(s):
        if not s.triche or s.triche == 'mesure': return
        s.ecris('wPartyMon1HP', 3); s.ecris('wPartyMon1HP', 231, 1)

    def combat(s):
        if s.triche == 'mesure': return s.combat_mesure()
        s.stat = getattr(s, 'stat', []); ad = None; n = 0
        while s.lis('wBattleMode'):
            n += 1
            if n > 6000: raise Bloque(('combat sans fin', s.ecran()))
            if s.triche and n % 5 == 0:
                hp = s.lis('wBattleMonMaxHP'), s.lis('wBattleMonMaxHP', 1)
                if hp != (0, 0) and s.lis('wBattleMonSpecies'):
                    s.ecris('wBattleMonHP', hp[0]); s.ecris('wBattleMonHP', hp[1], 1)
                    for i in range(4): s.ecris('wBattleMonPP', 20, i)
                    if s.triche == 'fort':
                        for st in ('wBattleMonAttack', 'wBattleMonSpclAtk', 'wBattleMonSpeed'): s.ecris(st, 3); s.ecris(st, 0, 1)
                        s.ecris('wBattleMonStatus', 0)
            e = s.ecran(); bas = ' '.join(e[12:])
            if s.photos is not None and s.lis('wEnemyMonSpecies') != ad and 'DÉBAT' in bas: ad = s.lis('wEnemyMonSpecies'); s.photos.append(s.photo('/tmp/x.png', 2))
            if 'DÉBAT' in bas and 'FUITE' in bas:
                s.b('up', 3, 3); s.b('left', 3, 3); s.b('a', 4, 12)
                s.choisit()
            else: s.b('a' if n % 9 else 'b', 3, 6)
        for _ in range(4): s.t(10)

    def soin(s):
        for a in ('', '+'): pass
        s.ecris('wPartyMon1HP', s.lis('wPartyMon1MaxHP')); s.ecris('wPartyMon1HP', s.lis('wPartyMon1MaxHP', 1), 1)
        for i in range(4): s.ecris('wPartyMon1PP', 20, i)

    def capacites(s):
        """les quatre meilleures capacités que le Concept a pu apprendre à son niveau"""
        n = s.lis('wPartyMon1Level'); e = list(ESP.values())[s.lis('wPartyMon1Species') - 1]; l = {}
        for lv, ms in e['app'].items():
            if lv <= n:
                for m in ms:
                    if PUISS[m] > 1 and m not in ('SELFDESTRUCT', 'DREAM_EATER'):
                        v = PUISS[m] * (1.5 if CAP[m][1] in e['types'] else 1); t = CAP[m][1]
                        if v > l.get(t, (0,))[0]: l[t] = (v, m)
        s.mv = [m for v, m in sorted(l.values(), reverse=True)][:4]
        for i in range(4):
            m = s.mv[i] if i < len(s.mv) else None
            s.ecris('wPartyMon1Moves', next((k for k, v in IDCAP.items() if v == m), 0) if m else 0, i)

    def combat_mesure(s):
        """combat honnête, un seul Concept ; on compte les barres de cohérence consommées"""
        dres = s.lis('wBattleMode') == 2; cl = s.lis('wOtherTrainerClass'); n0 = s.lis('wPartyMon1Level'); n = bar = tours = 0; adv = []; vu = None
        while s.lis('wBattleMode'):
            n += 1
            if n > 20000: raise Bloque(('combat sans fin', s.ecran()))
            mx = s.lis('wPartyMon1MaxHP') * 256 + s.lis('wPartyMon1MaxHP', 1); hp = s.lis('wBattleMonHP') * 256 + s.lis('wBattleMonHP', 1)
            e = s.ecran(); bas = ' '.join(e[12:])
            if 'Quoi ?' in bas: s.t(8); s.b('a', 2, 2); continue  # B interromprait l'évolution
            if 'DÉBAT' in bas and 'FUITE' in bas:
                k = s.lis('wEnemyMonSpecies'), s.lis('wEnemyMonLevel')
                if k != vu: vu = k; adv.append(k)
                if tours: bar += max(0, plein - hp) / mx
                tours += 1; plein = mx * 3  # triple réserve : jamais de K.-O., mais on chiffre les pertes
                for a in ('', 'Max'): s.ecris(f'wBattleMon{a}HP', plein >> 8); s.ecris(f'wBattleMon{a}HP', plein & 255, 1)
                for i in range(4): s.ecris('wBattleMonPP', 20, i)
                s.b('up', 3, 3); s.b('left', 3, 3); s.b('a', 4, 12); s.choisit()
            else: s.b('a' if n % 9 else 'b', 3, 6)
        for _ in range(4): s.t(10)
        ko = s.lis('wPartyMon1HP') + s.lis('wPartyMon1HP', 1) == 0; s.soin(); s.capacites()
        noms = list(ESP)
        s.mes.append((dres, cl, n0, [(noms[a - 1], b) for a, b in adv], round(bar, 1), tours, ko)); print('  ', s.nom(), *s.mes[-1], flush=True)
        if ko: s.kos = getattr(s, 'kos', 0) + 1

    def choisit(s):
        """choisit la capacité la plus efficace"""
        ids = [s.lis('wBattleMonMoves', i) for i in range(4)]
        noms = list(IDCAP); ty = (s.lis('wEnemyMonType1'), s.lis('wEnemyMonType2')); mt = (s.lis('wBattleMonType1'), s.lis('wBattleMonType2')); best = (-1, 0)
        for i, m in enumerate(ids):
            c = IDCAP.get(m)
            if not c or c not in CAP or not s.lis('wBattleMonPP', i) & 63: continue
            p = PUISS[c]; t = CAP[c][1]
            if t not in TYNUM: continue
            for q in set(ty):
                q = NUMTY.get(q)
                if (t, q) in IMMUNITES: p *= 0
                elif q in TABLE[t][0]: p *= 2
                elif q in TABLE[t][1]: p *= .5
            if TYNUM[t] in mt: p *= 1.5
            if c == 'SELFDESTRUCT': p = 1
            best = max(best, (p, -i))
        for _ in range(4): s.b('up', 2, 3)
        n = sum(1 for m in ids if m); s.b('down', 2, 3) if False else None
        # le curseur boucle : on lit sa position
        for _ in range(8):
            if s.lis('wMenuCursorY') - 1 == -best[1]: break
            s.b('down', 2, 4)
        s.b('a', 4, 14)


def _consts(p, d=0):
    L = {}; v = d
    for l in open(RAC + '/build/pokecrystal/constants/' + p):
        m = re.match(r'\s*const (\w+)', l)
        if m: L[v] = m[1]; v += 1
        m = re.match(r'\s*const_next (\d+)', l)
        if m: v = int(m[1])
    return L
IDCAP = _consts('move_constants.asm'); NUMTY = _consts('type_constants.asm'); TYNUM = {v: k for k, v in NUMTY.items()}; IDESP = _consts('pokemon_constants.asm', 1)
PUISS = {}
for l in open(RAC + '/build/pokecrystal/data/moves/moves.asm'):
    m = re.match(r'\tmove (\w+),\s*(\w+),\s*(\d+)', l)
    if m: PUISS[m[1]] = int(m[3])
