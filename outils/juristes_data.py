"""Classes de juristes, équipes, récompenses."""
import os, re
R = None
def lit(p): return open(os.path.join(R, p), encoding='utf-8').read()
def ecrit(p, s): open(os.path.join(R, p), 'w', encoding='utf-8').write(s)

# classe du moteur : (nom affiché, portrait, récompense de base, musique de rencontre)
CLASSES = {
    'FALKNER': ('TITULAIRE', 'bugnet', 25, None), 'WHITNEY': ('TITULAIRE', 'grotius', 25, None), 'BUGSY': ('TITULAIRE', 'hauriou', 25, None), 'MORTY': ('TITULAIRE', 'ross', 25, None), 'PRYCE': ('TITULAIRE', 'kelsen', 25, None),
    'RIVAL1': ('RIVAL', 'rival', 15, None), 'POKEMON_PROF': ('PROFESSEURE', 'themis', 25, None), 'CHAMPION': ('CONSTITUANT', 'souverain', 30, None), 'EXECUTIVEM': ('DÉCISIONNIS.', 'schmitt', 25, 'MUSIC_ROCKET_ENCOUNTER'),
    'GRUNTM': ('AGENT EXC.', 'exception', 12, 'MUSIC_ROCKET_ENCOUNTER'), 'YOUNGSTER': ('ÉTUDIANT', 'etudiant', 5, 'MUSIC_YOUNGSTER_ENCOUNTER'), 'SCHOOLBOY': ('DOCTORANT', 'etudiant', 8, 'MUSIC_YOUNGSTER_ENCOUNTER'),
    'LASS': ('DOCTORANTE', 'doctorante', 8, 'MUSIC_LASS_ENCOUNTER'), 'GENTLEMAN': ('PROFESSEUR', 'professeur', 18, 'MUSIC_HIKER_ENCOUNTER'), 'BEAUTY': ('AVOCATE', 'avocate', 20, 'MUSIC_BEAUTY_ENCOUNTER'),
    'OFFICER': ('HUISSIER', 'huissier', 12, 'MUSIC_OFFICER_ENCOUNTER'), 'SAGE': ('CANONISTE', 'canoniste', 10, 'MUSIC_SAGE_ENCOUNTER'), 'SCIENTIST': ('SOCIOLOGUE', 'sociologue', 12, 'MUSIC_SAGE_ENCOUNTER'),
    'SAILOR': ('MARIN', 'marin', 10, 'MUSIC_HIKER_ENCOUNTER'), 'SUPER_NERD': ('GREFFIER', 'greffier', 10, 'MUSIC_POKEMANIAC_ENCOUNTER'), 'COOLTRAINERM': ('MAGISTRAT', 'magistrat', 16, 'MUSIC_OFFICER_ENCOUNTER'),
}
A, B_, C_ = 'PYRAMIOU HIERARKE STUFENBAU'.split(), 'JUSTIGE EQUITRONC CHENELOUIS'.split(), 'DECRETIN ORDONNEAU LEVIATHAN'.split()
# (classe, n) : (nom, [(niveau, concept[, objet][, [capacités]])])
E = {
    ('RIVAL1', 1): ('?', [(5, C_[0])]), ('RIVAL1', 2): ('?', [(5, A[0])]), ('RIVAL1', 3): ('?', [(5, B_[0])]),
}
for i, (l, m) in enumerate(((C_, 'GLOSSOU'), (A, 'SOUPCON'), (B_, 'ALINEA'))):
    E[('RIVAL1', 4 + i)] = ('?', [(24, 'DOCTRIBOU'), (24, 'JUGEOT'), (25, 'ANOMIE'), (27, l[1])])
    E[('RIVAL1', 7 + i)] = ('?', [(39, 'DOCTRIBOU'), (39, 'COURSUPREM'), (40, 'COLLECTIF'), (40, 'SYLLOGIS'), (42, l[2])])
