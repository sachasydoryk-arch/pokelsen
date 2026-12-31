"""Traduction de l'interface et des messages du moteur."""
import os
import re

ICI = os.path.dirname(os.path.abspath(__file__))
R = None
def lit(p): return open(os.path.join(R, p), encoding='utf-8').read()
def ecrit(p, s): open(os.path.join(R, p), 'w', encoding='utf-8').write(s)


def asm(t, fins):
    """texte compact -> lignes asm. | ligne suivante, || nouveau paragraphe, {r:var} chaîne, {d:var,o,c} nombre"""
    out = []
    pages = t.split('||')
    premier = True
    for i, pg in enumerate(pages):
        for j, l in enumerate(pg.split('|')):
            cmd = 'text' if premier else ('para' if j == 0 else ('line' if j == 1 else 'cont'))
            premier = False
            morc = [m for m in re.split(r'(\{[^}]*\})', l) if m]
            if not morc:
                out.append(f'\ttext_start' if cmd == 'text' else f'\t{cmd} ""'); continue
            larg = 0
            for k, m in enumerate(morc):
                suiv = k + 1 < len(morc)
                if m[0] == '{':
                    if k == 0:
                        out.append(f'\t{cmd} "@"' if cmd != 'text' else None)
                    a = m[3:-1]
                    larg += (10 if m[1] == 'r' and 'Mon' in a or a in ('wStringBuffer1', 'wStringBuffer2', 'wStringBuffer3', 'wStringBuffer4') else 12) if m[1] == 'r' else int(a.split(',')[-1])
                    out.append(f'\ttext_ram {a}' if m[1] == 'r' else '\ttext_decimal ' + ', '.join(a.split(',')))
                    if not suiv: out.append('\ttext_start')
                else:
                    larg += len(re.sub(r'<USER>|<TARGET>', 'x' * 15, re.sub(r'<PLAYER>', 'x' * 7, re.sub(r'<SCROLL>|<ENEMY>', '', m))))
                    c = cmd if k == 0 else 'text'
                    out.append(f'\t{c} "{m}' + ('@"' if suiv else '"'))
            if larg > 18: print('ligne trop longue :', l)
    out = [o for o in out if o]
    # text_start inutile avant une fin
    while out and out[-1] == '\ttext_start' and fins and fins[0].strip() not in ('done', 'prompt'): out.pop()
    # une chaîne ouverte doit être close avant les commandes de fin
    if fins and fins[0].strip() not in ('done', 'prompt') and out and re.match(r'\t(text|line|cont|para) ".*"$', out[-1]) and not out[-1].endswith('@"'):
        out[-1] = out[-1][:-1] + '@"'
    return out + fins


