"""Les 41 Concepts. rang : place dans la hiérarchie des normes (0 = hors hiérarchie)."""
from types_droit import F, N, I, C, D, T, J, R, S, K, X
# nom: types, (coh, force, résist, célérité, interp, rigueur), rang, capture, xp, évolution, apprentissage, catégorie, taille(dm), poids(hg), notice, cri
E = {}
def e(nom, types, st, rang, cap, xp, evo, app, cat, h, w, notice, cri):
    E[nom] = dict(types=types if isinstance(types, tuple) else (types, types), st=st, rang=rang, cap=cap, xp=xp, evo=evo, app=app, cat=cat, h=h, w=w, notice=notice, cri=cri)

e('PYRAMIOU', N, (45, 50, 60, 40, 50, 60), 2, 45, 64, (16, 'HIERARKE'), {1: ['TACKLE', 'LICK'], 6: ['HARDEN'], 10: ['FORESIGHT'], 12: ['NIGHT_SHADE'], 15: ['SLASH'], 21: ['PROTECT'], 31: ['HAZE']},
  'GRADIN', 5, 80, "Chaque étage tient sa validité de l'étage du dessus. Il évite de lever les yeux vers la pointe.", 'DIGLETT')
e('HIERARKE', N, (60, 65, 80, 55, 65, 80), 3, 45, 142, (34, 'STUFENBAU'), {1: ['TACKLE', 'HARDEN', 'LICK'], 10: ['FORESIGHT'], 12: ['NIGHT_SHADE'], 16: ['SLASH'], 23: ['PROTECT'], 33: ['SHADOW_BALL'], 37: ['HAZE']},
  'GRADIN', 11, 340, "Ses étages discutent sans fin. Le plus haut a raison : c'est sa seule raison.", 'DUGTRIO')
e('STUFENBAU', N, (80, 90, 105, 65, 85, 105), 4, 45, 208, None, {1: ['LICK', 'HARDEN', 'FORESIGHT', 'PROTECT'], 12: ['NIGHT_SHADE'], 16: ['SLASH'], 34: ['SHADOW_BALL'], 41: ['HAZE'], 46: ['RECOVER'], 50: ['DESTINY_BOND']},
  'GRADIN', 24, 2100, "Il déduit tout de sa pointe. Quand on lui demande d'où vient la pointe, il la présuppose.", 'STEELIX')
e('JUSTIGE', J, (48, 45, 50, 45, 60, 58), 2, 45, 64, (16, 'EQUITRONC'), {1: ['TACKLE', 'ABSORB'], 6: ['GROWL'], 9: ['LEECH_SEED'], 13: ['VINE_WHIP'], 19: ['RAZOR_LEAF'], 25: ['SYNTHESIS'], 31: ['SAFEGUARD']},
  'POUSSE', 4, 30, "Il pousse partout, de tout temps, chez tous les peuples. Du moins il l'affirme.", 'CHIKORITA')
e('EQUITRONC', J, (65, 58, 68, 55, 80, 75), 3, 45, 142, (34, 'CHENELOUIS'), {1: ['TACKLE', 'GROWL', 'ABSORB'], 9: ['LEECH_SEED'], 13: ['VINE_WHIP'], 21: ['RAZOR_LEAF'], 28: ['SYNTHESIS'], 35: ['SAFEGUARD'], 39: ['GIGA_DRAIN']},
  'BALANCE', 13, 420, "Ses plateaux penchent toujours du côté de ce qu'il croyait déjà juste.", 'BAYLEEF')
e('CHENELOUIS', J, (90, 75, 88, 65, 105, 97), 4, 45, 208, None, {1: ['VINE_WHIP', 'GROWL', 'LEECH_SEED', 'ABSORB'], 21: ['RAZOR_LEAF'], 28: ['SYNTHESIS'], 34: ['GIGA_DRAIN'], 41: ['SAFEGUARD'], 47: ['SOLARBEAM']},
  'CHÊNE', 26, 1800, "On vient plaider sous ses branches. Il tranche selon la raison, qui se trouve être la sienne.", 'MEGANIUM')
e('DECRETIN', D, (42, 48, 40, 62, 65, 45), 1, 45, 64, (16, 'ORDONNEAU'), {1: ['TACKLE', 'EMBER'], 6: ['LEER'], 11: ['QUICK_ATTACK'], 15: ['MAGNITUDE'], 20: ['FLAME_WHEEL'], 26: ['SUNNY_DAY'], 32: ['FIRE_SPIN']},
  'DÉCRET', 5, 90, "Il décide d'abord et cherche ses motifs ensuite. Il ne les trouve jamais et s'en passe bien.", 'CYNDAQUIL')
