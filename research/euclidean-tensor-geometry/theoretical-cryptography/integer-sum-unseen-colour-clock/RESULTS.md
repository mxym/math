# Finite exact checks

Run with Python 3 and the standard library:

    python3 check_stopping_and_updates.py
    python3 check_coloured_occupancy.py
    sha256sum -c SHA256SUMS

Exact stdout from the first:

    exact no-singleton probability panels: 147
    initial isolated fibres / single-hit updates / double-hit exceptions: 545 7608 621

This counts the no-singleton event by a separate row-state recurrence, tests the extra payment for some nonempty row, and enumerates exact finite fibres under row prefixes with and without double hits. Its complement tests preserve fixed types and exact integer outputs.

Exact stdout from the second:

    coloured first-hit vectors / quotient singleton tests: 4096 20480
    binomial thinning panels / exact subdivision identities: 42 2037
    within-class non-ambiguity probabilities: 375

This independently checks the clock of two surviving colours, the finite geometric-thinning multinomial law, and the product formula for at most one unseen colour in finite classes, including classes with zero counts. These are exact finite checks, not simulations or replacements for the asymptotic proof.
