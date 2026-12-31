"""Injecte les données de Pokélsen (espèces, capacités, objets, types, police) dans l'arbre pokecrystal."""
import os
import re
import sys
import textwrap
import numpy as np
from PIL import Image

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [ICI, os.path.join(ICI, '..', 'contenu')]
import creatures
import juristes
import personnages
from capacites import M
from especes import E
from objets import O
from types_droit import TYPES, TABLE, IMMUNITES

R = None


def lit(p): return open(os.path.join(R, p), encoding='utf-8').read()


def ecrit(p, s):
    p = os.path.join(R, p)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    if not os.path.exists(p) or open(p, encoding='utf-8').read() != s:
        open(p, 'w', encoding='utf-8').write(s)


def consts(p, debut=None):
    s = lit(p)
    if debut: s = s[s.index(debut):]
    return re.findall(r'^\s*const (\w+)', s, re.M)


# ------------------------------------------------------------------ police
NEUFS = {0xba: 'à', 0xbb: 'â', 0xbc: 'ç', 0xbd: 'è', 0xbe: 'ê', 0xbf: 'ë', 0xc0: 'î', 0xc1: 'ï', 0xc2: 'ô', 0xc3: 'ù', 0xc4: 'ö', 0xc5: 'ü', 0xc6: 'û', 0xc7: 'œ',
         0xc8: 'É', 0xc9: 'À', 0xca: 'È', 0xcb: 'Ê', 0xcc: 'Ç', 0xcd: 'Ô', 0xce: 'Û', 0xcf: 'Â', 0xd0: 'Î', 0xd1: '«', 0xd2: '»', 0xd3: '§', 0xd4: '°', 0xd5: '+', 0xd6: '%', 0xd7: 'ä', 0xd8: 'Œ', 0xf0: '¥'}
ACC = {'`': ['..##....', '....##..'], '^': ['...##...', '..#..#..'], '"': ['..#..#..', '........'], "'": ['....##..', '..##....']}
BASE = {'à': 'a`', 'â': 'a^', 'è': 'e`', 'ê': 'e^', 'ë': 'e"', 'ô': 'o^', 'ù': 'u`', 'ö': 'o"', 'ü': 'u"', 'û': 'u^', 'ä': 'a"'}
MAINS = {
    'ç': '........|........|..#####.|.#......|.#......|.#......|..#####.|....##..', 'î': '...##...|..#..#..|........|...#....|...#....|...#....|...#....|........',
    'ï': '..#..#..|........|...#....|...#....|...#....|...#....|...#....|........', 'œ': '........|........|.##.##..|#..#..#.|#..####.|#..#....|.##.##..|........',
    'É': '...##...|..#.....|#######.|#.......|#####...|#.......|#######.|........', 'È': '..##....|....#...|#######.|#.......|#####...|#.......|#######.|........',
    'Ê': '...#....|..#.#...|#######.|#.......|#####...|#.......|#######.|........', 'À': '..##....|....#...|..###...|.#...#..|.#####..|#.....#.|#.....#.|........',
    'Â': '...#....|..#.#...|..###...|.#...#..|.#####..|#.....#.|#.....#.|........', 'Ç': '..####..|.#....#.|#.......|#.......|.#....#.|..####..|....#...|...#....',
    'Ô': '...#....|..#.#...|..###...|.#...#..|#.....#.|.#...#..|..###...|........', 'Û': '...#....|..#.#...|#.....#.|#.....#.|#.....#.|#.....#.|.#####..|........',
    'Î': '...#....|..#.#...|.#####..|...#....|...#....|...#....|.#####..|........', '«': '........|...#..#.|..#..#..|.#..#...|..#..#..|...#..#.|........|........',
    '»': '........|.#..#...|..#..#..|...#..#.|..#..#..|.#..#...|........|........', '§': '..###...|.#......|..###...|.#...#..|..###...|.....#..|..###...|........',
    '°': '..##....|.#..#...|..##....|........|........|........|........|........', '+': '........|...#....|...#....|.#####..|...#....|...#....|........|........',
    '%': '.##...#.|.##..#..|....#...|...#....|..#.##..|.#..##..|........|........', '¥': '...####.|..#.....|#####...|..#.....|####....|..#.....|...####.|........', 'Œ': '.######.|#..#....|#..#....|#..###..|#..#....|#..#....|.######.|........',
}


