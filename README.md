# Pokélsen, Version Pure

Un petit romhack de *Pokémon Cristal* où l'on ne capture plus des créatures mais des **Concepts** juridiques, où les champions sont des titulaires de chaire, et où la Ligue est la pyramide des normes.

![Aperçu](docs/apercu.png)

## Jouer

Le dépôt ne contient aucune ROM. Il faut la tienne : *Pokémon Crystal (US, 1.0)*, SHA-1 `f4cd194bdee0d04ca4eac29e09b8e4e9d818c133`.

1. Applique `sortie/pokelsen-v1.0.1.bps` à cette ROM avec un outil BPS (Floating IPS, ou un « patcheur » BPS en ligne), ou bien :
   `python3 outils/correctif.py appliquer crystal.gbc sortie/pokelsen-v1.0.1.bps pokelsen.gbc`
2. Ouvre `pokelsen.gbc` dans un émulateur Game Boy Color (mGBA, SameBoy, BGB…).

## Le jeu

THÉMIS, professeure à BOURG-FAIT, te confie un Concept et une mission : remplir le RÉPERTOIRE et comprendre pourquoi des actes juridiques barrent toutes les routes. La TEAM EXCEPTION suspend les normes ville après ville. Au bout du chemin, à VIENNE, la PYRAMIDE, et ce qui se trouve (ou se suppose) à son sommet.

* 47 cartes neuves, 5 chaires, 41 Concepts dessinés pour le jeu, 21 portraits, environ deux à quatre heures de jeu estimées ;
* une fin, puis un après-jeu : le COLLOQUE du café de VIENNE et un Concept très rare dans la FORÊT DU CHÊNE.

| Chaire | Titulaire | Ce que la compétence permet d'abroger |
|---|---|---|
| TEXTOPOLIS | BUGNET | les arrêtés |
| PORT-GROTIUS | GROTIUS | les lois |
| TOLOSA | HAURIOU | les traités |
| UPSAL | ROSS | les constitutions |
| VIENNE | KELSEN | rien : elle ouvre la PYRAMIDE |

## Les règles qui changent

**Onze types doctrinaux.** Le multiplicateur vaut ×2 dans la colonne du milieu, ×½ dans celle de droite.

| Attaque | Efficace contre | Peu efficace contre |
|---|---|---|
| FAIT | (rien) | INSTITUT, COUTUME |
| NORME | JUSNAT, SOCIO, RÉALISTE | NORME, CRITIQUE, DÉCISION |
| INSTITUT | DÉCISION, CRITIQUE, COUTUME | INSTITUT, SOCIO |
| COUTUME | INSTITUT, FAIT, CRITIQUE | TEXTE, COUTUME |
| DÉCISION | NORME, TEXTE, INSTITUT | DÉCISION, JUSNAT, SOCIO |
| TEXTE | COUTUME, JUSNAT | TEXTE, RÉALISTE, CRITIQUE |
| JUSNAT | DÉCISION, TEXTE | JUSNAT, NORME, RÉALISTE |
| RÉALISTE | TEXTE, NORME, JUSNAT | RÉALISTE, INSTITUT |
| SOCIO | DÉCISION, FAIT, INSTITUT | SOCIO, NORME |
| CRITIQUE | INSTITUT, TEXTE, JUSNAT, FICTION | CRITIQUE, COUTUME |
| FICTION | (rien) | (rien) |

FAIT et NORME ne peuvent rien l'un contre l'autre : d'un être on ne tire pas un devoir-être. La capacité EFFECTIVITÉ lève la première moitié de cette immunité. NORME et RÉALISTE se font mutuellement très mal ; c'est une querelle de famille entre positivistes, pas une opposition.

**Conflits de normes.** Chaque Concept a un rang.

* *Lex superior* : contre un rang inférieur, dégâts ×1,25 ; contre un rang supérieur, ×0,75.
* *Lex posterior* : le premier coup porté au tour qui suit l'entrée en scène vaut ×1,25. Changer de Concept devient une tactique.
* *Lex specialis* : le bonus de type du moteur d'origine (×1,5).

**Méthode d'interprétation**, au choix dans les OPTIONS, modifiable à tout moment :

* LITTÉRAL : ni aléa ni coup critique ;
* SYSTÉM. : l'effet du rang passe à ×1,5 et ×0,5 ;
* TÉLÉOLOG : ×1,25, au prix d'un peu de précision ;
* RÉALISTE : de ×0,5 à ×1,5, selon ce que le juge a mangé.

## Construire

Prérequis : `git`, `make`, un compilateur C, [rgbds](https://rgbds.gbdev.io) 1.0.x, Python 3.10+ avec `pillow` et `numpy`, et la police DejaVu Serif.

```
make            # clone pokecrystal au bon commit, applique tout, produit build/pokelsen.gbc
make verifie    # cherche les portes, objets et personnages inaccessibles
make essai      # un robot joue du lit à la GRUNDNORM (demande aussi pyboy)
make correctif CRYSTAL=chemin/vers/crystal.gbc
```

| Dossier | Contenu |
|---|---|
| `contenu/` | tout ce qui s'écrit : cartes, dialogues, Concepts, capacités, types, objets |
| `outils/` | la chaîne de fabrication, les graphismes et musiques (décrits en Python), les tests |
| `moteur/` | les fichiers assembleur neufs : conflits de normes, écran-titre |
| `sortie/` | le correctif prêt à appliquer |

Pour changer un dialogue, ouvre `contenu/monde_*.py` : chaque ville a son fichier. La barre `|` y sépare deux pages.

La solution complète est dans [`docs/soluce.md`](docs/soluce.md).

## Ce qui est vrai, ce qui ne l'est pas

Les auteurs mis en scène ont existé ; leurs répliques sont des **pastiches**, pas des citations. Même les formules célèbres ne doivent pas être reprises d'ici dans une note de bas de page.

## Sources et crédits

* Moteur : le désassemblage [pret/pokecrystal](https://github.com/pret/pokecrystal). *Pokémon* appartient à Nintendo, Creatures et GAME FREAK ; projet amateur, gratuit et sans lien avec eux.
* Musiques, arrangées pour trois voix à partir d'œuvres du domaine public : J.-S. Bach, L'Art de la fugue, contrepoint I (exposition) ; E. Satie, Gymnopédie nº 1 (1888) ; A. Vivaldi, Le Printemps (1725) ; C. Petzold, Menuet en sol (cahier d'Anna Magdalena Bach) ; E. Grieg, Au matin (Peer Gynt, 1875) ; J. Strauss fils, Le Beau Danube bleu (1866) ; L. van Beethoven, sonate op. 27 nº 2, 1er mouvement (1801) ; E. Grieg, Dans l'antre du roi de la montagne (1875) ; L. van Beethoven, sonate op. 27 nº 2, finale (1801) ; W. A. Mozart, Rondo alla turca (vers 1783) ; W. A. Mozart, symphonie nº 40 (1788) ; L. van Beethoven, symphonie nº 5 (1808) ; L. van Beethoven, Ode à la joie (1824) ; J. Pachelbel, Canon en ré (vers 1690) ; J.-S. Bach, fugue en sol mineur BWV 578 ; J. Offenbach, galop d'Orphée aux Enfers (1858). Les autres sons et jingles sont ceux du jeu d'origine.
* Point de départ : une conversation du soir sur une version kelsénienne de *Pokémon*.