e('ORDONNEAU', D, (60, 62, 55, 80, 85, 60), 2, 45, 142, (34, 'LEVIATHAN'), {1: ['TACKLE', 'LEER', 'EMBER'], 11: ['QUICK_ATTACK'], 15: ['MAGNITUDE'], 22: ['FLAME_WHEEL'], 29: ['SUNNY_DAY'], 34: ['FIRE_SPIN'], 39: ['FLAMETHROWER']},
  'ORDRE', 12, 350, "Habilité pour trois mois, il règne depuis dix ans. La ratification suit son cours.", 'QUILAVA')
e('LEVIATHAN', D, (82, 85, 70, 100, 110, 75), 4, 45, 208, None, {1: ['EMBER', 'LEER', 'QUICK_ATTACK', 'MAGNITUDE'], 22: ['FLAME_WHEEL'], 29: ['SUNNY_DAY'], 34: ['FLAMETHROWER'], 42: ['FIRE_BLAST'], 50: ['HYPER_BEAM']},
  'SOUVERAIN', 30, 9990, "Son corps est fait de tous ceux qui l'ont autorisé. Aucun ne se souvient d'avoir signé.", 'TYPHLOSION')
e('FAITDIVER', F, (40, 48, 38, 58, 30, 35), 0, 235, 55, (15, 'FACTUM'), {1: ['TACKLE', 'PURSUIT'], 5: ['TAIL_WHIP'], 9: ['QUICK_ATTACK'], 14: ['BITE'], 20: ['HEADBUTT'], 27: ['SWIFT']},
  'FAIT BRUT', 3, 10, "Un fait. Aucune norme n'en découle, quoi qu'en disent les éditorialistes.", 'RATTATA')
e('FACTUM', F, (72, 82, 68, 78, 45, 60), 0, 120, 125, None, {1: ['TACKLE', 'TAIL_WHIP', 'QUICK_ATTACK'], 16: ['BITE'], 22: ['HEADBUTT'], 29: ['SWIFT'], 34: ['BODY_SLAM'], 41: ['DOUBLE_EDGE']},
  'DOSSIER', 12, 600, "Il est têtu. Il se contente d'exister, ce qui agace beaucoup les théoriciens.", 'RATICATE')
e('GLOSSOU', T, (45, 40, 42, 55, 55, 50), 1, 200, 60, (20, 'DOCTRIBOU'), {1: ['TACKLE', 'BUBBLE'], 4: ['GROWL'], 9: ['WATER_GUN'], 11: ['SUPERSONIC'], 16: ['WHIRLPOOL'], 22: ['HYPNOSIS'], 28: ['BUBBLEBEAM']},
  'GLOSE', 4, 20, "Il niche dans les marges. Il commente le commentaire d'un commentaire et en est fier.", 'HOOTHOOT')
e('DOCTRIBOU', (T, S), (78, 55, 62, 75, 92, 85), 2, 90, 155, None, {1: ['WATER_GUN', 'GROWL', 'SUPERSONIC'], 16: ['WHIRLPOOL'], 24: ['HYPNOSIS'], 30: ['BUBBLEBEAM'], 35: ['PSYBEAM'], 40: ['DREAM_EATER'], 46: ['SURF']},
  'DOCTRINE', 15, 330, "Il croit décrire le droit. Parfois il l'invente, et le juge fait semblant de l'ignorer.", 'NOCTOWL')
e('ALINEA', T, (38, 35, 40, 48, 48, 42), 1, 235, 52, (14, 'ARTICLON'), {1: ['TACKLE', 'BUBBLE'], 8: ['LEER'], 12: ['WATER_GUN'], 18: ['CONFUSE_RAY'], 24: ['BUBBLEBEAM']},
  'RETRAIT', 2, 5, "Le second compte toujours plus que le premier. En partiel, on l'oublie.", 'WOOPER')
e('ARTICLON', T, (58, 50, 58, 62, 72, 62), 2, 120, 118, (32, 'CODEX'), {1: ['TACKLE', 'BUBBLE', 'LEER'], 12: ['WATER_GUN'], 20: ['CONFUSE_RAY'], 26: ['BUBBLEBEAM'], 33: ['RAIN_DANCE'], 38: ['SURF']},
  'ARTICLE', 9, 60, "Clair, donc sans interprétation. C'est du moins l'interprétation qu'il en donne.", 'QUAGSIRE')
