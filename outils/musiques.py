"""Musiques : arrangements pour trois voix de Game Boy d'oeuvres du domaine public.

Notation : hauteur scientifique / durée en doubles croches. « r » silence, « ~ » prolonge la note précédente.
"""
import os, re
R = None
def lit(p): return open(os.path.join(R, p), encoding='utf-8').read()
def ecrit(p, s): open(os.path.join(R, p), 'w', encoding='utf-8').write(s)

# nom : (titre, noires/min, [voix1 (carré), voix2 (carré), voix3 (onde, basse)], emplacements, (réglages voix 1), (réglages voix 2))
S = {}
def rep(s, n): return ' '.join([s] * n)

S['ArtFugue'] = ("J.-S. Bach, L'Art de la fugue, contrepoint I (exposition)", 76, [
    rep('r/64', 1) + ' A4/8 D5/8 C5/8 A4/8 G#4/8 A4/4 B4/4 C5/8 ~/2 D5/2 C5/2 B4/2 A4/4 B4/4 C5/4 D5/4 E5/4 D5/2 C5/2 B4/4 E5/4 A4/8 D5/4 C5/4 B4/2 A4/2 G4/2 F4/2 E4/2 F4/2 G4/2 A4/2 F4/8 E4/8 D4/16',
    'D4/8 A4/8 F4/8 D4/8 C#4/8 D4/4 E4/4 F4/8 ~/2 G4/2 F4/2 E4/2 D4/4 E4/2 F4/2 G4/4 A4/2 G4/2 F4/4 E4/2 F4/2 E4/4 D4/4 C4/4 E4/4 F4/8 A3/4 G#3/4 A3/8 ~/4 E4/4 A4/4 G4/4 F4/8 E4/8 D4/4 E4/4 F4/4 E4/4 D4/4 C#4/4 D4/16',
    'r/128 D3/8 A3/8 F3/8 D3/8 C#3/8 D3/4 E3/4 F3/8 ~/2 G3/2 F3/2 E3/2 D3/8 A2/8 D2/16'], ['TitleScreen', 'MainMenu', 'HallOfFame'], (1, 9, 5), (2, 8, 5))
_m = 'r/4 F#5/4 A5/4 G5/4 F#5/4 C#5/4 B4/4 C#5/4 D5/4 A4/12 '
S['Gymnopedie'] = ('E. Satie, Gymnopédie nº 1 (1888)', 78, [
    'r/48 ' + _m + 'F#4/12 ~/12 ~/12 ~/12 ' + _m + 'C#5/12 F#5/12 E4/12 ~/12 ~/12 A4/4 B4/4 C5/4 E5/4 D5/4 B4/4 D5/4 C5/4 B4/4 D5/12 ~/8 D5/4 E5/4 F5/4 G5/4 A5/4 C5/4 D5/4 E5/4 D5/4 B4/4 D5/12 ~/12',
    rep('r/4 F#4/8 r/4 F#4/8', 2) + ' ' + rep('r/4 D4/8 r/4 C#4/8', 14) + ' r/4 F4/8 r/4 F4/8',
    rep('G2/12 D2/12', 16) + ' G2/12 D2/12'], ['NewBarkTown', 'AzaleaTown'], (2, 8, 5), (0, 5, 3))