def police():
    p = R + '/gfx/font/font.png'
    im = np.array(Image.open(p).convert('L'))
    def case(c):
        y, x = divmod(c - 0x80, 16); return slice(y * 8, y * 8 + 8), slice(x * 8, x * 8 + 8)
    def dess(s): return np.array([[0 if k == '#' else 255 for k in l] for l in s], np.uint8)
    for c, k in NEUFS.items():
        if k in MAINS: g = dess(MAINS[k].split('|'))
        else:
            b, a = BASE[k]
            g = im[case(0xa0 + ord(b) - 97)].copy(); g[:2] = dess(ACC[a])
        im[case(c)] = g
    Image.fromarray(im).save(p)
    s = lit('constants/charmap.asm')
    s = re.sub(r'\n\tcharmap "(Ä|Ö|Ü|ä|ö|ü|\'d|\'l|\'m|\'r|\'s|\'t|\'v)",[^\n]*', '', s)
    s = s.replace('\tcharmap "←",', '; --- Pokélsen : français\n' + ''.join(f'\tcharmap "{k}",         ${c:02x}\n' for c, k in NEUFS.items() if k != '¥') + '\n\tcharmap "←",', 1)
    ecrit('constants/charmap.asm', s)


# ----------------------------------------------------------------- espèces
def titre(c): return c.title().replace('_', '')