e('CODEX', (T, I), (88, 85, 95, 58, 95, 82), 2, 60, 200, None, {1: ['WATER_GUN', 'BUBBLE', 'BITE'], 26: ['BUBBLEBEAM'], 32: ['METAL_CLAW'], 36: ['RAIN_DANCE'], 40: ['SURF'], 46: ['REST'], 52: ['HYDRO_PUMP']},
  'CODE', 18, 1500, "Rouge, il mord. Une nouvelle édition paraît chaque année et l'ancienne ne sert plus à rien.", 'FERALIGATR')
e('ANOMIE', S, (50, 38, 42, 52, 58, 50), 1, 190, 62, (24, 'COLLECTIF'), {1: ['TACKLE', 'CONFUSION'], 10: ['SUPERSONIC'], 15: ['PURSUIT'], 21: ['HYPNOSIS'], 27: ['PSYBEAM']},
  'DÉLIAISON', 8, 1, "Une foule qui a perdu ses règles. Elle en cherche une, n'importe laquelle.", 'MISDREAVUS')
e('COLLECTIF', S, (95, 65, 70, 60, 88, 82), 2, 75, 165, None, {1: ['CONFUSION', 'SUPERSONIC', 'PURSUIT'], 21: ['HYPNOSIS'], 27: ['PSYBEAM'], 33: ['REFLECT'], 38: ['PSYCHIC_M'], 44: ['DREAM_EATER']},
  'CONSCIENCE', 16, 700, "Il pense plus que la somme de ses têtes. Aucune ne l'admet.", 'EXEGGUTOR')
e('JUGEOT', R, (45, 55, 50, 60, 62, 48), 2, 170, 70, (26, 'COURSUPREM'), {1: ['TACKLE', 'THUNDERSHOCK'], 6: ['LEER'], 12: ['THUNDER_WAVE'], 18: ['SPARK'], 24: ['THUNDERPUNCH'], 30: ['PROTECT']},
  'MAILLET', 6, 120, "Demande ce que le droit est. Il te répondra : ce que je vais décider tout à l'heure.", 'VOLTORB')
e('COURSUPREM', R, (78, 80, 75, 82, 98, 82), 3, 60, 190, None, {1: ['THUNDERSHOCK', 'LEER', 'THUNDER_WAVE'], 20: ['SPARK'], 26: ['THUNDERPUNCH'], 32: ['PROTECT'], 37: ['THUNDERBOLT'], 43: ['AMNESIA'], 49: ['THUNDER']},
  'JURIDICTION', 19, 800, "Nul recours contre lui. Il n'a pas raison parce qu'il est infaillible, c'est l'inverse.", 'ELECTRODE')
e('SOUPCON', K, (45, 50, 40, 70, 58, 45), 0, 180, 66, (25, 'DECONSTRUX'), {1: ['TACKLE', 'PURSUIT'], 6: ['LEER'], 11: ['BITE'], 17: ['CONFUSE_RAY'], 22: ['FAINT_ATTACK'], 28: ['TOXIC']},
  'DOUTE', 5, 60, "Il regarde derrière chaque norme pour voir à qui elle profite. Il trouve toujours quelqu'un.", 'MURKROW')
e('DECONSTRUX', K, (72, 78, 62, 98, 92, 68), 0, 60, 185, None, {1: ['PURSUIT', 'BITE', 'LEER'], 17: ['CONFUSE_RAY'], 22: ['FAINT_ATTACK'], 30: ['TOXIC'], 35: ['CRUNCH'], 42: ['HAZE'], 48: ['PERISH_SONG']},
  'FRAGMENTS', 15, 440, "Il s'est déconstruit le premier, par honnêteté. Il tient ensemble on ne sait comment.", 'UMBREON')
e('GUICHETON', I, (55, 55, 75, 28, 40, 55), 1, 170, 72, (28, 'ADMINOTAUR'), {1: ['TACKLE', 'METAL_CLAW'], 7: ['HARDEN'], 13: ['DISABLE'], 19: ['THUNDER_WAVE'], 25: ['STEEL_WING'], 31: ['PROTECT']},
  'GUICHET', 15, 900, "Ferme à 11 h 45. Il manque toujours une pièce à ton dossier, et ce n'est pas la même.", 'MAGNEMITE')
