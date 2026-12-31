"""Types doctrinaux : constante du moteur -> nom français, et table d'efficacité."""
TYPES = {
    'NORMAL': 'FAIT', 'GHOST': 'NORME', 'STEEL': 'INSTITUT', 'ROCK': 'COUTUME',            # « force » (physique)
    'FIRE': 'DÉCISION', 'WATER': 'TEXTE', 'GRASS': 'JUSNAT', 'ELECTRIC': 'RÉALISTE',       # « interprétation » (spécial)
    'PSYCHIC_TYPE': 'SOCIO', 'DARK': 'CRITIQUE', 'DRAGON': 'FICTION',
}
F, N, I, C, D, T, J, R, S, K, X = TYPES
# attaquant : (super efficace, peu efficace)
TABLE = {
    # Le fait ne fonde ni n'abolit la norme : voir IMMUNITES (loi de Hume).
    F: ((), (I, C)),
    # Théorie pure : elle congédie morale et sociologie. La querelle avec les réalistes est interne au positivisme.
    N: ((J, S, R), (N, K, D)),
    # L'institution digère tout, sauf ceux qui comptent ses guichets.
    I: ((D, K, C), (I, S)),
    # La coutume use les institutions et enlise la critique ; l'écrit lui résiste.
    C: ((I, F, K), (T, C)),
    # Le souverain décide de l'exception : il brise norme, texte et institution, mais pas la conscience ni les masses.
    D: ((N, T, I), (D, J, S)),
    # Le texte abroge la coutume et congédie la morale ; l'interprète réaliste en fait ce qu'il veut.
    T: ((C, J), (T, R, K)),
    # Le droit naturel borne le souverain et juge les textes.
    J: ((D, T), (J, N, R)),
    # L'interprète est maître du texte. Pas de rapport d'antithèse avec le positivisme : ils en sont.
    R: ((T, N, J), (R, I)),
    # La sociologie dissout le décisionniste dans ses déterminants et explique les faits.
    S: ((D, F, I), (S, N)),
    # La critique démasque institutions, textes et valeurs.
    K: ((I, T, J, X), (K, C)),
    X: ((), ()),
}
IMMUNITES = [(F, N), (N, F)]        # Sein / Sollen ; levée par EFFECTIVITÉ (Foresight)
