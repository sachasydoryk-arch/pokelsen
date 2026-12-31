"""Objets : constante -> (nom ≤12, description, prix ou None)."""
O = {
 'MASTER_BALL': ('CODE CIVIL', "Codifie tout, sans échec.", None), 'ULTRA_BALL': ('CODE ANNOTÉ', "Codifie très bien un CONCEPT.", 800),
 'GREAT_BALL': ('GRAND CODE', "Codifie mieux qu'un simple CODE.", 500), 'POKE_BALL': ('CODE', "Sert à codifier un CONCEPT sauvage.", 200),
 'ANTIDOTE': ('DISTINGUO', "Dissipe une CONTRADICTION.", 100), 'BURN_HEAL': ('LÉGITIMATION', "Rend légitime.", 200), 'ICE_HEAL': ('RÉVISION', "Dégèle une norme figée.", 200),
 'AWAKENING': ('SONNERIE', "Met fin à une VACANCE.", 200), 'PARLYZ_HEAL': ('DÉBLOCAGE', "Lève un BLOCAGE.", 200), 'FULL_HEAL': ('QPC', "Purge toute altération.", 500),
 'FULL_RESTORE': ('GRANDE CODIF', "Rétablit tout.", 2500), 'MAX_POTION': ('CAFÉ VIENNOIS', "", None), 'HYPER_POTION': ('THERMOS', "Rend 200 de COHÉRENCE.", 1000),
 'SUPER_POTION': ('CAFÉ DOUBLE', "Rend 50 de COHÉRENCE.", 500), 'POTION': ('CAFÉ', "Rend 20 de COHÉRENCE.", 200), 'ESCAPE_ROPE': ('Q. PRÉJUDIC.', "Renvoie ailleurs. Fait sortir.", 400),
 'REPEL': ('HUIS CLOS', "Éloigne les faibles.", 300), 'SUPER_REPEL': ('GRAND HUIS', "Huis clos prolongé.", 500), 'MAX_REPEL': ('SECRET', "Huis clos absolu.", 700),
 'RARE_CANDY': ('AGRÉGATION', "Un niveau. Nul ne sait comment.", None), 'NUGGET': ('PRIX THÈSE', "Se revend très bien.", 10000), 'REVIVE': ('RÉHABILITER', "Ranime un CONCEPT réfuté.", 1500), 'MAX_REVIVE': ('AMNISTIE', "Ranime tout à fait.", None),
 'X_ATTACK': ('FORCE PUBL.', "Hausse la FORCE au combat.", 500), 'X_DEFEND': ('BOUCLIER', "Hausse la RÉSIST. au combat.", 550), 'X_SPEED': ('RÉFÉRENDUM', "Hausse la CÉLÉRITÉ.", 350), 'X_SPECIAL': ('DICTIONNAIRE', "Hausse l'INTERPRÉT.", 350),
 'EXP_SHARE': ('CO-AUTEUR', "Partage l'XP sans rien écrire.", None), 'ETHER': ('ENCRE', "Rend 10 PP à une capacité.", 600), 'PP_UP': ('NOTE BLANCHE', "Augmente les PP.", None), 'ELIXER': ('ENCRIER', "Rend 10 PP à toutes.", None),
 'LEFTOVERS': ('SANDWICH', "Un peu de COH. à chaque tour.", None), 'QUICK_CLAW': ('COUPE-FILE', "Agit parfois en premier.", None), 'SCOPE_LENS': ('LOUPE', "Plus d'ULTRA VIRES.", None), 'KINGS_ROCK': ('BONNET', "Peut décontenancer.", None),
 'SPELL_TAG': ('THÉORIE PURE', "Renforce le type NORME.", None), 'CHARCOAL': ('GLAIVE', "Renforce le type DÉCISION.", None), 'MYSTIC_WATER': ('SURLIGNEUR', "Renforce le type TEXTE.", None), 'MIRACLE_SEED': ('GLAND SACRÉ', "Renforce le type JUSNAT.", None),
 'MAGNET': ('HERMINE', "Renforce le type RÉALISTE.", None), 'TWISTEDSPOON': ('STATISTIQUES', "Renforce le type SOCIO.", None), 'BLACKGLASSES': ('MONOCLE', "Renforce le type CRITIQUE.", None), 'METAL_COAT': ('ORGANIGRAMME', "Renforce le type INSTITUT.", None),
 'HARD_STONE': ('VIEUX GALET', "Renforce le type COUTUME.", None), 'PINK_BOW': ('GAZETTE', "Renforce le type FAIT.", None), 'DRAGON_FANG': ('PRÉFACE', "Renforce le type FICTION.", None),
 'BERRY': ('BISCUIT', "Grignoté au combat. +10 COH.", 50), 'GOLD_BERRY': ('MACARON', "Grignoté au combat. +30 COH.", 150), 'MIRACLEBERRY': ('AMENDEMENT', "Purge une altération seul.", None), 'EVERSTONE': ('CLAUSE GEL', "Empêche l'évolution.", None),
 'AMULET_COIN': ('BOURSE', "Double les honoraires.", None), 'LUCKY_EGG': ('POLYCOPIÉ', "Plus d'expérience.", None),
 # objets du scénario
 'PASS': ('FORMULAIRE', "Le A38. En trois exemplaires.", None), 'CARD_KEY': ('CLEF PRÉFET', "Ouvre la PRÉFECTURE.", None), 'S_S_TICKET': ('LETTRE', "Une lettre pour THÉMIS.", None),
 'MYSTERY_EGG': ('MANUSCRIT', "Un inédit. Illisible.", None), 'MACHINE_PART': ('TITRE TRAM', "Voyage gratuit sur le réseau.", None),
}
O['MAX_POTION'] = ('PSYCHÉ CAFÉ', "Rend toute la COHÉRENCE.", None)
import textwrap
for k, v in O.items():
    assert len(v[0]) <= 12, v
    l = textwrap.wrap(v[1], 18)
    if len(l) > 2: print('trop long', k, l)
    O[k] = (v[0], l, v[2])
