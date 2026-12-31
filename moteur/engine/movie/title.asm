; Écran titre original de Pokélsen (image produite par outils/titre.py)
_TitleScreen:
	call ClearBGPalettes
	call ClearSprites
	call ClearTilemap
	xor a
	ldh [hBGMapMode], a
	ld hl, wJumptableIndex
	ld [hli], a ; wJumptableIndex
	ld [hli], a ; wTitleScreenSelectedOption
	ld [hli], a ; wTitleScreenTimer
	ld [hl], a  ; wTitleScreenTimer + 1
	ld a, 1 ; TitleScreenTimer : pas d'entrée animée
	ld [wJumptableIndex], a
	call DisableLCD

	ld a, 1
	ldh [rVBK], a
	ld hl, PkTitreGFX3
	ld de, vTiles2
	call Decompress
	ld hl, PkTitreGFX4
	ld de, vTiles1
	call Decompress
	ld de, PkTitreAttrmap
	call .CopieCarte
	xor a
	ldh [rVBK], a
	ld hl, PkTitreGFX1
	ld de, vTiles2
	call Decompress
	ld hl, PkTitreGFX2
	ld de, vTiles1
	call Decompress
	ld de, PkTitreTilemap
	call .CopieCarte

	ldh a, [rWBK]
	push af
	ld a, BANK(wBGPals1)
	ldh [rWBK], a
	ld hl, PkTitrePals
	ld de, wBGPals1
	ld bc, 8 palettes
	call CopyBytes
	ld hl, PkTitrePals
	ld de, wBGPals2
	ld bc, 8 palettes
	call CopyBytes
	pop af
	ldh [rWBK], a

	xor a
	ldh [hSCX], a
	ldh [hSCY], a
	ldh [hLCDCPointer], a
	ld a, 7
	ldh [hWX], a
	ld a, $90
	ldh [hWY], a
	call ChannelsOff
	call EnableLCD
	ld a, TRUE
	ldh [hCGBPalUpdate], a
	ld de, MUSIC_TITLE
	jp PlayMusic

.CopieCarte
	hlbgcoord 0, 0
	ld b, SCREEN_HEIGHT
.ligne
	ld c, SCREEN_WIDTH
.case
	ld a, [de]
	inc de
	ld [hli], a
	dec c
	jr nz, .case
	push bc
	ld bc, TILEMAP_WIDTH - SCREEN_WIDTH
	add hl, bc
	pop bc
	dec b
	jr nz, .ligne
	ret

SuicuneFrameIterator:
; Fait clignoter « APPUIE SUR START » (palette 7).
	ld hl, wSuicuneFrame
	inc [hl]
	ld a, [hl]
	and %11111
	ret nz
	ldh a, [rWBK]
	push af
	ld a, BANK(wBGPals2)
	ldh [rWBK], a
	ld a, [wSuicuneFrame]
	and %100000
	ld hl, PkTitrePals + 7 palettes
	jr z, .copie
	ld hl, PkTitrePalEteinte
.copie
	ld de, wBGPals2 palette 7
	ld bc, 1 palettes
	call CopyBytes
	pop af
	ldh [rWBK], a
	ld a, TRUE
	ldh [hCGBPalUpdate], a
	ret

AnimateTitleCrystal:
	ret

PkTitreGFX1: INCBIN "gfx/title/pk_1.2bpp.lz"
PkTitreGFX2: INCBIN "gfx/title/pk_2.2bpp.lz"
PkTitreGFX3: INCBIN "gfx/title/pk_3.2bpp.lz"
PkTitreGFX4: INCBIN "gfx/title/pk_4.2bpp.lz"
PkTitreTilemap: INCBIN "gfx/title/pk.tilemap"
PkTitreAttrmap: INCBIN "gfx/title/pk.attrmap"
PkTitrePals:
INCLUDE "gfx/title/pk.pal"