e('ADMINOTAUR', I, (95, 105, 105, 42, 55, 70), 2, 50, 205, None, {1: ['METAL_CLAW', 'HARDEN', 'DISABLE'], 19: ['THUNDER_WAVE'], 25: ['STEEL_WING'], 32: ['PROTECT'], 36: ['HEADBUTT'], 41: ['IRON_TAIL'], 47: ['REST']},
  'LABYRINTHE', 23, 2800, "Il vit au centre du dédale qu'il administre. On lui livre sept formulaires par an.", 'TAUROS')
e('SCEAULIDE', I, (48, 52, 70, 45, 50, 60), 2, 170, 74, (27, 'GARDESCEAU'), {1: ['TACKLE', 'METAL_CLAW'], 8: ['DEFENSE_CURL'], 14: ['LEER'], 20: ['LIGHT_SCREEN'], 26: ['ICE_PUNCH']},
  'CIRE', 4, 70, "Sans lui l'acte est nul. Avec lui aussi, parfois, mais c'est plus joli.", 'SHELLDER')
e('GARDESCEAU', (I, N), (78, 88, 108, 52, 68, 92), 3, 55, 198, None, {1: ['METAL_CLAW', 'DEFENSE_CURL', 'LEER'], 20: ['LIGHT_SCREEN'], 27: ['ICE_PUNCH'], 32: ['LICK'], 37: ['SLASH'], 43: ['SAFEGUARD'], 48: ['IRON_TAIL']},
  'CHANCELIER', 20, 1100, "Il change de gouvernement plus souvent que de robe. Le sceau, lui, reste.", 'CLOYSTER')
e('OPINIO', C, (50, 58, 70, 30, 30, 45), 1, 190, 64, (22, 'COUTUMULUS'), {1: ['TACKLE', 'ROCK_THROW'], 6: ['DEFENSE_CURL'], 12: ['ROLLOUT'], 18: ['HARDEN'], 24: ['ANCIENTPOWER']},
  'GALET', 3, 200, "Un caillou, mais intimement convaincu d'être obligatoire.", 'GEODUDE')
e('COUTUMULUS', C, (92, 95, 108, 35, 45, 68), 2, 60, 185, None, {1: ['ROCK_THROW', 'DEFENSE_CURL', 'ROLLOUT'], 24: ['ANCIENTPOWER'], 30: ['SANDSTORM'], 35: ['ROCK_SLIDE'], 41: ['CURSE'], 46: ['BODY_SLAM']},
  'TUMULUS', 17, 3000, "Des siècles de petits cailloux posés au même endroit. Personne ne sait qui a commencé.", 'GOLEM')
e('PALIMPSEST', (T, C), (70, 72, 66, 68, 70, 62), 2, 75, 150, None, {1: ['WATER_GUN', 'ROCK_THROW', 'LEER'], 18: ['WHIRLPOOL'], 24: ['CONFUSE_RAY'], 29: ['ANCIENTPOWER'], 34: ['BUBBLEBEAM'], 40: ['HAZE'], 45: ['SURF']},
  'ROULEAU', 35, 180, "Abrogé, réécrit, abrogé, réécrit. Par transparence on lit encore le droit de Vichy.", 'ARBOK')
e('TUTU', R, (62, 48, 62, 52, 52, 62), 0, 60, 120, None, {1: ['TRANSFORM']},
  'MOT VIDE', 6, 0, "Il ne désigne rien. Ôte-le du raisonnement : tout fonctionne encore. C'est vexant.", 'DITTO')
e('URGENTIN', D, (45, 55, 45, 78, 68, 45), 1, 160, 72, (30, 'EXCEPTOR'), {1: ['TACKLE', 'EMBER'], 8: ['LEER'], 14: ['QUICK_ATTACK'], 20: ['FIRE_SPIN'], 26: ['SWAGGER'], 30: ['FLAME_WHEEL']},
  'URGENCE', 5, 40, "Provisoire. Il est renouvelé tous les trois mois depuis qu'on le connaît.", 'MAGBY')
e('EXCEPTOR', (D, K), (75, 78, 65, 102, 108, 70), 3, 45, 205, None, {1: ['EMBER', 'LEER', 'QUICK_ATTACK'], 20: ['FIRE_SPIN'], 26: ['SWAGGER'], 30: ['FLAME_WHEEL'], 35: ['FAINT_ATTACK'], 40: ['FLAMETHROWER'], 46: ['SUNNY_DAY'], 50: ['SELFDESTRUCT']},
  'EXCEPTION', 20, 500, "Il confirme la règle en la suspendant. Il ne se sent vivant que dans la crise.", 'HOUNDOOM')