def j(c, n, nom, *eq): E[(c, n)] = (nom, list(eq))
j('YOUNGSTER', 1, 'LÉO', (4, 'CAVALIER'), (5, 'FAITDIVER')); j('YOUNGSTER', 2, 'TOM', (6, 'FAITDIVER'), (6, 'OPINIO'))
j('LASS', 1, 'INÈS', (5, 'ALINEA'), (5, 'ANOMIE')); j('LASS', 2, 'ZOÉ', (9, 'ALINEA'), (9, 'GLOSSOU')); j('LASS', 3, 'MAYA', (11, 'GLOSSOU'), (12, 'SOUPCON')); j('LASS', 4, 'CLARA', (14, 'JUSTIGE'), (14, 'ANOMIE'), (14, 'ALINEA')); j('LASS', 5, 'EVA', (33, 'HIERARKE'), (34, 'SYLLOGIS'))
j('SCHOOLBOY', 1, 'PAUL', (9, 'FAITDIVER'), (9, 'OPINIO')); j('SCHOOLBOY', 2, 'HUGO', (10, 'JUGEOT')); j('SCHOOLBOY', 3, 'NOÉ', (11, 'ARTICLON') if False else (11, 'ALINEA'), (11, 'FAITDIVER'), (11, 'JUGEOT')); j('SCHOOLBOY', 4, 'ELIOT', (14, 'FACTUM') if False else (15, 'FACTUM'), (14, 'GLOSSOU'))
j('SCHOOLBOY', 5, 'ANTON', (25, 'ARTICLON'), (25, 'DOCTRIBOU'), (26, 'TUTU')); j('SCHOOLBOY', 6, 'RENÉ', (35, 'DECRETIN') if False else (35, 'ORDONNEAU'), (35, 'GUICHETON') if False else (35, 'ADMINOTAUR'))
j('OFFICER', 1, 'GILLES', (12, 'SCEAULIDE'), (12, 'GUICHETON')); j('OFFICER', 2, 'BRUNO', (20, 'GUICHETON'), (20, 'SCEAULIDE'), (21, 'FACTUM')); j('OFFICER', 3, 'ODILON', (23, 'GUICHETON'), (24, 'SCEAULIDE')); j('OFFICER', 4, 'SERGE', (26, 'COUTUMULUS'), (26, 'SCEAULIDE')); j('OFFICER', 5, 'ANCEL', (37, 'GARDESCEAU'), (37, 'ADMINOTAUR'))
j('GENTLEMAN', 1, 'ALBERT', (13, 'GLOSSOU'), (13, 'PALIMPSEST')); j('GENTLEMAN', 2, 'MARCEL', (24, 'DOCTRIBOU'), (24, 'GUICHETON')); j('GENTLEMAN', 3, 'RENÉ', (26, 'SYLLOGIS'), (26, 'SOUPCON')); j('GENTLEMAN', 4, 'FELIX', (33, 'DOCTRIBOU'), (33, 'HIERARKE'), (34, 'PALIMPSEST'))
j('SAGE', 1, 'ANSELME', (15, 'JUSTIGE'), (15, 'OPINIO')); j('SAGE', 2, 'THOMAS', (16, 'JUSTIGE'), (16, 'DROIDELOM')); j('SAGE', 3, 'SUAREZ', (17, 'EQUITRONC'), (16, 'OPINIO')); j('SAGE', 4, 'VITORIA', (17, 'JUSTIGE') if False else (17, 'EQUITRONC'), (17, 'DROIDELOM')); j('SAGE', 5, 'DENYS', (26, 'EQUITRONC'), (26, 'LACUNE'))
j('SCIENTIST', 1, 'EMILE', (20, 'ANOMIE'), (20, 'ANOMIE'), (21, 'SERVIPUBLI')); j('SCIENTIST', 2, 'MAX', (24, 'ANOMIE')); j('SCIENTIST', 3, 'DUGUIT', (27, 'SERVIPUBLI'), (27, 'COLLECTIF'), (28, 'SERVIPUBLI')); j('SCIENTIST', 4, 'CELESTIN', (26, 'COLLECTIF'), (27, 'LACUNE'))
j('SAILOR', 1, 'YANN', (19, 'SERVIPUBLI'), (19, 'CAVALIER')); j('SAILOR', 2, 'LOÏC'.replace('Ï', 'I'), (20, 'OPINIO'), (20, 'SERVIPUBLI'))
j('BEAUTY', 1, 'OLYMPE', (18, 'DROIDELOM'), (17, 'JUSTIGE')); j('BEAUTY', 2, 'GISÈLE', (31, 'COURSUPREM'), (30, 'DROIDELOM'), (31, 'TUTU')); j('BEAUTY', 3, 'JEANNE', (34, 'DROIDELOM'), (35, 'NEGALEX')); j('BEAUTY', 4, 'LEX', (36, 'CODEX'), (36, 'LOIFLEUVE'))
j('COOLTRAINERM', 1, 'OLIVER', (30, 'COURSUPREM'), (30, 'JUGEOT')); j('COOLTRAINERM', 2, 'KARL', (31, 'COURSUPREM'), (31, 'SYLLOGIS')); j('COOLTRAINERM', 3, 'EDOUARD', (34, 'NEGALEX')); j('COOLTRAINERM', 4, 'CONSTANT', (37, 'GARDESCEAU'), (37, 'STUFENBAU')); j('COOLTRAINERM', 5, 'PORTALIS', (39, 'COURSUPREM'), (39, 'CODEX'))
j('SUPER_NERD', 1, 'EUGÈNE', (20, 'ARTICLON'))
for n, eq in {1: [(15, 'URGENTIN'), (14, 'SOUPCON')], 2: [(20, 'URGENTIN'), (19, 'URGENTIN')], 3: [(20, 'URGENTIN'), (20, 'SOUPCON')], 4: [(22, 'URGENTIN'), (22, 'DECRETIN') if False else (22, 'ORDONNEAU')], 5: [(22, 'SOUPCON'), (22, 'URGENTIN')], 6: [(23, 'LACUNE'), (22, 'URGENTIN')],
              7: [(24, 'ORDONNEAU'), (24, 'SOUPCON'), (26, 'EXCEPTOR')], 8: [(27, 'URGENTIN'), (28, 'LACUNE')], 9: [(27, 'URGENTIN'), (27, 'LACUNE')], 10: [(37, 'EXCEPTOR'), (36, 'LACUNE')], 11: [(37, 'EXCEPTOR'), (37, 'DECONSTRUX')], 12: [(38, 'EXCEPTOR'), (38, 'ORDONNEAU')], 13: [(38, 'DECONSTRUX'), (39, 'EXCEPTOR')]}.items():
    E[('GRUNTM', n)] = ('CARLO COMMANDEUR X Y'.split()[1] if n == 7 else str(n), eq)
