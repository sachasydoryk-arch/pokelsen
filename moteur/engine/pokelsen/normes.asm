; ==================================================================
; Pokélsen : règles de conflit de normes et méthodes d'interprétation
; ==================================================================
;
; Appelé juste avant la variation aléatoire des dégâts.
;   lex superior  : rang supérieur x1,25, rang inférieur x0,75
;                   (x1,5 / x0,5 pour le joueur en mode SYSTÉMIQUE)
;   lex posterior : x1,25 au premier tour d'un Concept qui vient d'entrer
;                   face à un adversaire déjà installé
;   lex specialis : c'est le bonus de type du moteur (x1,5), inchangé
; Puis la méthode d'interprétation choisie dans les OPTIONS :
;   LITTÉRAL (ni hasard ni critique), SYSTÉMIQUE, TÉLÉOLOGIQUE
;   (x1,25 mais moins précis), RÉALISTE (x0,5 à x1,5).

	const_def
	const INTERP_LITTERAL
	const INTERP_SYSTEMIQUE
	const INTERP_TELEOLOGIQUE
	const INTERP_REALISTE

PkModifieDegats::
; carry : ne pas appliquer la variation aléatoire
	xor a
	ld [wPkLex], a
	ld hl, wCurDamage
	ld a, [hli]
	or [hl]
	ret z

; b = rang de l'auteur, c = rang de la cible
	ld a, [wBattleMonSpecies]
	call PkRang
	ld b, a
	ld a, [wEnemyMonSpecies]
	call PkRang
	ld c, a
	ldh a, [hBattleTurn]
	and a
	jr z, .rangs
	ld a, b
	ld b, c
	ld c, a
.rangs
	ld a, b
	and a
	jr z, .posterior ; hors hiérarchie : un fait n'a pas de rang
	ld a, c
	and a
	jr z, .posterior
	cp b
	jr z, .posterior
	ld d, 10 ; supérieur, en huitièmes
	jr c, .rang_ok
	ld d, 6 ; inférieur
.rang_ok
	call PkMode
	cp INTERP_SYSTEMIQUE
	jr nz, .applique_rang
	ld a, d
	add a
	sub 8 ; 10 -> 12, 6 -> 4
	ld d, a
.applique_rang
	call PkMultiplie

.posterior
	ld a, [wPlayerTurnsTaken]
	ld b, a
	ld a, [wEnemyTurnsTaken]
	ld c, a
	ldh a, [hBattleTurn]
	and a
	jr z, .tours
	ld a, b
	ld b, c
	ld c, a
.tours
	ld a, b
	cp 1
	jr nz, .interpretation
	ld a, c
	cp 2
	jr c, .interpretation
	ld a, TRUE
	ld [wPkLex], a
	ld d, 10
	call PkMultiplie

.interpretation
	call PkMode
	cp INTERP_LITTERAL
	jr z, .litteral
	cp INTERP_TELEOLOGIQUE
	jr z, .teleologique
	cp INTERP_REALISTE
	jr z, .realiste
	and a
	ret

.litteral
	scf
	ret

.teleologique
	ld d, 10
	call PkMultiplie
	and a
	ret

.realiste
; l'interprète est maître du sens : de 4 à 12 huitièmes
	call Random
	and %111
	add 4
	ld d, a
	call Random
	and 1
	add d
	ld d, a
	call PkMultiplie
	and a
	ret

PkMode:
; méthode du joueur, ou -1 si c'est l'adversaire qui agit
	ldh a, [hBattleTurn]
	and a
	ld a, -1
	ret nz
	ld a, [wGBPrinterBrightness]
	and %11
	ret

PkRang:
; a = espèce -> a = rang
	push hl
	push bc
	dec a
	ld c, a
	ld b, 0
	ld hl, RangsNormatifs
	add hl, bc
	ld a, [hl]
	pop bc
	pop hl
	ret

PkMultiplie:
; wCurDamage = wCurDamage * d / 8 (au moins 1)
	push bc
	xor a
	ldh [hMultiplicand + 0], a
	ld a, [wCurDamage]
	ldh [hMultiplicand + 1], a
	ld a, [wCurDamage + 1]
	ldh [hMultiplicand + 2], a
	ld a, d
	ldh [hMultiplier], a
	call Multiply
	ld a, 8
	ldh [hDivisor], a
	ld b, 4
	call Divide
	ldh a, [hQuotient + 2]
	ld [wCurDamage], a
	ld b, a
	ldh a, [hQuotient + 3]
	ld [wCurDamage + 1], a
	or b
	jr nz, .ok
	inc a
	ld [wCurDamage + 1], a
.ok
	pop bc
	ret

PkAnnonceLex::
	ld a, [wPkLex]
	and a
	ret z
	xor a
	ld [wPkLex], a
	ld hl, LexPosteriorText
	jp StdBattleTextbox

PkAfficheRang::
; affiche « RANG n » en de pour l'espèce [wPkEspece]
	ld a, c
	call PkRang
	add a
	add a
	add a
	ld c, a
	ld b, 0
	ld hl, .Noms
	add hl, bc
	push de
	ld d, h
	ld e, l
	pop hl
	jp PlaceString

.Noms:
	db "FAIT   @"
	db "RÈGLEM.@"
	db "LOI    @"
	db "TRAITÉ @"
	db "CONSTIT@"
	db "ORIGINE@"

INCLUDE "data/pokemon/rangs.asm"