_p = 'E5/2 G#5/2 G#5/2 G#5/2 F#5/1 E5/1 B5/6 B5/1 A5/1 G#5/2 G#5/2 G#5/2 F#5/1 E5/1 B5/6 B5/1 A5/1 G#5/2 A5/1 B5/1 A5/2 G#5/2 F#5/2 D#5/2 B4/4 '
_p2 = 'E5/2 B5/2 A5/2 G#5/2 A5/1 B5/1 C#6/2 B5/4 E5/2 B5/2 A5/2 G#5/2 A5/1 B5/1 C#6/2 B5/4 E5/2 C#6/2 B5/2 A5/2 G#5/2 F#5/1 E5/1 F#5/4 E5/8 '
S['Printemps'] = ('A. Vivaldi, Le Printemps (1725)', 104, [
    _p + _p + _p2 + _p2,
    rep('E5/2 E5/2 E5/2 E5/2 D#5/1 C#5/1 G#5/6 G#5/1 F#5/1 E5/2 E5/2 E5/2 D#5/1 C#5/1 G#5/6 G#5/1 F#5/1 E5/2 F#5/1 G#5/1 F#5/2 E5/2 D#5/2 B4/2 F#4/4', 2) + ' ' + rep('G#4/2 G#4/2 B4/2 B4/2 C#5/2 E5/2 G#4/4 G#4/2 G#4/2 B4/2 B4/2 C#5/2 E5/2 G#4/4 G#4/2 A4/2 G#4/2 F#4/2 E4/2 D#4/2 D#4/4 E4/8', 2),
    'E3/2 ' + rep(rep('E3/4', 9) + ' E3/2 B2/2 B2/4 B2/2 B2/2 B2/2', 1).replace('B2/4 B2/2 B2/2 B2/2', 'B2/8') + ' E3/2 ' + rep('E3/4', 9) + ' E3/2 B2/2 B2/8 ' + rep('E3/4 E3/4 A2/4 E3/4 E3/4 E3/4 A2/4 E3/4 E3/2 A2/2 E3/2 A2/2 B2/4 B2/4 E2/8', 2)], ['VioletCity', 'GoldenrodCity', 'CherrygroveCity'], (2, 9, 3), (1, 6, 2))
_a = 'D5/4 G4/2 A4/2 B4/2 C5/2 D5/4 G4/4 G4/4 E5/4 C5/2 D5/2 E5/2 F#5/2 G5/4 G4/4 G4/4 C5/4 D5/2 C5/2 B4/2 A4/2 B4/4 C5/2 B4/2 A4/2 G4/2 '
_b = 'B5/4 G5/2 A5/2 B5/2 G5/2 A5/4 D5/2 E5/2 F#5/2 D5/2 G5/4 E5/2 F#5/2 G5/2 D5/2 C#5/4 B4/2 C#5/2 A4/4 A4/2 B4/2 C#5/2 D5/2 E5/2 F#5/2 G5/4 F#5/4 E5/4 F#5/4 A4/4 C#5/4 D5/12 '
S['Menuet'] = ('C. Petzold, Menuet en sol (cahier d\'Anna Magdalena Bach)', 116, [
    _a + 'F#4/4 G4/2 A4/2 B4/2 G4/2 A4/12 ' + _a + 'A4/4 B4/2 A4/2 G4/2 F#4/2 G4/12 ' + _b,
    rep('r/12 r/4 D4/4 D4/4', 4) + ' ' + rep('r/12 r/4 D4/4 D4/4', 4) + ' ' + rep('r/4 D5/4 D5/4 r/4 A4/4 A4/4', 4),
    'G3/8 A3/4 B3/12 C4/12 B3/12 A3/12 G3/12 D4/4 B3/4 G3/4 D4/4 D3/2 C4/2 B3/2 A3/2 B3/8 A3/4 G3/4 B3/4 G3/4 C4/12 B3/4 C4/2 B3/2 A3/2 G3/2 A3/8 F#3/4 G3/8 B3/4 C4/4 D4/4 D3/4 G3/8 G2/4 G3/12 F#3/12 E3/4 G3/4 E3/4 A3/8 A2/4 A3/12 B3/4 D4/4 C#4/4 D4/4 F#3/4 A3/4 D4/4 D3/4 C4/4'], ['Route29', 'Route30', 'Route37', 'ShowMeAround'], (2, 9, 3), (0, 4, 2))
_mm = 'B5/2 G#5/2 F#5/2 E5/2 F#5/2 G#5/2 B5/2 G#5/2 F#5/2 E5/2 F#5/1 G#5/1 F#5/1 G#5/1 B5/2 G#5/2 B5/2 C#6/2 G#5/2 C#6/2 B5/2 G#5/2 F#5/2 E5/6 '
S['Matin'] = ('E. Grieg, Au matin (Peer Gynt, 1875)', 92, [
    _mm + _mm.replace('B5', 'D#6').replace('G#5', 'B5').replace('F#5', 'A#5').replace('E5', 'G#5').replace('C#6', 'E6') + _mm + 'B5/6 A5/6 G#5/6 F#5/6 E5/12 r/12',
    rep('E4/6 G#4/6', 4) + ' ' + rep('D#4/6 G#4/6', 4) + ' ' + rep('E4/6 G#4/6', 4) + ' G#4/6 F#4/6 E4/6 D#4/6 E4/12 r/12',
    rep('E3/12', 4) + ' ' + rep('G#2/12', 4) + ' ' + rep('E3/12', 4) + ' E3/12 B2/12 E2/24'], ['Route36', 'UnionCave'], (2, 9, 4), (1, 5, 5))