def especes():
    global ESP
    ids = consts('constants/pokemon_constants.asm')
    noms = list(E)
    ESP = dict(zip(noms, ids))
    s = lit('constants/pokemon_constants.asm')
    s += '\n; Pokélsen : les Concepts occupent les premiers numéros\n' + ''.join(f'DEF {n} EQU {i}\n' for n, i in ESP.items())
    ecrit('constants/pokemon_constants.asm', s)
    # chemins : le numéro garde son étiquette, on change ce qu'elle contient
    dossiers = {}
    for n, i in ESP.items():
        for d in os.listdir(R + '/gfx/pokemon'):
            if d == i.lower(): dossiers[d] = 'pk_' + n.lower()
    assert len(dossiers) == len(E), set(i.lower() for i in ESP.values()) - set(dossiers)
    for p in ['gfx/pics.asm', 'data/pokemon/palettes.asm'] + ['gfx/pokemon/' + f for f in os.listdir(R + '/gfx/pokemon') if f.endswith('.asm')]:
        s = lit(p)
        ecrit(p, re.sub(r'gfx/pokemon/(\w+)/', lambda m: f'gfx/pokemon/{dossiers.get(m[1], m[1])}/', s))
    creatures.ecrire(R)
    s = lit('data/pokemon/names.asm').split('\n')
    k = [i for i, l in enumerate(s) if 'dname' in l]
    for j, n in enumerate(noms): s[k[j]] = f'\tdname "{n}"'
    for j in range(len(noms), 251): s[k[j]] = '\tdname "INNOMÉ"'
    ecrit('data/pokemon/names.asm', '\n'.join(s))
    # statistiques
    base, dex = lit('data/pokemon/base_stats.asm'), lit('data/pokemon/dex_entries.asm')
    evo = lit('data/pokemon/evos_attacks.asm')
    ct = ', '.join(x for x in __import__('capacites').CT)
    for n, v in E.items():
        i = ESP[n].lower()
        hp, at, de, vi, sa, sd = v['st']
        genre = 'GENDER_UNKNOWN'
        ecrit(f'data/pokemon/base_stats/pk_{n.lower()}.asm', f'''	db {n}

	db {hp:3}, {at:3}, {de:3}, {vi:3}, {sa:3}, {sd:3}
	;   coh  for  rés  cél  int  rig

	db {v['types'][0]}, {v['types'][1]} ; type
	db {v['cap']} ; catch rate
	db {v['xp']} ; base exp
	db NO_ITEM, NO_ITEM ; items
	db {genre} ; gender ratio
	db 100 ; unknown 1
	db 20 ; step cycles to hatch
	db 5 ; unknown 2
	INCBIN "gfx/pokemon/pk_{n.lower()}/front.dimensions"
	dw NULL, NULL ; unused (beta front/back pics)
	db GROWTH_MEDIUM_FAST ; growth rate
	dn EGG_NONE, EGG_NONE ; egg groups

	; tm/hm learnset
	tmhm {ct if n not in ('TUTU', 'CAVALIER') else 'REST'}
	; end
''')
        base = base.replace(f'base_stats/{i}.asm', f'base_stats/pk_{n.lower()}.asm')
        dex = dex.replace(f'dex_entries/{i}.asm', f'dex_entries/pk_{n.lower()}.asm')
        l = textwrap.wrap(v['notice'], 18, break_long_words=False)
        assert len(l) <= 6, (n, l)
        l += [''] * (6 - len(l))
        ecrit(f'data/pokemon/dex_entries/pk_{n.lower()}.asm', f'''	db "{v['cat']}@"
	dw 0, 0 ; taille et masse : sans objet pour un concept

	db   "{l[0]}"
	next "{l[1]}"
	next "{l[2]}"

	page "{l[3]}"
	next "{l[4]}"
	next "{l[5]}@"
''')
        lab = re.search(r'^(\w+)EvosAttacks:.*?\n\tdb 0 ; no more level-up moves\n', evo[evo.index(_lab(ESP[n]) + 'EvosAttacks:'):], re.S | re.M)
        blk = f'{_lab(ESP[n])}EvosAttacks:\n'
        if v['evo']: blk += f'	db EVOLVE_LEVEL, {v["evo"][0]}, {v["evo"][1]}\n'
        blk += '	db 0 ; no more evolutions\n'
        blk += ''.join(f'	db {lv}, {m}\n' for lv in sorted(v['app']) for m in v['app'][lv]) + '	db 0 ; no more level-up moves\n'
        evo = evo.replace(lab[0], blk, 1)
    ecrit('data/pokemon/base_stats.asm', base); ecrit('data/pokemon/dex_entries.asm', dex); ecrit('data/pokemon/evos_attacks.asm', evo)
    # cris : cri existant, hauteur et durée changées
    s = lit('data/pokemon/cries.asm'); lignes = s.split('\n')
    k = [i for i, l in enumerate(lignes) if l.startswith('\tmon_cry')]
    orig = {ids[j]: lignes[k[j]] for j in range(251)}
    for j, n in enumerate(noms):
        m = re.match(r'\tmon_cry (\w+),\s*(-?\$?\w+),\s*(\$?\w+)', orig[E[n]['cri']])
        lignes[k[j]] = f'\tmon_cry {m[1]}, {["$20", "$60", "-$30", "$90"][j % 4]}, {["$140", "$100", "$180", "$0c0"][j % 4]} ; {n}'
    ecrit('data/pokemon/cries.asm', '\n'.join(lignes))
    # ordres du répertoire
    for p, o in (('data/pokemon/dex_order_new.asm', noms), ('data/pokemon/dex_order_alpha.asm', sorted(noms))):
        s = lit(p); reste = [i for i in re.findall(r'^\tdb (\w+)', s, re.M) if i not in ESP.values()]
        h = s[:s.index('\tdb ')]; f = s[s.rindex('\tdb '):].split('\n', 1)[1]
        ecrit(p, h + ''.join(f'\tdb {x}\n' for x in o + reste) + f)
    # rang dans la hiérarchie des normes
    ecrit('data/pokemon/rangs.asm', '; Rang de chaque Concept : 0 hors hiérarchie, 1 règlement, 2 loi, 3 traité, 4 constitution, 5 norme fondamentale\nRangsNormatifs::\n'
          + ''.join(f'\tdb {E[n]["rang"]} ; {n}\n' for n in noms) + f'\tds 251 - {len(noms)}, 0\n')
    icones(ids)


def _lab(i):
    sp = {'NIDORAN_F': 'NidoranF', 'NIDORAN_M': 'NidoranM'}
    return sp.get(i, i.title().replace('_', ''))


