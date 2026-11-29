# Arbitrary context-free selections of invertible matrices

An exact, finite algorithm computes the usual polynomial Zariski
closure, the smallest finite union of linear subspaces, and the
corresponding long-word closures for an arbitrary CFG with
invertible algebraic letter matrices. The principal new step is
an effective computation of a grammar's contextual matrix group
with a certified stopping rule, not a new finite-generator
group-closure algorithm.

For rational measure-once quantum automata, this gives a positive
answer to Benso–D'Alessandro–Papi's TCS 2025 Section 7 [beta] on
strict cutpoint intersection with arbitrary context-free languages.
It computes the correct Euclidean closure, not the real points of
the entire word image's polynomial Zariski closure; an explicit
rational example shows why this distinction changes the answer.
Exact algebraic unitary letters and arbitrary open semialgebraic
tests are covered as well.

Two structured families permit singular letters; wholly unrestricted
singular matrices, non-strict quantum cutpoints, and polynomial-time
complexity are not claimed. This is a theorem of abstract matrix
actions and formal-language semantics.

Read PROOF.md for the closed-form proof and termination argument, and
UPSTREAM.md for the precise old results and open-question wording.
Replay the finite cross-checks with Python 3.8 or later:

    python3 check_context_grammar.py
    python3 check_tagged_matrix_actions.py

The scripts are finite exact checks, not a replacement for the general
matrix-group and quantifier-elimination subroutines in the theorem.
Expected stdout is in RESULTS.txt, and SHA256SUMS covers the six
non-manifest files.