DANUBE = 'DDDDDDAA' 'AAAAAADD' 'DDDDDDEE' 'EEDDDAA'
S['BeauDanube'] = ('J. Strauss fils, Le Beau Danube bleu (1866)', 168, [
    'D4/4 D4/4 F#4/4 A4/4 A4/4 r/4 A5/4 A5/4 r/4 F#5/4 F#5/4 r/4 D4/4 D4/4 F#4/4 A4/4 A4/4 r/4 A5/4 A5/4 r/4 G5/4 G5/4 r/4 C#4/4 C#4/4 E4/4 B4/4 B4/4 r/4 B5/4 B5/4 r/4 G5/4 G5/4 r/4 C#4/4 C#4/4 E4/4 B4/4 B4/4 r/4 B5/4 B5/4 r/4 F#5/4 F#5/4 r/4 '
    + 'D4/4 D4/4 F#4/4 A4/4 D5/4 r/4 D6/4 D6/4 r/4 A5/4 A5/4 r/4 D4/4 D4/4 F#4/4 A4/4 D5/4 r/4 D6/4 D6/4 r/4 B5/4 B5/4 r/4 E4/4 E4/4 G4/4 B4/4 B4/12 ~/4 G#4/4 A4/4 F#5/12 ~/4 D5/4 F#4/4 F#4/8 E4/4 B4/8 A4/4 D4/4 r/4',
    'r/4 ' + ' '.join({'D': 'r/4 F#4/4 F#4/4', 'A': 'r/4 G4/4 G4/4', 'E': 'r/4 G4/4 G4/4'}[k] for k in DANUBE) + ' F#4/8',
    'r/4 ' + ' '.join({'D': ('D3/12', 'A2/12'), 'A': ('A2/12', 'E3/12'), 'E': ('E3/12', 'B2/12')}[k][i % 2] for i, k in enumerate(DANUBE)) + ' D3/8'], ['EcruteakCity'], (2, 9, 3), (0, 5, 1))
T = lambda a, b, c, n=1: rep(f'{a}/2 {b}/2 {c}/2', n)
S['ClairLune'] = ('L. van Beethoven, sonate op. 27 nº 2, 1er mouvement (1801)', 84, [
    'r/96 ' + 'r/18 G#4/4 G#4/2 G#4/18 G#4/4 G#4/2 G#4/12 A4/12 G#4/12 F#4/6 B4/6 E4/24 r/24',
    T('G#3', 'C#4', 'E4', 4) + ' ' + T('G#3', 'C#4', 'E4', 4) + ' ' + T('A3', 'C#4', 'E4', 2) + ' ' + T('A3', 'D4', 'F#4', 2) + ' G#3/2 C4/2 F#4/2 G#3/2 C#4/2 E4/2 G#3/2 C#4/2 D#4/2 F#3/2 C4/2 D#4/2 ' + T('E3', 'G#3', 'C#4', 1) + ' ' + T('G#3', 'C#4', 'E4', 3) + ' ' + T('G#3', 'D#4', 'F#4', 4) + ' ' + T('G#3', 'C#4', 'E4', 2) + ' ' + T('A3', 'C#4', 'F#4', 2) + ' ' + T('G#3', 'B3', 'E4', 2) + ' ' + T('A3', 'B3', 'D#4', 2) + ' ' + T('G#3', 'B3', 'E4', 4) + ' ' + T('G#3', 'C#4', 'E4', 4),
    'C#3/24 B2/24 A2/12 F#2/12 G#2/12 G#2/12 C#3/24 C3/24 C#3/12 F#2/12 B2/12 B2/12 E2/24 C#2/24'], ['TinTower', 'DarkCave', 'LakeOfRage'], (2, 8, 5), (1, 6, 5))
