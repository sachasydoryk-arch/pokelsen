"""Retouches du moteur Crystal : remplacements exacts, chacun commenté. Les fichiers neufs sont dans moteur/."""
import os, re
R = None
def lit(p): return open(os.path.join(R, p), encoding='utf-8').read()
def ecrit(p, s): open(os.path.join(R, p), 'w', encoding='utf-8').write(s)


def rempl(p, *paires):
    s = lit(p)
    for a, b in paires:
        assert a in s, f'{p} : introuvable\n{a}'
        s = s.replace(a, b)
    ecrit(p, s)


def tout(racine):
    global R
    R = racine
    # Les anciennes ligatures anglaises quittent la police : on neutralise la conversion du courrier européen.
    s = lit('engine/pokemon/european_mail.asm')
    s = s.replace("'\\'s'", '$d4').replace("'\\'v'", '$d6')
    ecrit('engine/pokemon/european_mail.asm', s)
    # Icônes : banque à part (il y en a 41 de plus)
    rempl('engine/gfx/mon_icons.asm', ('INCLUDE "gfx/icons.asm"', ''))
    ecrit('main.asm', lit('main.asm') + '\n\nSECTION "Pokelsen Icones", ROMX\n\nINCLUDE "gfx/icons.asm"\n')

    # Expérience : diviseur 7 -> 3. Le jeu est court et ne doit pas obliger à tourner en rond dans les herbes.
    rempl('engine/battle/core.asm', ("\tcall Multiply\n\tld a, 7\n\tldh [hDivisor], a\n\tld b, 4\n\tcall Divide\n; Boost Exp", "\tcall Multiply\n\tld a, 3\n\tldh [hDivisor], a\n\tld b, 4\n\tcall Divide\n; Boost Exp"))

    # Machine à relier de la BU : les livres se rangent sur la machine, un cran plus bas que dans les Centres
    s = lit('engine/events/heal_machine_anim.asm').split('\n')
    k = [i for i, l in enumerate(s) if 'dbsprite' in l and int(re.search(r'dbsprite\s+(\d+)', l)[1]) < 9]
    for i in k[:2]: s[i] = '\tdbsprite 0, 20, 0, 0, $7c, PAL_OW_TREE | OAM_PAL1'  # reflet de l'ancienne machine : hors champ
    for n, i in enumerate(k[2:]): s[i] = f'\tdbsprite {3 + n % 3}, {5 + n // 3}, 4, {7 + n // 3 * 2}, $7d, PAL_OW_TREE | OAM_PAL1'
    ecrit('engine/events/heal_machine_anim.asm', '\n'.join(s))

    # --- Pokélsen : règles de conflit de normes (engine/pokelsen/normes.asm)
    ecrit('main.asm', lit('main.asm') + '\n\nSECTION "Pokelsen Normes", ROMX\n\nINCLUDE "engine/pokelsen/normes.asm"\n')
    rempl('ram/wram.asm', ('wPlayerTurnsTaken:: db\n\tds 1\n', 'wPlayerTurnsTaken:: db\nwPkLex:: db ; lex posterior appliquée ce coup-ci\n'))
    rempl('engine/battle/effect_commands.asm',
          # hiérarchie, postériorité, interprétation ; carry = pas de hasard
          ('; No point in reducing 1 or 0 damage.\n', '\tfarcall PkModifieDegats\n\tret c\n\n; No point in reducing 1 or 0 damage.\n'),
          # annonce de la lex posterior avant celle de l'efficacité
          ('BattleCommand_SuperEffectiveText:\n', 'BattleCommand_SuperEffectiveText:\n\tfarcall PkAnnonceLex\n'),
          # interprétation littérale : jamais d'ultra vires
          ('\tld a, BATTLE_VARS_MOVE_POWER\n\tcall GetBattleVar\n\tand a\n\tret z\n\n\tldh a, [hBattleTurn]\n\tand a\n\tld hl, wEnemyMonItem', '\tld a, BATTLE_VARS_MOVE_POWER\n\tcall GetBattleVar\n\tand a\n\tret z\n\n\tldh a, [hBattleTurn]\n\tld hl, wGBPrinterBrightness\n\tor [hl]\n\tret z\n\n\tldh a, [hBattleTurn]\n\tand a\n\tld hl, wEnemyMonItem'),
          # interprétation téléologique : un huitième de précision en moins
          ('.skip_brightpowder\n\tld a, b\n\tcp -1', '.skip_brightpowder\n\tldh a, [hBattleTurn]\n\tand a\n\tjr nz, .pk_precis\n\tld a, [wGBPrinterBrightness]\n\tcp 2\n\tjr nz, .pk_precis\n\tld a, b\n\tsrl a\n\tsrl a\n\tsrl a\n\tcpl\n\tinc a\n\tadd b\n\tld b, a\n.pk_precis\n\tld a, b\n\tcp -1'))
    ecrit('data/text/battle.asm', lit('data/text/battle.asm') + '\nLexPosteriorText:\n\ttext "LEX POSTERIOR :"\n\tline "la nouvelle prime !"\n\tprompt\n')
    rempl('data/default_options.asm', ('\tdb GBPRINTER_NORMAL\n', '\tdb 0 ; Pokélsen : interprétation littérale\n'))
    # L'option PRINT devient INTERPRÉTATION (la valeur 0 à 3 est rangée dans l'ancien réglage de l'imprimante)
    s = lit('engine/menus/options_menu.asm')
    a = s.index('Options_Print:'); b = s.index('Options_MenuAccount:')
    s = s[:a] + """Options_Print:
	ld hl, wGBPrinterBrightness
	ld a, [hl]
	and %11
	ld c, a
	ldh a, [hJoyPressed]
	bit B_PAD_LEFT, a
	jr z, .pas_gauche
	dec c
.pas_gauche
	bit B_PAD_RIGHT, a
	jr z, .pas_droite
	inc c
.pas_droite
	ld a, c
	and %11
	ld [hl], a
	ld c, a
	ld b, 0
	ld hl, .Strings
	add hl, bc
	add hl, bc
	ld e, [hl]
	inc hl
	ld d, [hl]
	hlcoord 11, 11
	call PlaceString
	and a
	ret

.Strings:
	dw .Litteral
	dw .Systemique
	dw .Teleologique
	dw .Realiste

.Litteral:     db "LITTÉRAL@"
.Systemique:   db "SYSTÉM. @"
.Teleologique: db "TÉLÉOLOG@"
.Realiste:     db "RÉALISTE@"

""" + s[b:]
    ecrit('engine/menus/options_menu.asm', s)
    # --- plus de 128 blocs par tileset
    rempl('home/map.asm', ("; BUG: LoadMetatiles wraps around past 128 blocks (see docs/bugs_and_glitches.md)\n\tadd a\n\tld l, a\n\tld h, 0\n", "\tld l, a\n\tld h, 0\n\tadd hl, hl\n"))
    rempl('engine/overworld/warp_connection.asm', ('cp TILESET_POKECENTER\n', 'cp TILESET_PK_BU\n'))
    # --- démarrage : titre tout de suite, ni horloge ni genre à régler (la partie commence à 10 h)
    s = lit('engine/menus/intro_menu.asm')
    s = s.replace('IntroSequence:\n\tcallfar SplashScreen\n\tjr c, StartTitleScreen\n\tfarcall CrystalIntro\n', 'IntroSequence:\n')
    s = s.replace('\tcall PlayerProfileSetup\n\tcall OakSpeech', '\tcall OakSpeech').replace('OakSpeech:\n\tfarcall InitClock\n', 'OakSpeech:\n\tld a, 10\n\tld [wStringBuffer2 + 1], a\n\txor a\n\tld [wStringBuffer2 + 2], a\n\tcall InitTimeOfDay\n')
    s = s.replace('WOOPER', 'PYRAMIOU')
    ecrit('engine/menus/intro_menu.asm', s)
    # --- couleurs : tout est dessiné sur du papier
    P = {'papier': (30, 29, 24), 'encre': (4, 4, 8)}
    J = [((22, 21, 19), (13, 12, 13)), ((28, 16, 13), (19, 6, 7)), ((18, 23, 11), (8, 14, 8)), ((15, 21, 27), (7, 11, 21)), ((29, 24, 11), (22, 15, 5)), ((25, 19, 12), (16, 10, 6)), ((17, 18, 25), (10, 10, 19))]
    f = lambda c: '%02d,%02d,%02d' % c
    def lig(mod):
        o = ''
        for c, d in J: o += '\tRGB ' + ', '.join(f(mod(x)) for x in (P['papier'], c, d, P['encre'])) + '\n'
        return o + '\tRGB 31,31,28, 31,31,28, 14,09,00, 00,00,00 ; text\n\n'
    matin = lambda c: (min(31, c[0] + 1), max(0, c[1] - 1), max(0, c[2] - 3))
    jour = lambda c: c
    nuit = lambda c: (c[0] * 13 // 31, c[1] * 14 // 31, min(31, c[2] * 22 // 31 + 3))
    noir = lambda c: (c[0] // 8, c[1] // 8, c[2] // 8)
    dedans = lambda c: (min(31, c[0] + 1), c[1], max(0, c[2] - 1))
    s = '; Palettes de Pokélsen : encre et papier\n' + ''.join(f'; {n}\n' + lig(m) for n, m in (('matin', matin), ('jour', jour), ('nuit', nuit), ('obscurité', noir), ('intérieur', dedans)))
    s += '; eau en extérieur\n\tRGB ' + ', '.join(f(jour(x)) for x in (P['papier'], *J[3], P['encre'])) + '\n\tRGB ' + ', '.join(f(nuit(x)) for x in (P['papier'], *J[3], P['encre'])) + '\n'
    ecrit('gfx/tilesets/bg_tiles.pal', s)
    # --- portraits : n'importe quelle banque
    s = lit('engine/gfx/load_pics.asm')
    a = s.index('\tpush hl\n\tpush bc\n\tsub BANK("Pics 1") - PICS_FIX'); b = s.index('GSIntro_GetMonFrontpic:')
    ecrit('engine/gfx/load_pics.asm', s[:a] + '\tadd PICS_FIX\n\tret\n\n' + s[b:])
    # --- menu de combat élargi : DÉBAT / THÈSE / SAC / FUITE
    s = lit('engine/battle/menu.asm')
    s = s.replace('menu_coords 8, 12, SCREEN_WIDTH - 1, SCREEN_HEIGHT - 1', 'menu_coords 5, 12, SCREEN_WIDTH - 1, SCREEN_HEIGHT - 1', 1).replace('\tdb 6 ; spacing', '\tdb 7 ; spacing', 1)
    ecrit('engine/battle/menu.asm', s)
    # --- carte de thèse : la deuxième page liste les compétences
    s = lit('engine/menus/trainer_card.asm')
    a = s.index('TrainerCard_Page2_LoadGFX:'); b = s.index('TrainerCard_Page3_LoadGFX:')
    s = s[:a] + """TrainerCard_Page2_LoadGFX:
	call ClearSprites
	hlcoord 0, 8
	ld d, 6
	call TrainerCard_InitBorder
	call WaitBGMap
	hlcoord 2, 8
	ld de, .Titre
	call PlaceString
	ld a, [wJohtoBadges]
	ld b, a
	ld c, 5
	hlcoord 2, 10
	ld de, .Noms
.boucle
	push bc
	push hl
	push de
	srl b
	jr c, .acquise
	ld de, .Rien
.acquise
	call PlaceString
	pop hl
	ld de, 17
	add hl, de
	ld d, h
	ld e, l
	pop hl
	ld bc, SCREEN_WIDTH
	add hl, bc
	pop bc
	srl b
	dec c
	jr nz, .boucle
	jp TrainerCard_IncrementJumptable

.Titre: db "COMPÉTENCES@"
.Rien:  db "- - -@"
.Noms: ; 17 octets chacun
	db "1 RÉGLEMENTAIRE@@"
	db "2 LÉGISLATIVE@@@@"
	db "3 CONVENTIONNEL.@"
	db "4 JURIDICTIONN.@@"
	db "5 DE CONTRÔLE@@@@"

TrainerCard_Page2_Joypad:
	ld hl, hJoyLast
	ld a, [hl]
	and PAD_A
	jr nz, .Quit
	ld a, [hl]
	and PAD_LEFT
	ret z
	ld a, TRAINERCARDSTATE_PAGE1_LOADGFX
	ld [wJumptableIndex], a
	ret

.Quit:
	ld a, TRAINERCARDSTATE_QUIT
	ld [wJumptableIndex], a
	ret

""" + s[b:]
    ecrit('engine/menus/trainer_card.asm', s)
    # --- répertoire : rang normatif et types à la place de la taille et du poids ; ni carte ni imprimante
    rempl('engine/pokedex/pokedex_2.asm', ('.skip_weight\n', """.skip_weight
	push af
	push bc
	push de
	push hl
	ld a, [wCurPartySpecies]
	ld [wCurSpecies], a
	ld c, a
	decoord 12, 7
	farcall PkAfficheRang
	hlcoord 9, 8
	predef PrintMonTypes
	pop hl
	pop de
	pop bc
	pop af
"""))
    s = lit('engine/pokedex/pokedex.asm')
    s = s.replace('.Area:\n', '.Area:\n\tret\n\n.AncienneArea: ; unreferenced\n', 1).replace('.Print:\n\tcall Pokedex_ApplyPrintPals', '.Print:\n\tret\n\n.AncienPrint: ; unreferenced\n\tcall Pokedex_ApplyPrintPals', 1)
    ecrit('engine/pokedex/pokedex.asm', s)
    s = lit('engine/items/pack.asm'); ecrit('engine/items/pack.asm', s.replace('menu_coords 13, ', 'menu_coords 9, '))
    # --- sous-menu d'un Concept : pas de capacités de terrain (les obstacles sont juridiques), libellés français
    rempl('engine/pokemon/mon_submenu.asm', ('\tld a, [wLinkMode]\n\tand a\n\tjr nz, .skip_moves\n', '\tjr .skip_moves\n'))
    # --- pas de surf : l'eau est une frontière
    rempl('engine/events/overworld.asm', ('TrySurfOW::\n', 'TrySurfOW::\n\txor a\n\tret\n\n.AncienSurf ; unreferenced\n'))
