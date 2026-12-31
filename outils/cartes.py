"""Compilateur de cartes et de scripts : lit contenu/monde_*.py et produit tout l'asm du monde."""
import importlib
import os
import random
import re
import textwrap
import tuiles

R = None
def lit(p): return open(os.path.join(R, p), encoding='utf-8').read()
def ecrit(p, s):
    p = os.path.join(R, p); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, 'w', encoding='utf-8').write(s)


CARTES = {}
ORDRE = []
EVTS = {}
EVT_BASE = 820


def ev(n):
    """nom d'événement -> constante"""
    n = n.upper()
    EVTS.setdefault(n, len(EVTS))
    return 'EVENT_PK_' + n


# ------------------------------------------------------------------ texte
LARG = {'<PLAYER>': 7, '<RIVAL>': 7}


def mesure(m):
    for k, v in LARG.items(): m = m.replace(k, 'x' * v)
    return len(m)


def enrouler(t, w=18):
    """coupe en lignes de 18 ; insécable avant ! ? : ; »"""
    t = re.sub(r' ([!?:;»%])', '\u00a0\\1', t.strip()); t = t.replace('« ', '«\u00a0')
    l, c = [], ''
    for m in t.split(' '):
        if not m: continue
        if mesure((c + ' ' + m) if c else m) <= w: c = (c + ' ' + m) if c else m
        else:
            assert mesure(m) <= w, ('mot trop long', m)
            if c: l.append(c)
            c = m
    if c: l.append(c)
    return [x.replace('\u00a0', ' ') for x in l]


INTERDITS = set()
def texte_asm(lab, t, fin='done'):
    o = [f'{lab}:']
    pages = []
    for par in t.split('\n\n') if '\n\n' in t else t.split('|'):
        ls = []
        for brut in par.split('\n'): ls += enrouler(brut)
        pages += [ls[i:i + 2] for i in range(0, len(ls), 2)]
    for i, pg in enumerate(pages):
        for j, l in enumerate(pg):
            for ch in re.sub(r'<\w+>', '', l):
                if ch not in CHARS: INTERDITS.add(ch)
            o.append(f'\t{"text" if i == j == 0 else ("para" if j == 0 else "line")} "{l}"')
        if i + 1 < len(pages): o.append('')
    return o + [f'\t{fin}', '']


CHARS = set("ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789():;[]'-?!.&é→▷▶▼♂¥×/,♀… àâçèêëîïôùöüûœÉÀÈÊÇÔÛÂÎ«»§°+%äŒ")