_k = lambda t: t
S['RoiMontagne'] = ("E. Grieg, Dans l'antre du roi de la montagne (1875)", 132, [
    rep('B3/2 C#4/2 D4/2 E4/2 F#4/2 D4/2 F#4/4 F4/2 C#4/2 F4/4 E4/2 C4/2 E4/4 B3/2 C#4/2 D4/2 E4/2 F#4/2 D4/2 F#4/2 B4/2 A4/2 F#4/2 D4/2 F#4/2 A4/8', 2) + ' ' + rep('F#4/2 G#4/2 A#4/2 B4/2 C#5/2 A#4/2 C#5/4 D5/2 A#4/2 D5/4 C#5/2 A#4/2 C#5/4 F#4/2 G#4/2 A#4/2 B4/2 C#5/2 A#4/2 C#5/4 D5/2 A#4/2 D5/4 C#5/8', 2),
    rep(rep('r/2 F#3/2', 16), 2) + ' ' + rep(rep('r/2 C#4/2', 16), 2), rep(rep('B2/4 F#2/4', 8), 2) + ' ' + rep(rep('F#2/4 C#3/4', 8), 2)], ['RocketHideout', 'RocketBattle', 'LookRocket'], (0, 10, 2), (1, 5, 1))
def ar(a, b, c, bas, n=2): return rep(f'{bas}/1 {a}/1 {b}/1 {c}/1', 4 * n // 2)
_up = lambda a, b, c: f'{a}4/1 {b}4/1 {c}4/1 {a}5/1 {b}5/1 {c}5/1 {a}5/1 {b}5/1'
S['ClairLune3'] = ('L. van Beethoven, sonate op. 27 nº 2, finale (1801)', 152, [
    rep('G#3/1 C#4/1 E4/1 G#4/1 C#4/1 E4/1 G#4/1 C#5/1 E4/1 G#4/1 C#5/1 E5/1 G#5/2 G#5/2', 2) + ' ' + rep('G#3/1 C4/1 D#4/1 G#4/1 C4/1 D#4/1 G#4/1 C5/1 D#4/1 G#4/1 C5/1 D#5/1 G#5/2 G#5/2', 2) + ' '
    + rep('G#3/1 C#4/1 F4/1 G#4/1 C#4/1 F4/1 G#4/1 C#5/1 F4/1 G#4/1 C#5/1 F5/1 G#5/2 G#5/2', 1) + ' ' + rep('A3/1 C#4/1 F#4/1 A4/1 C#4/1 F#4/1 A4/1 C#5/1 F#4/1 A4/1 C#5/1 F#5/1 A5/2 A5/2', 1) + ' ' + 'G#4/2 F#4/1 E4/1 F#4/2 E4/1 D#4/1 E4/2 D#4/1 C#4/1 D#4/2 C4/2 C#5/1 E5/1 D#5/1 C#5/1 C5/1 D#5/1 C#5/1 C5/1 G#4/4 G#5/4',
    rep('r/12 G#4/2 G#4/2', 2) + ' ' + rep('r/12 D#4/2 D#4/2', 2) + ' r/12 F4/2 F4/2 r/12 F#4/2 F#4/2 E4/4 D#4/4 C#4/4 C4/4 E4/4 D#4/4 C4/4 C5/4',
    rep(rep('C#3/2 G#2/2', 4), 2) + ' ' + rep(rep('C3/2 G#2/2', 4), 2) + ' ' + rep('B2/2 G#2/2', 4) + ' ' + rep('A2/2 F#2/2', 4) + ' ' + rep('G#2/2 G#3/2', 8)], ['JohtoWildBattle', 'JohtoWildBattleNight'], (2, 11, 2), (0, 8, 1))
_t1 = 'B4/1 A4/1 G#4/1 A4/1 C5/4 D5/1 C5/1 B4/1 C5/1 E5/4 F5/1 E5/1 D#5/1 E5/1 B5/1 A5/1 G#5/1 A5/1 B5/1 A5/1 G#5/1 A5/1 C6/4 '
_t2 = 'A5/2 C6/2 B5/2 A5/2 G5/2 A5/2 B5/2 A5/2 G5/2 A5/2 B5/2 A5/2 G5/2 F#5/2 E5/4 '
S['MarcheTurque'] = ('W. A. Mozart, Rondo alla turca (vers 1783)', 132, [
    _t1 + _t2 + _t1 + _t2 + rep('E5/2 F5/2 G5/2 G5/2 A5/1 G5/1 F5/1 E5/1 D5/4 E5/2 F5/2 G5/2 G5/2 A5/1 G5/1 F5/1 E5/1 D5/4 C5/2 D5/2 E5/2 E5/2 F5/1 E5/1 D5/1 C5/1 B4/4 C5/2 D5/2 E5/2 E5/2 F5/1 E5/1 D5/1 C5/1 B4/4', 1),
    rep('r/4 ' + rep('C5/2 E5/2', 7) + ' E5/4 E5/2 G5/2 G5/2 E5/2 E5/2 G5/2 G5/2 E5/2 E5/2 G5/2 G5/2 D#5/2 B4/4', 2) + ' ' + rep('C5/4 E5/4 B4/8', 4),
    rep('r/4 ' + rep('A2/2 E3/2', 7) + ' E3/4 E3/2 B2/2 E3/2 B2/2 E3/2 B2/2 E3/2 B2/2 B2/2 B2/2 E3/4 E3/2 E3/2', 2) + ' ' + rep('C3/4 C3/4 G2/8', 2) + ' ' + rep('A2/4 A2/4 E2/8', 2)], ['JohtoTrainerBattle'], (2, 11, 2), (1, 6, 1))
_s = 'Eb5/2 D5/2 D5/4 Eb5/2 D5/2 D5/4 Eb5/2 D5/2 D5/4 Bb5/4 r/4 Bb5/2 A5/2 G5/4 G5/2 F5/2 Eb5/4 Eb5/2 D5/2 C5/4 C5/4 r/4 D5/2 C5/2 C5/4 D5/2 C5/2 C5/4 D5/2 C5/2 C5/4 A5/4 r/4 A5/2 G5/2 F#5/4 F#5/2 Eb5/2 D5/4 D5/2 C5/2 Bb4/4 Bb4/4 r/4 '
S['Symphonie40'] = ('W. A. Mozart, symphonie nº 40 (1788)', 208, [
    _s + _s.replace('Bb4/4 Bb4/4 r/4', 'Bb4/4 Bb5/8') , rep(rep('G4/2 Bb4/2 D4/2 Bb4/2', 8) + ' ' + rep('C4/2 Eb4/2 A4/2 Eb4/2', 4) + ' ' + rep('D4/2 F#4/2 A4/2 F#4/2', 3) + ' G4/2 Bb4/2 D4/2 Bb4/2', 2),
    rep(rep('G2/8', 8) + ' ' + rep('A2/8', 4) + ' ' + rep('D3/8', 3) + ' G2/8', 2)], ['JohtoGymBattle', 'KantoGymBattle'], (2, 11, 3), (0, 6, 1))
S['Symphonie5'] = ('L. van Beethoven, symphonie nº 5 (1808)', 208, [
    'r/2 G5/2 G5/2 G5/2 Eb5/8 r/2 F5/2 F5/2 F5/2 D5/8 ~/8 ' + 'r/8 r/8 r/8 r/2 G4/2 G4/2 G4/2 Eb4/8 ' + 'r/2 G5/2 G5/2 G5/2 Eb5/8 ~/8 r/2 G5/2 G5/2 G5/2 D5/8 ~/8 ' + 'r/2 G5/2 G5/2 F5/2 Eb5/4 G5/2 G5/2 F5/2 D5/6 C5/4 G4/4 r/2 G5/2 G5/2 F5/2 Eb5/4 C6/4 B5/4 G5/4 C6/8',
    'r/2 G4/2 G4/2 G4/2 Eb4/8 r/2 F4/2 F4/2 F4/2 D4/8 ~/8 ' + 'r/2 G4/2 G4/2 G4/2 Eb4/8 r/2 Ab4/2 Ab4/2 Ab4/2 G4/8 ~/8 ' + 'C5/8 C5/8 C5/8 B4/8 B4/8 B4/8 ' + 'C5/8 Eb5/8 D5/8 B4/8 C5/8 Eb5/8 D5/8 G4/8',
    'r/2 G3/2 G3/2 G3/2 Eb3/8 r/2 F3/2 F3/2 F3/2 D3/8 ~/8 ' + 'C3/8 C3/8 C3/8 C3/8 C3/8 ' + 'C3/2 C3/2 C3/2 C3/2 C3/8 C3/8 G2/2 G2/2 G2/2 G2/2 G2/8 G2/8 ' + 'C3/8 C3/8 G2/8 G2/8 C3/8 C3/8 G2/8 C3/8'], ['RivalBattle', 'ChampionBattle', 'SuicuneBattle'], (2, 12, 3), (1, 9, 3))
S['Joie'] = ("L. van Beethoven, Ode à la joie (1824)", 132, [
    rep('F#5/4 F#5/4 G5/4 A5/4 A5/4 G5/4 F#5/4 E5/4 D5/4 D5/4 E5/4 F#5/4', 1) + ' F#5/6 E5/2 E5/8 F#5/4 F#5/4 G5/4 A5/4 A5/4 G5/4 F#5/4 E5/4 D5/4 D5/4 E5/4 F#5/4 E5/6 D5/2 D5/8',
    'D5/4 D5/4 E5/4 F#5/4 F#5/4 E5/4 D5/4 C#5/4 A4/4 A4/4 C#5/4 D5/4 D5/6 C#5/2 C#5/8 D5/4 D5/4 E5/4 F#5/4 F#5/4 E5/4 D5/4 C#5/4 A4/4 A4/4 C#5/4 D5/4 C#5/6 A4/2 A4/8',
    'D3/8 A2/8 D3/8 A2/8 D3/8 A2/8 D3/8 A2/8 D3/8 A2/8 D3/8 A2/8 D3/8 A2/8 A2/8 D3/8'], ['TrainerVictory', 'WildPokemonVictory', 'GymLeaderVictory', 'SuccessfulCapture'], (2, 11, 3), (1, 8, 3))
S['Canon'] = ('J. Pachelbel, Canon en ré (vers 1690)', 72, [
    'F#5/4 E5/4 D5/4 C#5/4 B4/4 A4/4 B4/4 C#5/4 D5/2 F#5/2 A5/2 G5/2 F#5/2 D5/2 F#5/2 E5/2 D5/2 B4/2 D5/2 A5/2 G5/2 B5/2 A5/2 G5/2 F#5/2 D5/2 E5/2 C#6/2 D6/2 F#6/2 A5/2 A5/2 B5/2 G5/2 A5/2 F#5/2 D5/2 D6/2 C#6/2 C#6/2',
    'r/32 F#4/4 E4/4 D4/4 C#4/4 B3/4 A3/4 B3/4 C#4/4 D4/4 C#4/4 B3/4 A3/4 G3/4 F#3/4 G3/4 E3/4', rep('D3/4 A2/4 B2/4 F#2/4 G2/4 D2/4 G2/4 A2/4', 3)], ['PokemonCenter'], (2, 9, 4), (1, 6, 4))
S['PetiteFugue'] = ('J.-S. Bach, fugue en sol mineur BWV 578', 84, [
    'G4/4 D5/4 Bb4/6 A4/2 G4/2 Bb4/2 A4/2 G4/2 F#4/2 A4/2 D4/4 G4/2 D4/2 A4/2 D4/2 Bb4/2 A4/1 G4/1 A4/2 D4/2 G4/2 D4/1 G4/1 A4/2 D4/1 A4/1 Bb4/2 A4/1 G4/1 A4/1 D4/1 D5/1 C5/1 Bb4/1 A4/1 G4/1 Bb4/1 A4/1 G4/1 F#4/1 A4/1 G4/1 D4/1 G4/1 A4/1 Bb4/1 C5/1 D5/1 E5/1 F5/1 E5/1 D5/1 F5/1 E5/1 D5/1 C#5/1 E5/1 D5/8 ' + 'D5/2 C5/2 Bb4/2 A4/2 Bb4/4 C5/4 A4/4 D5/4 G4/4 F#4/2 G4/2 A4/4 D5/2 C5/2 Bb4/4 A4/4 G4/4 F#4/4 G4/16',
    'r/108 D4/4 A4/4 F4/6 E4/2 D4/2 F4/2 E4/2 D4/2 C#4/2 E4/2 A3/4 D4/2 A3/2 E4/2 A3/2 F4/2 E4/1 D4/1 E4/4 D4/4 D4/8'.replace('r/108', 'r/104') + ' ', 'G2/16 ' + 'G2/8 D2/8 G2/8 A2/8 G2/8 D2/8 G2/8 D2/8 G2/8 A2/8 D2/8 G2/8 F2/8 A2/8 D3/8 G2/8 D2/8 G2/8'], ['Gym', 'ElmsLab'], (2, 9, 3), (1, 7, 3))

S['Cancan'] = ("J. Offenbach, galop d'Orphée aux Enfers (1858)", 168, [
    'C5/8 D5/2 F5/2 E5/2 D5/2 G5/4 G5/4 G5/2 A5/2 E5/2 F5/2 D5/4 D5/4 D5/2 F5/2 E5/2 D5/2 C5/2 C6/2 B5/2 A5/2 G5/2 F5/2 E5/2 D5/2',
    rep('r/2 E4/2 r/2 E4/2', 1) + ' ' + rep('r/2 F4/2 r/2 F4/2', 1) + ' ' + rep('r/2 E4/2 r/2 E4/2', 1) + ' ' + rep('r/2 E4/2 r/2 F4/2', 1) + ' ' + rep('r/2 F4/2 r/2 F4/2', 2) + ' ' + 'r/2 E4/2 r/2 E4/2 r/2 F4/2 r/2 F4/2',
    'C3/4 G2/4 B2/4 G2/4 C3/4 G2/4 C3/4 B2/4 B2/4 G2/4 B2/4 G2/4 C3/4 G2/4 B2/4 G2/4'], ['LookYoungster', 'LookLass', 'LookOfficer', 'LookHiker', 'LookSage', 'LookBeauty', 'LookPokemaniac', 'LookRival', 'LookKimonoGirl'], (2, 10, 2), (0, 6, 1))

N = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}
NOMS = ['C_', 'C#', 'D_', 'D#', 'E_', 'F_', 'F#', 'G_', 'G#', 'A_', 'A#', 'B_']


