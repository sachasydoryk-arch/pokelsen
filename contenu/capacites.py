"""Capacités : constante du moteur -> (nom, type, puissance ou None, précision ou None, description en 2 lignes)."""
from types_droit import F, N, I, C, D, T, J, R, S, K, X
M = {
 # --- Faits
 'TACKLE': ('CONSTAT', F, 40, 100, "Oppose un fait brut."),
 'QUICK_ATTACK': ('RÉFÉRÉ', F, None, None, "Urgence : frappe en premier."),
 'HEADBUTT': ('VOIE DE FAIT', F, None, None, "Peut faire perdre contenance."),
 'SWIFT': ('NOTORIÉTÉ', F, None, None, "Fait notoire : ne|rate jamais."),
 'TAKE_DOWN': ('FAIT DU PRINCE', F, None, None, ""),
 'BODY_SLAM': ('FAIT ACQUIS', F, None, None, "Pesant. Peut bloquer."),
 'DOUBLE_EDGE': ('FAIT NOUVEAU', F, None, None, "Très fort, blesse aussi l'auteur."),
 'HYPER_BEAM': ('CONSTITUANTE', D, 150, 90, "Fonde tout. Épuise un tour."),
 'SELFDESTRUCT': ('DISSOLUTION', D, 200, 100, "Dissout tout, à|commencer par soi."),
 'FALSE_SWIPE': ('ADMONESTER', F, None, None, "Laisse toujours 1 COH."),
 'STRUGGLE': ('PLAIDOIRIE', F, None, None, "Quand il ne reste|plus d'argument."),
 'GROWL': ('OBJECTION', F, None, None, "Réduit la FORCE|adverse."),
 'LEER': ('SOMMATION', F, None, None, "Réduit la RÉSIST.|adverse."),
 'TAIL_WHIP': ('ÉROSION', F, None, None, "Réduit la RÉSIST.|adverse."),
 'SWORDS_DANCE': ('HABILITATION', F, None, None, "Augmente beaucoup|la FORCE."),
 'AGILITY': ('PROC. ACCÉL.', S, None, None, "Augmente beaucoup|la CÉLÉRITÉ."),
 'AMNESIA': ('REVIREMENT', S, None, None, "Oublie ses arrêts. RIGUEUR ++."),
 'HARDEN': ('FORMALISME', F, None, None, "Augmente la|RÉSISTANCE."),
 'DEFENSE_CURL': ('PRÉCAUTION', F, None, None, "Augmente la|RÉSISTANCE."),
 'GROWTH': ('DOCTRINE', F, None, None, "Augmente|l'INTERPRÉTATION."),
 'PROTECT': ('IRRECEVABLE', F, None, None, "Fin de non-recevoir."),
 'ENDURE': ('SURSIS', F, None, None, "Survit au tour avec 1 COH."),
 'RECOVER': ('VALIDATION', F, None, None, "Rend la moitié de la COHÉRENCE."),
 'REST': ('CODIFICATION', S, None, None, "Se fige 2 tours et se restaure."),
 'TOXIC': ('ANTINOMIE', K, None, None, "Contradiction qui|s'aggrave."),
 'CONFUSE_RAY': ('POLYSÉMIE', T, None, None, "Rend l'adversaire|équivoque."),
 'SUPERSONIC': ('JARGON', F, None, None, "Rend l'adversaire|équivoque."),
 'THUNDER_WAVE': ('OBSTRUCTION', R, None, None, "Bloque et ralentit."),
 'HYPNOSIS': ('AMPHI DE 8H', S, None, 65, "Endort souvent l'auditoire."),
 'HAZE': ('ABROGATION', N, None, None, "Efface toutes les|modifications."),
 'REFLECT': ('PERS. MORALE', S, None, None, "Fait écran aux coups|de FORCE."),
 'LIGHT_SCREEN': ('IMMUNITÉ', S, None, None, "Fait écran aux|INTERPRÉTATIONS."),
 'SAFEGUARD': ('GARANTIES', J, None, None, "Protège l'équipe des|altérations."),
 'CURSE': ('PRÉCÉDENT', 'CURSE_TYPE', None, None, "Jeté par NORME, il maudit."),
 'DESTINY_BOND': ('PARALLÉLISME', N, None, None, "S'il tombe, l'autre aussi."),
 'PERISH_SONG': ('PRESCRIPTION', F, None, None, "Tous éteints dans|trois tours."),
 'DISABLE': ('SUSPENSION', F, None, 80, "Suspend le dernier|acte adverse."),
 'ENCORE': ('RÉITÉRATION', F, None, None, "Force à répéter le|même acte."),
 'MEAN_LOOK': ('ASSIGNATION', F, None, None, "Interdit la fuite."),
 'FORESIGHT': ('EFFECTIVITÉ', F, None, None, "Les FAITS peuvent|toucher la NORME."),
 'LEECH_SEED': ('PRÉLÈVEMENT', J, None, None, "Ponctionne chaque|tour."),
 'SPIKES': ('VICE CACHÉ', F, None, None, "Blesse les entrants."),
 'TRANSFORM': ('TÛ-TÛ', F, None, None, "Mot vide : devient|son adversaire."),
 'SUBSTITUTE': ('DÉLÉGATAIRE', F, None, None, "Un tiers prend les coups (1/4 COH)."),
 'SUNNY_DAY': ('ART. SEIZE', D, None, None, "L'exception aide la DÉCISION."),
 'RAIN_DANCE': ('INFLATION', T, None, None, "Trop de lois : aide le TEXTE."),
 'SANDSTORM': ('DÉSUÉTUDE', C, None, None, "Use peu à peu tout|ce qui est récent."),
 'FUTURE_SIGHT': ('VACATIO LEG.', T, 90, 95, "Entre en vigueur|dans deux tours."),
 'DOUBLE_TEAM': ('DOUBLE DEGRÉ', F, None, None, "Augmente l'esquive."),
 'COUNTER': ('LÉGIT. DÉF.', F, None, None, "Rend au double un|coup de FORCE."),
 'SWAGGER': ('PROVOCATION', F, None, None, "Rend équivoque, mais|plus fort."),
 # --- Norme
 'LICK': ('DEVOIR-ÊTRE', N, 40, 100, "Impute. Peut bloquer."),
 'NIGHT_SHADE': ('VALIDITÉ', N, None, None, "Dégâts égaux au|niveau."),
 'SLASH': ('NULLITÉ', N, 70, 100, "Souvent critique :|excès de pouvoir."),
 'SHADOW_BALL': ('HIÉRARCHIE', N, 85, 100, "Le poids de la norme suprême."),
 # --- Réaliste
 'THUNDERSHOCK': ('PRONOSTIC', R, 40, 100, "Prédit ce que fera|le juge."),
 'SPARK': ('PRATIQUE', R, 65, 100, "Droit en action. Peut bloquer."),
 'THUNDERPUNCH': ('MAILLET', R, 75, 100, "L'audience est|ouverte."),
 'THUNDERBOLT': ('GRAND ARRÊT', R, 95, 100, "Fera date. Peut|bloquer."),
 'THUNDER': ('ASS. PLÉN.', R, 120, 70, "Fort et solennel.|Précision limitée."),
 # --- Jusnaturaliste
 'VINE_WHIP': ('MORALE', J, 45, 100, "Leçon de morale."),
 'ABSORB': ('ÉQUITÉ', J, 30, 100, "Rend à chacun, et|surtout à soi."),
 'RAZOR_LEAF': ('DROIT INNÉ', J, 60, 95, "Souvent critique."),
 'MEGA_DRAIN': ('JUSTE PART', J, 50, 100, "Reprend la moitié|des dégâts."),
 'GIGA_DRAIN': ('BIEN COMMUN', J, 75, 100, "Reprend la moitié|des dégâts."),
 'SOLARBEAM': ('LOI DIVINE', J, 120, 100, "Un tour de prière,|puis la foudre."),
 'SYNTHESIS': ('GRÂCE', J, None, None, "Restaure de la|COHÉRENCE."),
 # --- Décision
 'EMBER': ('DÉCRET', D, 40, 100, "Peut rendre|illégitime."),
 'FLAME_WHEEL': ('ORDONNANCE', D, 60, 100, "Peut rendre|illégitime."),
 'FLAMETHROWER': ("COUP D'ÉTAT", D, 95, 100, "Peut rendre|illégitime."),
 'FIRE_BLAST': ('ART. 49.3', D, 120, 85, "Passe en force, sauf censure."),
 'FIRE_SPIN': ('ÉTAT URGENCE', D, 25, 80, "Piège 2 à 5 tours.|Toujours prorogé."),
 'MAGNITUDE': ('ARBITRAIRE', D, None, 100, "Puissance imprévi-|sible."),
 # --- Texte
 'BUBBLE': ('VIRGULE', T, 25, 100, "Peut ralentir."),
 'WATER_GUN': ('CITATION', T, 40, 100, "Copiée-collée."),
 'BUBBLEBEAM': ('EXÉGÈSE', T, 65, 100, "Peut ralentir, et|longtemps."),
 'SURF': ('CODE ROUGE', T, 90, 100, "Trois mille pages en|pleine figure."),
 'HYDRO_PUMP': ('TRAVAUX PRÉP', T, 120, 80, "Débats complets, en|deux volumes."),
 'WHIRLPOOL': ('NOTE DE BAS', T, 25, 90, "Enlise 2 à 5 tours|en bas de page."),
 # --- Sociologie
 'CONFUSION': ('ENQUÊTE', S, 50, 100, "Peut rendre|équivoque."),
 'PSYBEAM': ('HABITUS', S, 65, 100, "Structure et déroute."),
 'PSYCHIC_M': ('FAIT SOCIAL', S, 90, 100, "Extérieur et|coercitif."),
 'DREAM_EATER': ('DOMINATION', S, 100, 100, "Dévore qui consent|en dormant."),
 # --- Critique
 'PURSUIT': ('DÉVOILEMENT', K, 40, 100, "Frappe fort qui se|dérobe."),
 'THIEF': ('PLAGIAT', K, 45, 100, "Prend l'objet sans citer."),
 'BITE': ('IRONIE', K, 60, 100, "Peut faire perdre|contenance."),
 'FAINT_ATTACK': ('SOUS-ENTENDU', K, 60, None, "Touche toujours."),
 'CRUNCH': ('DÉCONSTRUIRE', K, 80, 100, "Peut réduire la|RIGUEUR."),
 # --- Institution
 'METAL_CLAW': ('TAMPON', I, 50, 95, "Peut augmenter la|FORCE."),
 'STEEL_WING': ('CIRCULAIRE', I, 70, 90, "Peut augmenter la|RÉSISTANCE."),
 'ICE_PUNCH': ('RIGIDITÉ', I, 75, 100, "Peut figer comme une|constitution."),
 'IRON_TAIL': ('TUTELLE', I, 100, 80, "Peut réduire la|RÉSISTANCE."),
 # --- Coutume
 'ROCK_THROW': ('USAGE', C, 50, 95, "On a toujours fait|comme ça."),
 'ROLLOUT': ('RÉPÉTITION', C, 30, 90, "Se renforce à chaque|répétition."),
 'ANCIENTPOWER': ('IMMÉMORIAL', C, 65, 100, "Peut tout augmenter."),
 'ROCK_SLIDE': ('COUTUME', C, 75, 90, "Peut faire perdre|contenance."),
 # --- Fiction
 'DRAGONBREATH': ('COMME SI', X, 80, 100, "Vraie parce qu'on la|suppose."),
 'AEROBLAST': ('PRÉSUPPOSER', X, 100, 95, "Fonde tout, et ne|repose sur rien."),
}
del M['TAKE_DOWN']
import textwrap
for k, v in M.items():
    assert len(v[0]) <= 12, v[0]
    l = textwrap.wrap(v[4].replace('- ', '').replace('-|', '').replace('|', ' '), 18, break_on_hyphens=False)
    if len(l) > 2 or max(map(len, l)) > 18:
        print('trop long :', k, l)
    M[k] = v[:4] + (l,)
# CT distribuées dans le jeu
CT = {'HEADBUTT': 'TM_HEADBUTT', 'TOXIC': 'TM_TOXIC', 'SUNNY_DAY': 'TM_SUNNY_DAY', 'RAIN_DANCE': 'TM_RAIN_DANCE', 'PROTECT': 'TM_PROTECT',
      'GIGA_DRAIN': 'TM_GIGA_DRAIN', 'THUNDERPUNCH': 'TM_THUNDERPUNCH', 'SHADOW_BALL': 'TM_SHADOW_BALL', 'STEEL_WING': 'TM_STEEL_WING',
      'REST': 'TM_REST', 'THIEF': 'TM_THIEF', 'HYPER_BEAM': 'TM_HYPER_BEAM', 'PSYCHIC_M': 'TM_PSYCHIC_M', 'DOUBLE_TEAM': 'TM_DOUBLE_TEAM', 'SWIFT': 'TM_SWIFT'}