def applique(fichiers, table):
    tr = {}
    for l in open(os.path.join(ICI, '..', 'contenu', table), encoding='utf-8'):
        if '=' in l:
            k, v = l.rstrip('\n').split('=', 1); tr[k] = v
    vus = set()
    for p in fichiers:
        s = lit(p)
        def f(m):
            n = m[1].lstrip('_')
            if n.startswith('OakRating'):
                n = 'OakRating%02d' % min(7, 1 + (int(n[9:]) - 1) * 7 // 19)
            if n not in tr: return m[0]
            vus.add(n)
            fins = [l for l in m[3].rstrip('\n').split('\n') if l.strip() and not re.match(r'\t(text|line|cont|para|next|page|text_ram|text_decimal|text_start)\b', l) and not l.strip().startswith(';')]
            if len(fins) > 1 and fins[0].strip() in ('text_pause', 'text_low') and fins[1].strip() in ('prompt', 'done'): fins = fins[1:]
            return m[1] + m[2] + '\n'.join(asm(tr[n], fins)) + '\n\n'
        s = re.sub(r'^(\w+)(::?[^\n]*\n)((?:\t[^\n]*\n|;[^\n]*\n|\n(?=\t))+)\n?', f, s, flags=re.M)
        ecrit(p, s)
    if set(tr) - vus: print('textes sans cible :', set(tr) - vus)


C = {
 'engine/menus/menu_2.asm': [('MONEY', 'ARGENT'), ('None', 'Rien')],
 'engine/menus/scrolling_menu.asm': [('CANCEL', 'RETOUR')],
 'engine/menus/naming_screen.asm': [('NICKNAME?', 'SON NOM ?'), ('YOUR NAME?', 'TON NOM ?'), ("RIVAL'S NAME?", 'SON NOM ?'), ('BOX NAME?', 'NOM DE BOÎTE ?')],
 'engine/menus/start_menu.asm': [('.PokedexString:  db "#DEX@', '.PokedexString:  db "RÉPERT.@'), ('.PartyString:    db "#MON@', '.PartyString:    db "ÉQUIPE@'), ('.PackString:     db "PACK@', '.PackString:     db "SAC@'),
    ('db "SAVE@', 'db "SAUVER@'), ('db "OPTION@', 'db "OPTIONS@'), ('db "EXIT@', 'db "FERMER@'), ('db   "#MON"\n\tnext "database@', 'db   "CONCEPTS"\n\tnext "connus@'), ('db   "Party <PKMN>"\n\tnext "status@', 'db   "Tes"\n\tnext "CONCEPTS@'),
    ('db   "Contains"\n\tnext "items@', 'db   "Tes"\n\tnext "objets@'), ('db   "Your own"\n\tnext "status@', 'db   "Carte de"\n\tnext "thèse@'), ('db   "Save your"\n\tnext "progress@', 'db   "Verser au"\n\tnext "dossier@'),
    ('db   "Change"\n\tnext "settings@', 'db   "Canons et"\n\tnext "réglages@'), ('db   "Close this"\n\tnext "menu@', 'db   "Fermer ce"\n\tnext "menu@')],
 'engine/items/pack.asm': [('USE', 'UTILISER'), ('GIVE', 'DONNER'), ('TOSS', 'JETER'), ('SEL', 'SELECT'), ('QUIT', 'RETOUR')],
 'engine/pokemon/mon_stats.asm': [('"ATTACK"', '"FORCE"'), ('"DEFENSE"', '"RÉSIST."'), ('"SPCL.ATK"', '"INTERPR."'), ('"SPCL.DEF"', '"RIGUEUR"'), ('SPEED', 'CÉLÉRITÉ'), ('FNT', 'NUL'), ('"SLP@', '"VAC@'), ('"PSN@', '"CTR@'), ('"BRN@', '"ILL@'), ('"FRZ@', '"FIG@'), ('"PAR@', '"BLQ@')],
 'engine/pokemon/bills_pc.asm': [('DEPOSIT', 'DÉPOSER'), ('STATS', 'FICHE'), ('RELEASE', 'RELÂCHER'), ('CANCEL', 'RETOUR'), ('WITHDRAW', 'RETIRER'), ('MOVE', 'DÉPLACER'), ('PARTY <PK><MN>', 'ÉQUIPE'), ('Saving… Leave ON!', 'Sauvegarde…'), ('db "#MON@', 'db "CONCEPTS@'),
    ('CURRENT', 'ACTUELLE'), ('SWITCH', 'CHOISIR'), ('NAME', 'NOMMER'), ('PRINT', '-'), ('QUIT', 'RETOUR'), ('Choose a BOX.', 'Quelle BOÎTE ?'), ("What's up?", 'Que faire ?'), ("There's no #MON.", 'Aucun CONCEPT.'),
    ('Choose a <PK><MN>.', 'Quel CONCEPT ?'), ('Release <PK><MN>?', 'Le relâcher ?'), ('Move to where?', 'Où le déplacer ?'), ("It's your last <PK><MN>!", "C'est le dernier !"), ("There's no room!", 'Plus de place !'),
    ('No more usable <PK><MN>!', 'Plus de valide !'), ('Remove MAIL.', 'Retire la LETTRE.'), ('Released <PK><MN>.', 'Relâché.'), ('"Bye,@', '"Adieu @'), ('"Stored @', '"Rangé : @'), ('"Got @', '"Pris : @'), ('"Non.@', '"Non.@'),
    ('The BOX is full.', 'BOÎTE pleine.'), ("The party's full!", 'Équipe pleine !'), ('No releasing EGGS!', 'Impossible.')],
 'engine/pokemon/stats_screen.asm': [('"STATUS/"', '"ÉTAT/"'), ('EXP POINTS', 'POINTS EXP'), ('LEVEL UP', 'NIV. SUIV.'), ('"TO@"', '"AU@"'), ('ITEM', 'TIENT'), ('MOVE', 'CAP.'), ('OT/', 'DO/')],
 'engine/pokedex/pokedex.asm': [('"SEEN"', '"VUS"'), ('"OWN"', '"PRIS"'), ('"HT  ?", $5e, "??", $5f, -1', '"RG ???????", -1'), ('"WT   ???lb"', '"          "'), ('" PAGE AREA CRY PRNT"', '" PAGE  --  CRI  -- "'),
    ('"NEW #DEX MODE"', '"ORDRE DOCTRINAL"'), ('"OLD #DEX MODE"', '"ORDRE NUMÉRIQUE"'), ('"A to Z MODE"', '"ORDRE ALPHABÉT."'), ('"TYPE1"', '"TYPE1"'), ('"BEGIN SEARCH!!"', '"CHERCHER !"'), ('next "CANCEL"', 'next "RETOUR"'),
    ('"SEARCH RESULTS"', '"RÉSULTATS"'), ('"    FOUND!"', '"    TROUVÉ !"'), ('"<PK><MN> are listed by"', '"Classement par"'), ('"evolution type.@"', '"école.@"'), ('"official type.@"', '"numéro.@"'), ('"<PK><MN> are listed"', '"Classement"'), ('"alphabetically.@"', '"alphabétique.@"'),
    ('"Changing modes."', '"Un instant,"'), ('"Please wait.@"', '"je reclasse.@"'), ('"The specified type"', '"Aucun CONCEPT de"'), ('"was not found.@"', '"ce type.@"')],
 'home/names.asm': [('db "TM"', 'db "CT"'), ('db "HM"', 'db "CS"')],
 'home/menu.asm': [('YES', 'OUI'), ('NO', 'NON')],
 'engine/rtc/timeset.asm': [('"NITE@"', '"NUIT@"'), ('"MORN@"', '"MATIN@"'), ('"DAY@"', '"JOUR@"')],
 'home/text.asm': [('Enemy ', 'Adv. ')],
 'data/battle/stat_names.asm': [('"ATTACK"', '"FORCE"'), ('"DEFENSE"', '"RÉSIST."'), ('"SPEED"', '"CÉLÉRITÉ"'), ('"SPCL.ATK"', '"INTERPR."'), ('"SPCL.DEF"', '"RIGUEUR"'), ('"ACCURACY"', '"PRÉCIS."'), ('"EVASION"', '"ESQUIVE"'), ('"ABILITY"', '"ENSEMBLE"')],
 'data/text/name_input_chars.asm': [('"UPPER  DEL   END "', '"MAJUS  EFF   FIN "'), ('"lower  DEL   END "', '"minus  EFF   FIN "')],
 'data/player_names.asm': [('NEW NAME', 'AUTRE NOM'), ('CHRIS', 'SACHA'), ('MAT', 'HANS'), ('ALLAN', 'LÉONIE'), ('JON', 'MERKL'), (' NAME ', ' NOM ')],
 'engine/menus/trainer_card.asm': [('"NAME/"', '"NOM/"'), ('"MONEY@"', '"ARGENT@"'), ('"#DEX"', '"RÉPERT."'), ('PLAY TIME', 'TEMPS'), ('  BADGES▶', 'COMPÉT.▶')],
 'engine/menus/main_menu.asm': [('CONTINUE', 'CONTINUER'), ('NEW GAME', 'NOUV. PARTIE'), ('OPTION', 'OPTIONS'), ('TIME NOT SET', 'SANS HEURE'), ('SUN', 'DIMANCHE'), ('"MON@', '"LUNDI@'), ('TUES', 'MARDI'), ('WEDNES', 'MERCREDI'), ('THURS', 'JEUDI'), ('FRI', 'VENDREDI'), ('SATUR', 'SAMEDI'), ('"DAY@', '"@')],
 'engine/menus/options_menu.asm': [('"TEXT SPEED<LF>"', '"TEXTE<LF>"'), ('"BATTLE SCENE<LF>"', '"ANIMATIONS<LF>"'), ('"BATTLE STYLE<LF>"', '"STYLE DE COMBAT<LF>"'), ('"SOUND<LF>"', '"SON<LF>"'), ('"PRINT<LF>"', '"INTERPRÉTATION<LF>"'), ('"MENU ACCOUNT<LF>"', '"AIDE DU MENU<LF>"'), ('"FRAME<LF>"', '"CADRE<LF>"'),
    ('CANCEL', 'RETOUR'), ('FAST', 'VITE'), ('MID ', 'MOY.'), ('SLOW', 'LENT'), ('"ON @', '"OUI@'), ('"OFF@', '"NON@'), ('SHIFT', 'LIBRE'), ('SET  ', 'FIXE ')],
 'engine/menus/intro_menu.asm': [('"BOX@', '"BOÎTE@'), ('"PLAYER@', '"NOM@'), ('BADGES', 'COMPÉT.'), ('"#DEX@', '"CONCEPTS@'), ('TIME', 'TEMPS'), ('PLAYER <PLAYER>', 'NOM    <PLAYER>'), ('"???@', '"GERBER@'), ('"MOM@', '"MÈRE@'), ('"CHRIS"', '"SACHA"')],
 'engine/battle/core.asm': [('"Your@', '"Ton@'), ('"Enemy@', '"Adv.@'), ('Disabled!', 'Suspendue')],
 'engine/battle/menu.asm': [('FIGHT', 'DÉBAT'), ('"<PKMN>@', '"THÈSE@'), ('PACK', 'SAC'), ('RUN', 'FUITE')],
 'engine/items/mart.asm': [('BUY', 'ACHETER'), ('SELL', 'VENDRE'), ('QUIT', 'QUITTER'), ('menu_coords 0, 0, 7, 8', 'menu_coords 0, 0, 10, 8')],
 'engine/items/tmhm.asm': [('CANCEL', 'RETOUR')],
 'engine/items/item_effects.asm': [('HEALTH', 'COHÉR.'), ('"ATTACK@', '"FORCE@'), ('"DEFENSE@', '"RÉSIST.@'), ('"SPEED@', '"CÉLÉRITÉ@'), ('SPECIAL', 'INTERPR.')],
 'engine/pokemon/mon_menu.asm': [('GIVE', 'DONNER'), ('TAKE', 'PRENDRE'), ('Where?', 'Où ?'), ('ATK/', 'FOR/')],
 'data/mon_menu.asm': [('"STATS"', '"FICHE"'), ('"SWITCH"', '"ORDRE"'), ('"ITEM"', '"OBJET"'), ('"CANCEL"', '"RETOUR"'), ('"MOVE"', '"CAPACITÉS"'), ('"MAIL"', '"COURRIER"')],
 'engine/pokemon/mon_submenu.asm': [('SWITCH', 'ORDRE'), ('STATS', 'FICHE'), ('CANCEL', 'RETOUR')],
 'engine/pokemon/party_menu.asm': [('CANCEL', 'RETOUR'), ('"ABLE@', '"APTE@'), ('NOT ABLE', 'INAPTE'), ('Choose a #MON.', 'Quel CONCEPT ?'), ('Use on which <PK><MN>?', 'Pour qui ?'), ('Which <PK><MN>?', 'Lequel ?'), ('Teach which <PK><MN>?', 'Qui doit apprendre ?'), ('Move to where?', 'Le placer où ?'),
    ('To which <PK><MN>?', 'À qui ?'), ('You have no <PK><MN>!', 'Aucun CONCEPT !')],
 'engine/pokemon/bills_pc_top.asm': [('WITHDRAW <PK><MN>', 'RETIRER'), ('DEPOSIT <PK><MN>', 'DÉPOSER'), ('CHANGE BOX', 'CHANGER BOÎTE'), ('MOVE <PK><MN> W/O MAIL', 'DÉPLACER'), ('SEE YA!', 'QUITTER')],
 'engine/events/pokecenter_pc.asm': [("<PLAYER>'s PC", 'CASIER'), ("BILL's PC", 'ARCHIVES'), ("PROF.OAK's PC", 'THÉMIS'), ('HALL OF FAME', 'LAURÉATS'), ('TURN OFF', 'ÉTEINDRE'), ('WITHDRAW ITEM', 'RETIRER'), ('DEPOSIT ITEM', 'DÉPOSER'), ('TOSS ITEM', 'JETER'), ('MAIL BOX', 'COURRIER'), ('DECORATION', 'DÉCORER'), ('LOG OFF', 'QUITTER')],
 'data/items/pocket_names.asm': [('ITEM POCKET', 'OBJETS'), ('KEY POCKET', 'IMPORTANT'), ('BALL POCKET', 'CODES'), ('TM POCKET', 'THÈSES')],
}


def chaines():
    for p, l in C.items():
        s = lit(p)
        for a, b in l:
            if '"' not in a:
                for g in ('"%s@', '"%s"', '"%s'):
                    if g % a in s: a, b = g % a, g % b; break
            if a not in s: print('chaîne introuvable :', p, a); continue
            s = s.replace(a, b)
        ecrit(p, s)


def tout(racine):
    global R
    R = racine
    chaines()
    applique(['data/text/battle.asm'], 'textes_combat.txt')
    applique(['data/text/common_1.asm', 'data/text/common_2.asm', 'data/text/common_3.asm'], 'textes_communs.txt')
    applique(['data/text/std_text.asm'], 'textes_std.txt')