def duree(v): return sum(int(t.split('/')[1]) for t in v.split())


def voix(v, onde):
    ev = []
    for t in v.split():
        n, d = t.split('/'); d = int(d)
        if n == '~': ev[-1][1] += d; continue
        if n == 'r': ev.append([None, d]); continue
        m = re.match(r'([A-G])([#b]?)(\d)', n); p = N[m[1]] + (m[2] == '#') - (m[2] == 'b') + 12 * int(m[3]); ev.append([p, d])
    o, oc = [], None
    for p, d in ev:
        if p is None:
            while d: k = min(16, d); o.append(f'\trest {k}'); d -= k
            continue
        q = p // 12 - (0 if onde else 1); q = max(1, min(8, q))
        if q != oc: o.append(f'\toctave {q}'); oc = q
        while d: k = min(16, d); o.append(f'\tnote {NOMS[p % 12]}, {k}'); d -= k
    return o


def tout(racine):
    global R
    R = racine
    ptr = lit('audio/music_pointers.asm'); s = ''
    for nom, (titre, bpm, vs, slots, r1, r2) in S.items():
        D = [duree(v) for v in vs]; L = max(D)
        if len(set(D)) > 1: vs = [v + (f' r/{L - d}' if d < L else '') for v, d in zip(vs, D)]; print('  durées', nom, D)
        tempo = round(59.73 * 60 / bpm / 4 * 256 / 12)
        lab = 'Music_Pk' + nom
        s += f'; {titre}\n{lab}:\n\tchannel_count 3\n' + ''.join(f'\tchannel {i + 1}, {lab}_Ch{i + 1}\n' for i in range(3))
        for i, v in enumerate(vs):
            s += f'\n{lab}_Ch{i + 1}:\n' + (f'\ttempo {tempo}\n\tvolume 7, 7\n' if i == 0 else '')
            if i < 2: d, vol, f = (r1, r2)[i]; s += f'\tduty_cycle {d}\n\tnote_type 12, {vol}, {f}\n' + ('\tvibrato 16, 1, 4\n' if i == 0 else '')
            else: s += '\tnote_type 12, 1, 4\n'
            s += '.boucle\n' + '\n'.join(voix(v, i == 2)) + '\n\tsound_loop 0, .boucle\n'
        s += '\n'
        for q in slots:
            ptr, k = re.subn(rf'\tdba Music_{q}\n', f'\tdba {lab}\n', ptr)
            if not k: print('  emplacement inconnu', q)
    ecrit('audio/music_pointers.asm', ptr)
    ecrit('audio.asm', lit('audio.asm') + '\n\nSECTION "Musiques Pokelsen", ROMX\n\nINCLUDE "audio/music/pokelsen.asm"\n')
    ecrit('audio/music/pokelsen.asm', s)


if __name__ == '__main__':
    for n, x in S.items(): print(n, [duree(v) for v in x[2]])