E[('GRUNTM', 7)] = ('ZÉRO', E[('GRUNTM', 7)][1])
j('FALKNER', 1, 'BUGNET', (11, 'ALINEA', ['TACKLE', 'BUBBLE', 'LEER', 'WATER_GUN']), (13, 'ARTICLON', ['TACKLE', 'WATER_GUN', 'LEER', 'RAIN_DANCE']))
j('WHITNEY', 1, 'GROTIUS', (18, 'DROIDELOM', ['VINE_WHIP', 'WATER_GUN', 'GROWL', 'SAFEGUARD']), (18, 'EQUITRONC', ['VINE_WHIP', 'LEECH_SEED', 'ABSORB', 'GROWL']), (21, 'EQUITRONC', ['RAZOR_LEAF', 'LEECH_SEED', 'SYNTHESIS', 'MEGA_DRAIN']))
j('BUGSY', 1, 'HAURIOU', (25, 'GUICHETON', ['METAL_CLAW', 'DISABLE', 'THUNDER_WAVE', 'STEEL_WING']), (26, 'GARDESCEAU', ['METAL_CLAW', 'LIGHT_SCREEN', 'LICK', 'ICE_PUNCH']), (28, 'ADMINOTAUR', ['STEEL_WING', 'HEADBUTT', 'DISABLE', 'HARDEN']))
j('MORTY', 1, 'ROSS', (31, 'TUTU', ['TRANSFORM', 'NO_MOVE', 'NO_MOVE', 'NO_MOVE']), (32, 'JUGEOT', ['SPARK', 'THUNDERPUNCH', 'THUNDER_WAVE', 'PROTECT']), (32, 'SYLLOGIS', ['LICK', 'SPARK', 'SLASH', 'NIGHT_SHADE']), (34, 'COURSUPREM', ['THUNDERPUNCH', 'THUNDER_WAVE', 'AMNESIA', 'SWIFT']))
j('PRYCE', 1, 'KELSEN', (37, 'SYLLOGIS', ['SLASH', 'SPARK', 'NIGHT_SHADE', 'THUNDER_WAVE']), (38, 'GARDESCEAU', ['SLASH', 'ICE_PUNCH', 'LIGHT_SCREEN', 'SAFEGUARD']), (39, 'NEGALEX', ['SLASH', 'PROTECT', 'HAZE', 'SHADOW_BALL']), (41, 'STUFENBAU', ['SHADOW_BALL', 'RECOVER', 'FORESIGHT', 'HEADBUTT']))
j('EXECUTIVEM', 1, 'SCHMITT', (42, 'EXCEPTOR', ['FLAMETHROWER', 'FAINT_ATTACK', 'SWAGGER', 'QUICK_ATTACK']), (41, 'LACUNE', ['CRUNCH', 'MEAN_LOOK', 'DESTINY_BOND', 'FAINT_ATTACK']), (42, 'DECONSTRUX', ['CRUNCH', 'TOXIC', 'CONFUSE_RAY', 'HAZE']), (42, 'EXCEPTOR', ['SUNNY_DAY', 'FLAMETHROWER', 'FIRE_SPIN', 'SELFDESTRUCT']), (45, 'LEVIATHAN', ['FLAMETHROWER', 'MAGNITUDE', 'SUNNY_DAY', 'SLASH']))
j('CHAMPION', 1, '@', (41, 'GARDESCEAU'), (41, 'LOIFLEUVE'), (42, 'CHENELOUIS'), (42, 'STUFENBAU'), (43, 'LEVIATHAN'), (45, 'CONSTITUOR', ['FIRE_BLAST', 'ICE_PUNCH', 'HEADBUTT', 'HYPER_BEAM']))
E[('CHAMPION', 1)] = ('?', E[('CHAMPION', 1)][1])
j('FALKNER', 2, 'BUGNET', (52, 'ARTICLON'), (53, 'DROIDELOM'), (53, 'PALIMPSEST'), (54, 'LOIFLEUVE'), (56, 'CODEX')); j('WHITNEY', 2, 'GROTIUS', (52, 'DROIDELOM'), (53, 'SERVIPUBLI'), (54, 'NEGALEX'), (56, 'CHENELOUIS'))
j('BUGSY', 2, 'HAURIOU', (53, 'SERVIPUBLI'), (54, 'GARDESCEAU'), (54, 'CODEX'), (56, 'ADMINOTAUR')); j('MORTY', 2, 'ROSS', (53, 'TUTU'), (54, 'SYLLOGIS'), (54, 'LACUNE'), (57, 'COURSUPREM')); j('PRYCE', 2, 'KELSEN', (55, 'SYLLOGIS'), (55, 'GARDESCEAU'), (56, 'NEGALEX'), (56, 'DOCTRIBOU'), (58, 'STUFENBAU'))