# ---------------------------------------------------------------- scripts
class Script:
    """Accumule les lignes d'un script et ses textes."""

    def __init__(s, carte, nom):
        s.c, s.nom, s.n = carte, nom, 0
        s.lignes, s.textes, s.ouvert = [f'{nom}:'], [], False

    def lab(s, p='L'):
        s.n += 1
        return f'.{p}{s.n}'

    def txt(s, t, fin='done'):
        s.n += 1
        l = f'{s.nom}_T{s.n}'
        s.textes += texte_asm(l, t, fin)
        return l

    def a(s, *l): s.lignes += ['\t' + x for x in l]

    def ouvre(s):
        if not s.ouvert: s.a('opentext'); s.ouvert = True

    def ferme(s):
        if s.ouvert: s.a('closetext'); s.ouvert = False

    def suite(s, etapes):
        """compile une liste d'étapes ; renvoie True si elle se termine par une fin"""
        if isinstance(etapes, str): etapes = [etapes]
        for i, e in enumerate(etapes):
            if isinstance(e, str):
                s.ouvre()
                s.a(f'writetext {s.txt(e)}', 'waitbutton')
                continue
            k, *p = e
            if k == 'fin': s.ferme(); s.a('end'); return True
            elif k == 'asm':
                s.ferme() if p[0].startswith('!') else None
                s.a(*p[0].lstrip('!').split('\n'))
            elif k == 'oui':
                s.ouvre(); non, bout = s.lab('non'), s.lab('bout')
                s.a(f'writetext {s.txt(p[0])}', 'yesorno', f'iffalse {non}')
                s._branche(p[1], bout); s.lignes.append(f'{non}:'); s.ouvert = True
                s._branche(p[2] if len(p) > 2 else [], bout, True); s.lignes.append(f'{bout}:')
            elif k in ('si', 'sibadges', 'siobjet', 'sicapture'):
                if k == 'si': t = [f'checkevent {ev(p[0])}', 'iffalse {}']
                elif k == 'sibadges': t = ['readvar VAR_BADGES', f'ifless {p[0]}, {{}}']
                elif k == 'siobjet': t = [f'checkitem {p[0]}', 'iffalse {}']
                else: t = ['readvar VAR_DEXCAUGHT', f'ifless {p[0]}, {{}}']
                av = s.ouvert; non, bout = s.lab('non'), s.lab('bout')
                s.a(*[x.format(non) for x in t]); s._branche(p[1], bout); s.lignes.append(f'{non}:'); s.ouvert = av
                s._branche(p[2] if len(p) > 2 else [], bout, True); s.lignes.append(f'{bout}:')
            elif k == 'menu':          # question, [(choix, étapes)...]
                s.ouvre(); m = s.lab('Menu'); bout = s.lab('bout'); labs = [s.lab('c') for _ in p[1]]
                w = max(mesure(c[0]) for c in p[1]) + 3; h = len(p[1]) * 2 + 1
                s.a(f'writetext {s.txt(p[0])}', f'loadmenu {s.nom}{m[1:]}', 'verticalmenu', 'closewindow')
                s.a(*[f'ifequal {i + 1}, {l}' for i, l in enumerate(labs)], f'sjump {labs[-1]}')
                s.textes += [f'{s.nom}{m[1:]}:', '\tdb MENU_BACKUP_TILES', f'\tmenu_coords {max(0, 19 - w)}, {max(0, 11 - h)}, 19, 11', '\tdw .D', '\tdb 1', '.D:', '\tdb STATICMENU_CURSOR', f'\tdb {len(p[1])}'] + [f'\tdb "{c[0]}@"' for c in p[1]] + ['']
                for l, c in zip(labs, p[1]):
                    s.lignes.append(f'{l}:'); s.ouvert = True; s._branche(c[1], bout)
                s.lignes.append(f'{bout}:')
            elif k == 'mets': s.a(f'setevent {ev(p[0])}')
            elif k == 'ote': s.a(f'clearevent {ev(p[0])}')
            elif k == 'donne':
                s.ouvre(); s.a(f'verbosegiveitem {p[0]}' + (f', {p[1]}' if len(p) > 1 else ''))
            elif k == 'reprends': s.a(f'takeitem {p[0]}')
            elif k == 'argent': s.a(f'givemoney YOUR_MONEY, {p[0]}')
            elif k == 'donnemon':
                s.ouvre(); s.a(f'writetext {s.txt("<PLAYER> reçoit " + p[0] + " !")}', 'playsound SFX_CAUGHT_MON', 'waitsfx', 'promptbutton', f'givepoke {p[0]}, {p[1]}' + (f', {p[2]}' if len(p) > 2 else ''))
            elif k == 'combat':        # classe, numéro, texte de victoire, (texte de défaite)
                s.ferme(); perd = len(p) > 3
                s.a(f'winlosstext {s.txt(p[2])}, {s.txt(p[3]) if perd else 0}', f'loadtrainer {p[0]}, {p[1]}')
                if perd: s.a('loadvar VAR_BATTLETYPE, BATTLETYPE_CANLOSE')
                s.a('startbattle', *(['dontrestartmapmusic', 'reloadmap'] if perd else ['reloadmapafterbattle']))
            elif k == 'sauvage':
                s.ferme(); s.a(f'loadwildmon {p[0]}, {p[1]}', *(['loadvar VAR_BATTLETYPE, BATTLETYPE_FORCEITEM'] if False else []), 'startbattle', 'reloadmapafterbattle')
            elif k == 'disparait': s.ferme(); s.a(f'disappear {s.c.obj(p[0])}')
            elif k == 'apparait': s.a(f'appear {s.c.obj(p[0])}')
            elif k == 'bouge':
                s.ferme(); l = f'{s.nom}_M{s.n}'; s.n += 1; mv = []
                for x in p[1].split():
                    q = re.match(r'(\d*)([a-zA-Z]+)', x); d = {'h': 'UP', 'b': 'DOWN', 'g': 'LEFT', 'd': 'RIGHT'}
                    mv += [('\tturn_head ' + d[q[2][1]]) if q[2][0] == 't' and len(q[2]) == 2 else '\tstep ' + d[q[2]]] * int(q[1] or 1)
                s.textes += [f'{l}:'] + mv + ['\tstep_end', '']
                s.a(f'applymovement {"PLAYER" if p[0] == "joueur" else s.c.obj(p[0])}, {l}')
            elif k == 'tourne': s.a(f'turnobject {"PLAYER" if p[0] == "joueur" else s.c.obj(p[0])}, {dict(h="UP", b="DOWN", g="LEFT", d="RIGHT")[p[1]]}')
            elif k == 'emote': s.ferme(); s.a(f'showemote EMOTE_SHOCK, {"PLAYER" if p[0] == "joueur" else s.c.obj(p[0])}, 15')
            elif k == 'pause': s.a(f'pause {p[0]}')
            elif k == 'son': s.a(f'playsound {p[0]}')
            elif k == 'musique': s.a(f'playmusic {p[0]}')
            elif k == 'cri': s.a(f'cry {p[0]}')
            elif k == 'image': s.ouvre(); s.a(f'pokepic {p[0]}', f'cry {p[0]}', 'waitbutton', 'closepokepic')
            elif k == 'soin': s.ferme(); s.a('special FadeOutToWhite', 'playmusic MUSIC_HEAL', 'special HealParty', 'pause 60', 'special FadeInFromWhite', 'special RestartMapMusic')
            elif k == 'warp': s.ferme(); s.a(f'warp {const(p[0])}, {p[1]}, {p[2]}'); s.a('end'); return True
            elif k == 'badge':
                s.ouvre(); s.a(f'writetext {s.txt("<PLAYER> reçoit la compétence " + p[1] + " !")}', 'playsound SFX_GET_BADGE', 'waitsfx', f'setflag {p[0]}', 'promptbutton')
            elif k == 'face': s.a('faceplayer')
            else: raise ValueError(e)
        return False

    def _branche(s, et, bout, dernier=False):
        if not s.suite(et): s.ferme(); (None if dernier else s.a(f'sjump {bout}'))
        s.ouvert = False