e('DROIDELOM', (J, T), (70, 48, 65, 72, 85, 95), 4, 60, 165, None, {1: ['VINE_WHIP', 'WATER_GUN', 'GROWL'], 20: ['MEGA_DRAIN'], 26: ['SAFEGUARD'], 32: ['BUBBLEBEAM'], 37: ['GIGA_DRAIN'], 43: ['LIGHT_SCREEN'], 48: ['SURF']},
  'DÉCLARATION', 9, 170, "Universel depuis 1789. Il lui arrive de se demander qui avait oublié d'inviter les femmes.", 'TOGETIC')
e('SERVIPUBLI', (S, I), (88, 80, 80, 75, 70, 70), 2, 75, 160, None, {1: ['CONFUSION', 'METAL_CLAW', 'TACKLE'], 20: ['HEADBUTT'], 25: ['AGILITY'], 30: ['STEEL_WING'], 36: ['PSYBEAM'], 42: ['BODY_SLAM']},
  'TRAMWAY', 28, 9000, "Continu, égal, mutable. Aujourd'hui, service perturbé.", 'LAPRAS')
e('CAVALIER', F, (22, 12, 50, 70, 15, 25), 0, 255, 25, (22, 'LOIFLEUVE'), {1: ['TAIL_WHIP'], 15: ['TACKLE']},
  'CAVALIER', 7, 90, "Glissé en douce dans une loi qui parle d'autre chose. Seul, il ne sert strictement à rien.", 'PONYTA')
e('LOIFLEUVE', (T, D), (95, 115, 80, 78, 85, 90), 2, 45, 212, None, {1: ['TAIL_WHIP', 'TACKLE'], 22: ['BITE'], 25: ['BUBBLEBEAM'], 30: ['LEER'], 35: ['FLAME_WHEEL'], 40: ['SURF'], 46: ['RAIN_DANCE'], 51: ['HYPER_BEAM']},
  'LOI FLEUVE', 65, 2350, "Trois cents articles, dont un sur la pêche au bar. Nul ne l'a lue, tous l'ont votée.", 'GYARADOS')
e('SYLLOGIS', (N, R), (68, 78, 78, 72, 78, 78), 2, 60, 175, None, {1: ['LICK', 'THUNDERSHOCK', 'LEER'], 20: ['NIGHT_SHADE'], 26: ['SPARK'], 32: ['SLASH'], 38: ['THUNDERPUNCH'], 44: ['SHADOW_BALL']},
  'TRICÉPHALE', 14, 450, "La tête de gauche énonce la règle, celle de droite le fait. Celle du milieu avait déjà décidé.", 'DODRIO')
e('LACUNE', K, (65, 85, 45, 85, 60, 45), 0, 90, 150, None, {1: ['PURSUIT', 'TACKLE', 'DISABLE'], 18: ['BITE'], 24: ['MEAN_LOOK'], 30: ['FAINT_ATTACK'], 36: ['CRUNCH'], 42: ['DESTINY_BOND']},
  'TROU', 10, 0, "Selon la théorie pure elle n'existe pas : ce qui n'est pas défendu est permis. Elle le prend mal.", 'GASTLY')
e('NEGALEX', (N, J), (90, 90, 95, 100, 95, 100), 4, 20, 230, None, {1: ['SLASH', 'PROTECT', 'LICK'], 30: ['SAFEGUARD'], 36: ['SHADOW_BALL'], 40: ['HAZE'], 44: ['RECOVER'], 50: ['DESTINY_BOND']},
  'GARDIEN', 19, 520, "Législateur négatif. Il ne sait faire qu'une chose : dire non, avec motifs.", 'ARTICUNO')
e('CONSTITUOR', (D, I), (105, 110, 95, 90, 115, 90), 5, 3, 250, None, {1: ['FLAMETHROWER', 'HEADBUTT', 'LEER'], 40: ['ICE_PUNCH'], 45: ['FIRE_BLAST'], 50: ['HYPER_BEAM'], 55: ['SELFDESTRUCT']},
  'ORIGINE', 33, 5555, "Il surgit, fonde tout, puis disparaît. On passe un siècle à le chercher.", 'ENTEI')
e('GRUNDNORM', (X, N), (110, 95, 110, 95, 110, 110), 5, 30, 255, None, {1: ['DRAGONBREATH', 'SHADOW_BALL', 'SAFEGUARD'], 45: ['FUTURE_SIGHT'], 50: ['AEROBLAST'], 60: ['RECOVER']},
  'FICTION', 0, 0, "Elle n'existe pas. Tout en dépend. Qui l'a posée ? Personne : on la suppose.", 'LUGIA')