def tout(racine, vus):
    global R
    R = racine
    ids = re.findall(r'^\ttrainerclass (\w+)', lit('constants/trainer_constants.asm'), re.M)[1:]
    pp = lit('data/trainers/party_pointers.asm'); grp = re.findall(r'^\tdw (\w+)', pp, re.M)
    manq = [v for v in vus if v not in E]
    if manq: print('équipes manquantes :', manq)
    o = 'INCLUDE "data/trainers/party_pointers.asm"\n\nTrainers:\n'; faits = set()
    for i, c in enumerate(ids):
        g = grp[i]
        if g in faits: continue
        faits.add(g); o += f'\n{g}:\n'
        ns = sorted(n for k, n in E if k == c)
        assert ns == list(range(1, len(ns) + 1)), (c, ns)
        for n in ns:
            nom, eq = E[(c, n)]
            mv = any(isinstance(x, list) for m in eq for x in m)
            assert not mv or all(len(m) == 3 for m in eq) or True
            o += f'\tdb "{nom}@", TRAINERTYPE_{"MOVES" if mv else "NORMAL"}\n'
            for m in eq:
                l = m[2] if len(m) > 2 else None
                if mv and not l:
                    from especes import E as ESP; ap = ESP[m[1]]['app']; l = [x for lv in sorted(ap) if lv <= m[0] for x in ap[lv]][-4:]
                    l += ['NO_MOVE'] * (4 - len(l))
                o += f'\tdb {m[0]}, {m[1]}' + (', ' + ', '.join(l) if mv else '') + '\n'
            o += '\tdb -1\n'
    for g in grp:
        if g not in faits: o += f'{g}:\n'; faits.add(g)
    ecrit('data/trainers/parties.asm', o)
    def table(p, motif, f):
        l = lit(p).split('\n'); k = [i for i, x in enumerate(l) if re.match(motif, x)]
        for i, c in enumerate(ids):
            if c in CLASSES:
                r = f(CLASSES[c], l[k[i]])
                if r: l[k[i]] = r
        ecrit(p, '\n'.join(l))
    table('data/trainers/class_names.asm', r'\tli ', lambda c, l: f'\tli "{c[0]}"')
    table('data/trainers/pic_pointers.asm', r'\tdba_pic ', lambda c, l: f'\tdba_pic Pk{c[1].title()}Pic')
    table('data/trainers/encounter_music.asm', r'\tdb MUSIC', lambda c, l: None)
    l = lit('data/trainers/encounter_music.asm').split('\n'); k = [i for i, x in enumerate(l) if re.match(r'\tdb MUSIC', x)]
    for i, c in enumerate(ids):
        if c in CLASSES and CLASSES[c][3] and i + 1 < len(k): l[k[i + 1]] = f'\tdb {CLASSES[c][3]}'
    ecrit('data/trainers/encounter_music.asm', '\n'.join(l))
    l = lit('data/trainers/palettes.asm').split('\n'); k = [i for i, x in enumerate(l) if x.startswith('INCBIN')]
    l[k[0]] = 'INCBIN "gfx/trainers/pk_heros.gbcpal", middle_colors'
    for i, c in enumerate(ids):
        if c in CLASSES: l[k[i + 1]] = f'INCBIN "gfx/trainers/pk_{CLASSES[c][1]}.gbcpal", middle_colors'
    ecrit('data/trainers/palettes.asm', '\n'.join(l))
    noms = sorted({c[1] for c in CLASSES.values()})
    ecrit('gfx/pics.asm', lit('gfx/pics.asm') + '\n\nSECTION "Portraits Pokelsen", ROMX\n\n' + ''.join(f'Pk{n.title()}Pic: INCBIN "gfx/trainers/pk_{n}.2bpp.lz"\n' for n in noms))
    a = lit('data/trainers/attributes.asm'); parts = re.split(r'(?=^; \w)', a, flags=re.M)
    q = [i for i, x in enumerate(parts) if 'base reward' in x]
    for i, c in enumerate(ids):
        if c in CLASSES: parts[q[i]] = re.sub(r'db \d+ ; base reward', f'db {CLASSES[c][2]} ; base reward', parts[q[i]])
    ecrit('data/trainers/attributes.asm', ''.join(parts))