# ------------------------------------------------------------------ cartes
def sans_accent(t):
    """le bandeau de nom de lieu n'a que les majuscules simples"""
    import unicodedata
    return ''.join(c for c in unicodedata.normalize('NFD', t) if not unicodedata.combining(c))


def const(n):
    return 'PK_' + re.sub(r'(?<=[a-z0-9])(?=[A-Z])', '_', n).upper()


class Carte:
    def __init__(s, nom, titre, jeu, w, h, fond='.', env='INDOOR', musique='MUSIC_NONE', zone='INT', bord=None, tileset=None, pal='PALETTE_DAY'):
        assert w % 2 == 0 and h % 2 == 0, nom
        s.nom, s.titre, s.jeu, s.w, s.h, s.env, s.musique, s.zone, s.pal = nom, titre, jeu, w, h, env, musique, zone, pal
        s.g = [[fond] * w for _ in range(h)]
        s.fond, s.bord = fond, bord or (' ' if jeu in ('pk_interieur', 'pk_pyramide') else fond)
        s.tileset = tileset or jeu
        s.objs, s.noms, s.warps, s.idw, s.bg, s.coord, s.scripts, s.marts = [], {}, [], {}, [], [], [], []
        s.liens, s.rencontres, s.rappel, s.nt = {}, None, None, 0
        CARTES[nom] = s; ORDRE.append(nom)

    # ---- terrain
    def r(s, x, y, w, h, c):
        for j in range(y, y + h):
            for i in range(x, x + w):
                if 0 <= i < s.w and 0 <= j < s.h: s.g[j][i] = c
        return s

    def cadre(s, c, e=1):
        s.r(0, 0, s.w, e, c).r(0, s.h - e, s.w, e, c).r(0, 0, e, s.h, c); return s.r(s.w - e, 0, e, s.h, c)

    def route(s, c, e, *pts):
        """ligne brisée d'épaisseur e"""
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            s.r(min(x0, x1), min(y0, y1), abs(x1 - x0) + e, abs(y1 - y0) + e, c)
        return s

    def art(s, x, y, t):
        for j, l in enumerate(t.strip('\n').split('\n')):
            for i, k in enumerate(l):
                if k != '?': s.g[y + j][x + i] = k
        return s

    def tampon(s, n, x, y):
        t = tuiles.JEUX[s.jeu][1][n]
        for j in range(t.ch):
            for i in range(t.cw): s.g[y + j][x + i] = (n, i, j)
        return s

    def semer(s, c, n, x, y, w, h, graine=1, sur=None):
        al = random.Random(s.nom + str(graine)); sur = sur or s.fond
        lib = [(i, j) for j in range(y, y + h) for i in range(x, x + w) if s.g[j][i] == sur]
        al.shuffle(lib)
        for i, j in lib[:n]: s.g[j][i] = c
        return s

    def var(s):
        """petites variations du sol, par blocs entiers pour ménager la limite de 256 blocs"""
        al = random.Random(s.nom); MOTIFS = [',...', '..,.', '.,,.', '*..,', '...*']
        if not s.jeu.startswith('pk_dehors'): return s
        for j in range(0, s.h, 2):
            for i in range(0, s.w, 2):
                if all(s.g[j + b][i + a] == '.' for a in (0, 1) for b in (0, 1)) and al.random() < .4:
                    m = al.choice(MOTIFS)
                    for k in range(4): s.g[j + k // 2][i + k % 2] = m[k]
        return s

    # ---- contenu
    def obj(s, n): return f'{const(s.nom)}_{n.upper()}'

    def warp(s, x, y, dest, iddest, id=None):
        s.warps.append((x, y, dest, iddest)); s.idw[id or f'w{len(s.warps)}'] = len(s.warps); return s

    def _script(s, etapes, base, face=False):
        s.nt += 1
        sc = Script(s, f'{s.nom}{base}{s.nt}')
        if face: sc.a('faceplayer')
        if not sc.suite(etapes): sc.ferme(); sc.a('end')
        s.scripts += sc.lignes + [''] + sc.textes
        return sc.nom

    def pnj(s, x, y, sprite, etapes, mouv='bas', id=None, pal=0, si=None, rx=0, ry=0):
        """si : événement qui CACHE l'objet quand il est mis"""
        M = dict(bas='STANDING_DOWN', haut='STANDING_UP', gauche='STANDING_LEFT', droite='STANDING_RIGHT', erre='WANDER', tourne='SPINRANDOM_SLOW', gd='WALK_LEFT_RIGHT', hb='WALK_UP_DOWN', fixe='STILL')
        n = id or f'obj{len(s.objs)}'
        s.noms[n] = len(s.objs); s.degage(x, y)
        if mouv in ('erre', 'gd', 'hb'): rx, ry = rx or (0 if mouv == 'hb' else 2), ry or (0 if mouv == 'gd' else 2)
        scr = s._script(etapes, 'Pnj', mouv != 'fixe')
        s.objs.append(f'\tobject_event {x}, {y}, SPRITE_PK_{sprite.upper()}, SPRITEMOVEDATA_{M[mouv]}, {rx}, {ry}, -1, -1, {("PAL_NPC_" + pal) if pal else 0}, OBJECTTYPE_SCRIPT, 0, {scr}, {ev(si) if si else -1}')
        return s

    def juriste(s, x, y, sprite, dir, vue, classe, num, vu, battu, apres, pal=0, si=None):
        s.nt += 1; n = f'{s.nom}Jur{s.nt}'; s.degage(x, y)
        s.noms[f'obj{len(s.objs)}'] = len(s.objs)
        s.scripts += [f'{n}:', f'\ttrainer {classe}, {num}, {ev("BATTU_" + classe + str(num))}, {n}_Vu, {n}_Battu, 0, .Apres', '.Apres:', '\tendifjustbattled', '\topentext', f'\twritetext {n}_Apres', '\twaitbutton', '\tclosetext', '\tend', '']
        s.scripts += texte_asm(n + '_Vu', vu) + texte_asm(n + '_Battu', battu) + texte_asm(n + '_Apres', apres)
        D = dict(h='STANDING_UP', b='STANDING_DOWN', g='STANDING_LEFT', d='STANDING_RIGHT', t='SPINRANDOM_SLOW')
        s.objs.append(f'\tobject_event {x}, {y}, SPRITE_PK_{sprite.upper()}, SPRITEMOVEDATA_{D[dir]}, 0, 0, -1, -1, {("PAL_NPC_" + pal) if pal else 0}, OBJECTTYPE_TRAINER, {vue}, {n}, {ev(si) if si else -1}')
        JURISTES_VUS.add((classe, num)); return s

    def objet(s, x, y, item, q=1):
        s.degage(x, y); n = f'{s.nom}Obj{len(s.objs)}'; s.noms[f'obj{len(s.objs)}'] = len(s.objs)
        s.scripts += [f'{n}:', f'\titemball {item}, {q}', '']
        s.objs.append(f'\tobject_event {x}, {y}, SPRITE_PK_LIVRE, SPRITEMOVEDATA_STILL, 0, 0, -1, -1, 0, OBJECTTYPE_ITEMBALL, 0, {n}, {ev(f"{s.nom}_objet{len(s.objs)}")}'); return s

    def norme(s, x, y, rang, texte, id):
        """acte normatif qui barre la route : abrogeable si l'on a la compétence"""
        NOM = {1: 'un arrêté', 2: 'une loi', 3: 'un traité', 4: 'une constitution', 5: 'une coutume'}
        e = f'abroge_{s.nom}_{id}'
        return s.pnj(x, y, 'norme', [f"C'est {NOM[rang]}. | {texte}", ('sibadges', rang, [('oui', "Tu es compétent. Abroger ?", [('son', 'SFX_WARP_TO'), "Abrogé ! La voie est libre.", ('mets', e), ('disparait', id)], [])],
                                                     [f"Tu n'as pas la compétence pour l'abroger ({rang} requise{'s' if rang > 1 else ''})."])], 'fixe', id, si=e)

    def lire(s, x, y, etapes): s.bg.append(f'\tbg_event {x}, {y}, BGEVENT_READ, {s._script(etapes, "Lire")}'); return s
    def panneau(s, x, y, t): s.g[y][x] = 'p'; return s.lire(x, y, t)
    def cache(s, x, y, item):
        n = f'{s.nom}Cache{len(s.bg)}'; s.scripts += [f'{n}:', f'\thiddenitem {item}, {ev(n)}', '']; s.bg.append(f'\tbg_event {x}, {y}, BGEVENT_ITEM, {n}'); return s

    def pas(s, xs, ys, etapes, evt=None):
        """script déclenché en marchant ; evt : ne se rejoue pas une fois mis"""
        if evt: etapes = [('si', evt, [('fin',)])] + etapes
        l = s._script(etapes, 'Pas')
        for x in xs:
            for y in ys: s.coord.append(f'\tcoord_event {x}, {y}, -1, {l}')
        return s

    def relie(s, d, autre, dec=0): s.liens[d] = (autre, dec); return s
    def sauvages(s, taux, jour, nuit=None): s.rencontres = (taux, jour, nuit or jour); return s
    def entree(s, asm): s.rappel = asm; return s

    def degage(s, x, y):
        """retire l'arbre semé au hasard là où se tient quelqu'un"""
        if s.g[y][x] in ('T', 'S'): s.g[y][x] = s.fond

    # ---- sortie
    def script_asm(s):
        o = ['\tobject_const_def'] + [f'\tconst {s.obj(n)}' for n, _ in sorted(s.noms.items(), key=lambda x: x[1])] + ['', f'{s.nom}_MapScripts:', '\tdef_scene_scripts', '', '\tdef_callbacks']
        if s.rappel: o += [f'\tcallback MAPCALLBACK_NEWMAP, {s.nom}Entree', '', f'{s.nom}Entree:'] + ['\t' + l for l in s.rappel.split('\n')] + ['\tendcallback']
        o += [''] + s.scripts + [f'{s.nom}_MapEvents:', '\tdb 0, 0 ; filler', '', '\tdef_warp_events']
        for x, y, d, i in s.warps:
            assert d in CARTES, (s.nom, d); assert i in CARTES[d].idw, (s.nom, '->', d, i)
            o.append(f'\twarp_event {x}, {y}, {const(d)}, {CARTES[d].idw[i]}')
        o += ['', '\tdef_coord_events'] + s.coord + ['', '\tdef_bg_events'] + s.bg + ['', '\tdef_object_events'] + s.objs
        assert len(s.objs) <= 15, (s.nom, len(s.objs))
        return '\n'.join(o) + '\n'


JURISTES_VUS = set()
ZONES = ['BOURG', 'TEXTO', 'FORET', 'GROTIUS', 'TOLOSA', 'NORD', 'UPSAL', 'VIENNE', 'INT', 'DONJON']
TOITS = {'BOURG': ((20, 14, 9), (13, 8, 6)), 'TEXTO': ((14, 17, 27), (6, 8, 19)), 'FORET': ((15, 22, 10), (7, 13, 6)), 'GROTIUS': ((12, 22, 26), (4, 12, 18)), 'TOLOSA': ((29, 15, 14), (19, 6, 8)),
         'NORD': ((20, 22, 27), (11, 13, 20)), 'UPSAL': ((29, 22, 8), (21, 11, 4)), 'VIENNE': ((22, 15, 27), (12, 6, 18)), 'INT': ((21, 21, 21), (11, 11, 11)), 'DONJON': ((21, 21, 21), (11, 11, 11))}
FIXES = ('livre', 'norme', 'sceau', 'tract')
DEHORS_SPR = ['rival', 'etudiant', 'doctorante', 'professeur', 'avocate', 'huissier', 'exception', 'vieux', 'marin', 'livre', 'norme', 'sceau', 'tract']


def tout(racine):
    global R
    R = racine
    import monde
    from personnages import PERSOS
    # --- tilesets
    jeux = {n: tuiles.Jeu(n) for n in tuiles.JEUX}
    for n, j in jeux.items():
        c0 = {'pk_dehors': 'T', 'pk_dehors2': 'T', 'pk_interieur': ' ', 'pk_pyramide': ' '}[n]
        j.blocs[('vide',)] = 0; j.bl.append((c0,) * 4)      # bloc 0 réservé au bord
    maps = [CARTES[n] for n in ORDRE]
    for c in maps:
        if c.nom in monde.NORD: c.jeu = c.tileset = 'pk_dehors2'
    # deux cartes reliées mais de tilesets différents partagent les blocs visibles de part et d'autre
    for c in maps:
        for d, (a, _) in c.liens.items():
            a = CARTES[a]
            if a.jeu != c.jeu and c.jeu == 'pk_dehors':
                for m, lig in ((c, range(0, 8) if d == 'north' else range(c.h - 8, c.h)), (a, range(a.h - 8, a.h) if d == 'north' else range(0, 8))):
                    for y in lig[::2]:
                        for x in range(0, m.w, 2):
                            k = (m.g[y][x], m.g[y][x + 1], m.g[y + 1][x], m.g[y + 1][x + 1])
                            if k not in jeux[c.jeu].blocs: jeux[c.jeu].bloc(k); jeux[a.jeu].bloc(k)
    bordures = {}
    for c in maps:
        j = jeux[c.jeu]; b = bytearray()
        for y in range(0, c.h, 2):
            for x in range(0, c.w, 2):
                b.append(j.bloc((c.g[y][x], c.g[y][x + 1], c.g[y + 1][x], c.g[y + 1][x + 1])))
        bordures[c.nom] = j.bloc((c.bord,) * 4)
        open(f'{R}/maps/{c.nom}.blk', 'wb').write(b)
    for n, j in jeux.items(): j.ecrire(R)
    print('blocs :', {n: len(j.bl) for n, j in jeux.items()})
    noms = [('PK_DEHORS', 'pk_dehors'), ('PK_DEHORS2', 'pk_dehors2'), ('PK_INTERIEUR', 'pk_interieur'), ('PK_PYRAMIDE', 'pk_pyramide'), ('PK_BU', 'pk_interieur')]
    T = lambda n: 'TilesetPk' + n[3:].title()
    s = lit('constants/tileset_constants.asm')
    s = s.replace('DEF NUM_TILESETS', ''.join(f'\tconst TILESET_{n}\n' for n, _ in noms) + 'DEF NUM_TILESETS'); ecrit('constants/tileset_constants.asm', s)
    s = lit('data/tilesets.asm')
    s = s.replace('\tassert_table_length NUM_TILESETS', ''.join(f'\tdba {T(f.upper())}GFX, {T(f.upper())}Meta, {T(f.upper())}Coll\n\tdw {"TilesetPkAnim" if f.startswith("pk_dehors") else "TilesetPkSansAnim"}\n\tdw NULL\n\tdw {T(f.upper())}PalMap\n' for n, f in noms) + '\tassert_table_length NUM_TILESETS'); ecrit('data/tilesets.asm', s)
    s = lit('gfx/tileset_palette_maps.asm')
    ecrit('gfx/tileset_palette_maps.asm', s + ''.join(f'\n{T(f.upper())}PalMap:\nINCLUDE "gfx/tilesets/{f}_palette_map.asm"\n' for f in jeux))
    s = lit('gfx/tilesets.asm')
    ecrit('gfx/tilesets.asm', s + ''.join(f'\n\nSECTION "Tileset {f}", ROMX\n\n{T(f.upper())}GFX::\nINCBIN "gfx/tilesets/{f}.2bpp.lz"\n\n{T(f.upper())}Meta::\nINCBIN "data/tilesets/{f}_metatiles.bin"\n\n{T(f.upper())}Coll::\nINCLUDE "data/tilesets/{f}_collision.asm"\n' for f in jeux))
    # eau : la tuile d'eau défile
    s = lit('data/tileset_anims.asm')
    ecrit('data/tileset_anims.asm', s + '\nTilesetPkAnim:\nTilesetPkSansAnim:\n' + '\ttileframe WaitTileAnimation\n' * 7 + '\ttileframe StandingTileFrame8\n\ttileframe DoneTileAnimation\n')
    # --- constantes
    s = lit('constants/map_constants.asm')
    bloc = ''
    for z in ZONES:
        bloc += f'\n\tnewgroup PK_{z}\n' + ''.join(f'\tmap_const {const(c.nom)}, {c.w // 2}, {c.h // 2}\n' for c in maps if c.zone == z) + '\tendgroup\n'
    ecrit('constants/map_constants.asm', s.replace('DEF NUM_MAP_GROUPS', bloc + '\nDEF NUM_MAP_GROUPS'))
    # --- lieux
    titres = []
    for c in maps:
        if c.titre not in titres: titres.append(c.titre)
    s = lit('data/maps/landmarks.asm'); etq = re.findall(r'^\tlandmark\s+-?\d+,\s*-?\d+, (\w+)', s, re.M)
    ids = re.findall(r'^\tconst (LANDMARK_\w+)', lit('constants/landmark_constants.asm'), re.M)
    lieu = {}
    for i, t in enumerate(titres):
        e = etq[i + 1]; lieu[t] = ids[i + 1]
        s, n = re.subn(rf'^{e}:(\s+)db "[^"]*"', lambda m: f'{e}:{m[1]}db "{sans_accent(t)}@"', s, flags=re.M); assert n
    ecrit('data/maps/landmarks.asm', s)
    # --- tables des cartes
    s = lit('data/maps/maps.asm')
    tete = s[:s.index('MapGroupPointers::')]
    o = tete + 'MapGroupPointers::\n\ttable_width 2\n' + '\tdw MapGroup_PkBOURG ; ancien groupe\n' * 26 + ''.join(f'\tdw MapGroup_Pk{z}\n' for z in ZONES) + '\tassert_table_length NUM_MAP_GROUPS\n\n'
    for z in ZONES:
        o += f'MapGroup_Pk{z}:\n\ttable_width MAP_LENGTH\n' + ''.join(f'\tmap {c.nom}, TILESET_{c.tileset.upper()}, {c.env}, {lieu[c.titre]}, {c.musique}, FALSE, {c.pal}, FISHGROUP_SHORE\n' for c in maps if c.zone == z) + f'\tassert_table_length NUM_PK_{z}_MAPS\n\n'
    ecrit('data/maps/maps.asm', o)
    s = lit('data/maps/attributes.asm'); s = s[:s.index('\tmap_attributes ')]
    for c in maps:
        s += f'\tmap_attributes {c.nom}, {const(c.nom)}, ${bordures[c.nom]:02x}\n'
        for d in ('north', 'south', 'west', 'east'):
            if d in c.liens: a, k = c.liens[d]; s += f'\tconnection {d}, {a}, {const(a)}, {k}\n'
        s += '\n'
    ecrit('data/maps/attributes.asm', s)
    ecrit('data/maps/blocks.asm', 'SECTION "Pokelsen Blocs", ROMX\n\n' + ''.join(f'{c.nom}_Blocks:\n\tINCBIN "maps/{c.nom}.blk"\n\n' for c in maps) + 'ENDSECTION\n')
    o = ''
    for c in maps:
        ecrit(f'maps/{c.nom}.asm', c.script_asm()); o += f'SECTION "Carte {c.nom}", ROMX\n\nINCLUDE "maps/{c.nom}.asm"\n\n'
    # étiquettes que le moteur cite encore mais que plus rien n'appelle
    o += 'SECTION "Vestiges", ROMX\n\n' + ''.join(f'{x}::\n' for x in ('WateredWeirdTreeScript', 'CardKeySlotScript', 'BasementDoorScript', 'PlayersHouseDoll1Script', 'RuinsOfAlphAerodactylChamber_MapAttributes', 'RuinsOfAlphKabutoChamber_MapAttributes')) + '\tend\n\n'
    o += ''.join(f'DEF {x} EQU 0\nEXPORT {x}\n' for x in ('SCENE_MAHOGANYTOWN_NOOP', 'SCENE_ROUTE36NATIONALPARKGATE_NOOP', 'SCENE_ROUTE35NATIONALPARKGATE_NOOP')) + '\n'
    ecrit('data/maps/scripts.asm', o + 'ENDSECTION\n')
    s = lit('layout.link'); ecrit('layout.link', re.sub(r'\t"Map (Scripts|Blocks) \d+"\n', '', s))
    if INTERDITS: print('CARACTÈRES ABSENTS DE LA POLICE :', INTERDITS)
    # --- événements
    s = lit('constants/event_flags.asm')
    ecrit('constants/event_flags.asm', s + '\n; Pokélsen (place des anciens dresseurs)\n' + ''.join(f'DEF EVENT_PK_{n} EQU {EVT_BASE + i}\n' for n, i in EVTS.items())); assert len(EVTS) < 900
    print('événements :', len(EVTS), ' cartes :', len(maps))
    s = lit('engine/events/std_scripts.asm')
    a = s.index('InitializeEventsScript:'); b = s.index('AskNumber1MScript:')
    s = s[:a] + 'InitializeEventsScript:\n' + ''.join(f'\tsetevent {ev(e)}\n' for e in monde.CACHES_AU_DEPART) + '\tsetevent EVENT_INITIALIZED_EVENTS\n\tendcallback\n\n' + s[b:]
    ecrit('engine/events/std_scripts.asm', s)
    # --- toits et sprites d'extérieur
    s = lit('data/maps/roofs.asm'); ecrit('data/maps/roofs.asm', re.sub(r'(\tdb [^\n]+\n)(?=\tassert_table_length)', lambda m: m[1] + '\tdb -1\n' * len(ZONES), s, count=1))
    s = lit('data/maps/sgb_roof_pal_inds.asm'); ecrit('data/maps/sgb_roof_pal_inds.asm', re.sub(r'(\tdb [^\n]+\n)(?=\tassert_table_length)', lambda m: m[1] * (1 + len(ZONES)), s, count=1))
    f = lambda c: '%02d,%02d,%02d' % c; nuit = lambda c: tuple(int(v * .45) + (3 if i == 2 else 0) for i, v in enumerate(c))
    s = lit('gfx/tilesets/roofs.pal')
    ecrit('gfx/tilesets/roofs.pal', s.rstrip('\n') + '\n' + ''.join(f'\n; {z}\n\tRGB {f(TOITS[z][0])}, {f(TOITS[z][1])} ; morn/day\n\tRGB {f(nuit(TOITS[z][0]))}, {f(nuit(TOITS[z][1]))} ; nite\n' for z in ZONES))
    s = lit('data/maps/outdoor_sprites.asm')
    s = s.replace('\tassert_table_length NUM_MAP_GROUPS', '\tdw PkSprites\n' * len(ZONES) + '\tassert_table_length NUM_MAP_GROUPS')
    l = (DEHORS_SPR * 3)[:23]
    ecrit('data/maps/outdoor_sprites.asm', s + '\nPkSprites:\n' + ''.join(f'\tdb SPRITE_PK_{x.upper()}\n' for x in l))
    s = lit('constants/sprite_constants.asm'); tous = list(PERSOS) + list(FIXES)
    k = re.search(r'^DEF NUM_OVERWORLD_SPRITES', s, re.M).start()
    ecrit('constants/sprite_constants.asm', s[:k] + ''.join(f'\tconst SPRITE_PK_{x.upper()}\n' for x in tous) + s[k:])
    s = lit('data/sprites/sprites.asm')
    from personnages import FIXES as FX
    ecrit('data/sprites/sprites.asm', s.replace('\tassert_table_length NUM_OVERWORLD_SPRITES', ''.join(f'\toverworld_sprite Pk{x.title()}SpriteGFX, 12, WALKING_SPRITE, PAL_OW_{PERSOS[x][2]}\n' for x in PERSOS) + ''.join(f'\toverworld_sprite Pk{x.title()}SpriteGFX, 4, STILL_SPRITE, PAL_OW_{FX[x][1]}\n' for x in FIXES) + '\tassert_table_length NUM_OVERWORLD_SPRITES').replace('overworld_sprite ChrisSpriteGFX', 'overworld_sprite PkHerosSpriteGFX').replace('overworld_sprite KrisSpriteGFX', 'overworld_sprite PkHerosSpriteGFX'))
    s = lit('gfx/sprites.asm'); ecrit('gfx/sprites.asm', s + '\n\nSECTION "Sprites Pokelsen", ROMX\n\n' + ''.join(f'Pk{x.title()}SpriteGFX:: INCBIN "gfx/sprites/pk_{x}.2bpp"\n' for x in tous))
    # --- réapparition
    s = lit('data/maps/spawn_points.asm'); l = s.split('\n'); k = [i for i, x in enumerate(l) if x.startswith('\tspawn ') and 'N_A' not in x]
    n_ = ['PALLET', 'VIRIDIAN', 'PEWTER', 'CERULEAN', 'ROCK_TUNNEL', 'VERMILION', 'LAVENDER', 'SAFFRON', 'CELADON', 'FUCHSIA', 'CINNABAR', 'INDIGO']
    pts = monde.REAPPARITIONS
    for i, q in enumerate(k): m, x, y = pts[min(i, len(pts) - 1)] if i != 14 else pts[2]; l[q] = f'\tspawn {const(m)}, {x}, {y}'
    ecrit('data/maps/spawn_points.asm', '\n'.join(l))
    # --- rencontres
    o = 'JohtoGrassWildMons:\n'
    for c in maps:
        if c.rencontres:
            t, j, n = c.rencontres; o += f'\n\tdef_grass_wildmons {const(c.nom)}\n\tdb {t} percent, {t} percent, {t} percent\n'
            for q in (j, j, n):
                assert len(q) == 7, c.nom; o += ''.join(f'\tdb {lv}, {m}\n' for m, lv in q)
            o += '\tend_grass_wildmons\n'
    s = lit('data/wild/johto_grass.asm'); ecrit('data/wild/johto_grass.asm', o + '\n\tdb -1 ; end\n')
    for p in ('kanto_grass', 'swarm_grass', 'johto_water', 'kanto_water', 'swarm_water'):
        s = lit(f'data/wild/{p}.asm'); lab = re.search(r'^\w+:', s, re.M)[0]; ecrit(f'data/wild/{p}.asm', lab + '\n\tdb -1 ; end\n')
    # --- librairies
    s = lit('data/items/marts.asm'); lm = re.findall(r'^\tdw (Mart\w+)', s, re.M); mc = re.findall(r'^\tconst (MART_\w+)', lit('constants/mart_constants.asm'), re.M)
    s = s[:s.index('MartCherrygrove:')]
    for i, e in enumerate(lm):
        it = monde.LIBRAIRIES[min(i, len(monde.LIBRAIRIES) - 1)]; s += f'{e}:\n\tdb {len(it)}\n' + ''.join(f'\tdb {x}\n' for x in it) + '\tdb -1\n\n'
    ecrit('data/items/marts.asm', s + 'DefaultMart:\n\tdb 1\n\tdb POTION\n\tdb -1\n')
    import juristes_data; juristes_data.tout(R, JURISTES_VUS)
