# Finite exact checks

Commands (Python 3, standard library only):

    python3 check_gap_rank_and_lex.py
    python3 check_marker_scores.py
    sha256sum -c SHA256SUMS

Exact stdout from the first:

    geometric gap ranks / width labels: 5656 36168
    alternating continued-fraction lex cylinders: 2046
    synthetic events / stable prefix comparisons: 48 294

Each finite rational angular proxy has distinct tested cuts. The first program labels jumps by their exact geometric widths, checks the inverse rank, verifies finite parity-adjusted lexical cylinders, and checks a finite synthetic pattern of permanent versus growing event budgets. The latter is not an algorithm for recognizing infinite c.e. sets.

Exact stdout from the second:

    full circular blocks / exact finite depths: 71 5348
    marker and ordinary grid / strict score steps: 924 441
    actual concatenated markers / digit count: 20 683
    independent mode intervals / positive-margin pairs / tail inversions: 4 289 578

The second program independently compares circular-gap scores with directly sorted angular gaps, checks high-digit dominance and a positive secant bound on a rational grid, and checks the common-prefix bounds on a literal concatenation of marker blocks. The final panel checks the four exact tail cylinders for independent modes, their uniform positive cross-margins, both score identities and exact inversion of the even-length forward prefixes. All comparisons are exact rational comparisons. These finite checks illuminate indexing, inequalities and endpoints; the infinite and computability assertions are proved in PROOF.md.