def icones(ids):
    """icônes 16x16 réduites automatiquement depuis la face"""
    lut = np.array([255, 170, 85, 0], np.uint8)
    noms = list(E)
    for n in noms:
        fr = []
        for t in (0, 1):
            a = creatures.rendu(n, 0).astype(int)
            ys, xs = np.where(a > 0)
            a = a[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
            c = max(a.shape); q = np.zeros((c, c), int); q[c - a.shape[0]:, (c - a.shape[1]) // 2:(c - a.shape[1]) // 2 + a.shape[1]] = a
            sil = np.zeros((c, c), bool); m = creatures.D(0); creatures.C[n][0](m)
            mm = m.m[ys.min():ys.max() + 1, xs.min():xs.max() + 1]; sil[c - a.shape[0]:, (c - a.shape[1]) // 2:(c - a.shape[1]) // 2 + a.shape[1]] = mm
            o = np.zeros((16, 16), np.uint8)
            H = 14
            for y in range(H):
                for x in range(H):
                    z = (slice(y * c // H, max(y * c // H + 1, (y + 1) * c // H)), slice(x * c // H, max(x * c // H + 1, (x + 1) * c // H)))
                    if sil[z].mean() < .45: continue
                    v = q[z]; noir = (v == 3).mean()
                    o[y + 1 + t - (0 if t else 0), x + 1] = 3 if noir > .38 else (2 if (v == 2).mean() + noir > .45 else 1)
            # liseré : bord de silhouette en encre
            p = np.pad(o > 0, 1); inn = p[:-2, 1:-1] & p[2:, 1:-1] & p[1:-1, :-2] & p[1:-1, 2:]
            o[(o > 0) & ~inn] = 3
            fr.append(o)
        Image.fromarray(lut[np.vstack(fr)], 'L').save(f'{R}/gfx/icons/pk_{n.lower()}.png')
    s = lit('constants/icon_constants.asm')
    ecrit('constants/icon_constants.asm', s.replace('DEF NUM_ICONS EQU', ''.join(f'\tconst ICON_{n}\n' for n in noms) + 'DEF NUM_ICONS EQU'))
    s = lit('data/icon_pointers.asm')
    ecrit('data/icon_pointers.asm', s.replace('\tassert_table_length NUM_ICONS', ''.join(f'\tdw Pk{n}Icon\n' for n in noms) + '\tassert_table_length NUM_ICONS'))
    ecrit('gfx/icons.asm', lit('gfx/icons.asm') + ''.join(f'Pk{n}Icon: INCBIN "gfx/icons/pk_{n.lower()}.2bpp"\n' for n in noms))
    l = lit('data/pokemon/menu_icons.asm').split('\n'); k = [i for i, x in enumerate(l) if x.startswith('\tdb ICON')]
    for j, n in enumerate(noms): l[k[j]] = f'\tdb ICON_{n}'
    ecrit('data/pokemon/menu_icons.asm', '\n'.join(l))


# --------------------------------------------------------------- capacités
def capacites():
    ids = consts('constants/move_constants.asm')[1:]
    l = lit('data/moves/names.asm').split('\n'); k = [i for i, x in enumerate(l) if x.startswith('\tli ')]
    for j, m in enumerate(ids[:len(k)]):
        l[k[j]] = f'\tli "{M[m][0]}"' if m in M else '\tli "INNOMÉE"'
    ecrit('data/moves/names.asm', '\n'.join(l))
    s = lit('data/moves/moves.asm')
    for m, v in M.items():
        r = re.search(rf'^\tmove {m},\s*(\w+),\s*(\d+),\s*(\w+),\s*(\d+),\s*(\d+),\s*(\d+)', s, re.M); assert r, m
        eff = {'THUNDERPUNCH': 'EFFECT_NORMAL_HIT', 'ANCIENTPOWER': 'EFFECT_ALL_UP_HIT'}.get(m, r[1])
        ch = {'LICK': 20}.get(m, int(r[6]))
        s = s.replace(r[0], f'\tmove {m}, {eff}, {v[2] if v[2] is not None else r[2]}, {v[1]}, {v[3] or r[4]}, {r[5]}, {ch}')
    ecrit('data/moves/moves.asm', s)
    s = lit('data/moves/descriptions.asm')
    tab = re.findall(r'^\tdw (\w+)', s, re.M)
    for j, m in enumerate(ids[:251]):
        if m in M:
            lab = tab[j]; d = M[m][4]
            s, n = re.subn(rf'^{lab}:\n(\tdb  .*?@"\n)', lambda q: f'{lab}:\n\tdb   "{d[0]}' + (f'"\n\tnext "{d[1]}' if len(d) > 1 else '') + '@"\n', s, count=1, flags=re.S | re.M)
            assert n, lab
    ecrit('data/moves/descriptions.asm', s)


def types():
    s = lit('data/types/names.asm')
    eti = {'PSYCHIC_TYPE': 'Psychic'}
    for t, n in TYPES.items():
        s, k = re.subn(rf'^{eti.get(t, t.title())}:(\s+)db "[^"]*"', lambda m: f'{eti.get(t, t.title())}:{m[1]}db "{n}@"', s, flags=re.M); assert k, t
    ecrit('data/types/names.asm', s)
    o = ['TypeMatchups:', '; Table doctrinale : voir contenu/types_droit.py']
    for a, (fort, faible) in TABLE.items():
        o += [f'\tdb {a}, {d}, SUPER_EFFECTIVE' for d in fort] + [f'\tdb {a}, {d}, NOT_VERY_EFFECTIVE' for d in faible]
    n1, f1 = IMMUNITES[1]
    o += [f'\tdb {n1}, {f1}, NO_EFFECT ; Sollen -> Sein', '\tdb -2 ; end (with Foresight)', f'\tdb {IMMUNITES[0][0]}, {IMMUNITES[0][1]}, NO_EFFECT ; Sein -> Sollen, sauf EFFECTIVITÉ', '\tdb -1 ; end']
    ecrit('data/types/type_matchups.asm', '\n'.join(o) + '\n')
    s = lit('data/types/badge_type_boosts.asm')
    b = ['WATER', 'GRASS', 'STEEL', 'ELECTRIC', 'GHOST']
    l = s.split('\n'); k = [i for i, x in enumerate(l) if x.startswith('\tdb ')]
    for i, t in enumerate(b): l[k[i]] = f'\tdb {t}'
    ecrit('data/types/badge_type_boosts.asm', '\n'.join(l))
    # recherche par type
    ordre = list(TYPES)
    s = lit('data/types/search_strings.asm'); l = s.split('\n'); k = [i for i, x in enumerate(l) if x.startswith('\tdb "')]
    for i, t in enumerate(ordre): l[k[i + 1]] = f'\tdb "{TYPES[t].center(8)}@"'
    for i in range(len(ordre) + 1, len(k)): l[k[i]] = '\tdb "  ----  @"'
    ecrit('data/types/search_strings.asm', '\n'.join(l))
    s = lit('data/types/search_types.asm'); l = s.split('\n'); k = [i for i, x in enumerate(l) if x.startswith('\tdb ')]
    for i in range(len(k)): l[k[i]] = f'\tdb {ordre[i] if i < len(ordre) else "BIRD"}'
    ecrit('data/types/search_types.asm', '\n'.join(l))


def objets():
    s = lit('constants/item_constants.asm')
    ids = [x for x in re.findall(r'^\t(?:const|add_tm|add_hm) (\w+)', s, re.M)][1:]
    l = lit('data/items/names.asm').split('\n'); k = [i for i, x in enumerate(l) if x.startswith('\tli ')]
    d = lit('data/items/descriptions.asm'); tab = re.findall(r'^\tdw (\w+)', d, re.M)
    a = lit('data/items/attributes.asm').split('\n')
    for j, i in enumerate(ids[:len(k)]):
        if i in O:
            l[k[j]] = f'\tli "{O[i][0]}"'; de = O[i][1]
            d, n = re.subn(rf'^{tab[j]}:\n(\tdb  .*?@"\n)', lambda q: f'{tab[j]}:\n\tdb   "{de[0]}' + (f'"\n\tnext "{de[1]}' if len(de) > 1 else '') + '@"\n', d, count=1, flags=re.S | re.M)
            if not n:       # descriptions partagées
                d += f'\nPk{i}Desc:\n\tdb   "{de[0]}' + (f'"\n\tnext "{de[1]}' if len(de) > 1 else '') + '@"\n'
                q = [m.start() for m in re.finditer(r'^\tdw \w+', d, re.M)][j]; e = d.index('\n', q); d = d[:q] + f'\tdw Pk{i}Desc' + d[e:]
            if O[i][2] is not None:
                q = next(z for z, x in enumerate(a) if x.strip() == f'; {i}'); a[q + 1] = re.sub(r'item_attribute [^,]+', f'item_attribute {O[i][2]}', a[q + 1])
        elif re.match(r'(TM|HM)\d', l[k[j]].split('"')[1]):
            l[k[j]] = l[k[j]].replace('TM', 'CT').replace('HM', 'CS')
        else: l[k[j]] = '\tli "INNOMÉ"'
    ecrit('data/items/names.asm', '\n'.join(l)); ecrit('data/items/descriptions.asm', d); ecrit('data/items/attributes.asm', '\n'.join(a))


def tout(racine):
    global R
    R = racine
    police(); especes(); capacites(); types(); objets()
    juristes.ecrire(R); personnages.ecrire(R)
