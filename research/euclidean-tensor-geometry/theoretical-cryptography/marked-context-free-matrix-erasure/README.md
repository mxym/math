# Marked context-free matrix closures

Visible matrix products can be retained while singular hidden phases are
erased, provided selection is by a Zariski-open polynomial guard.
This works for arbitrary context-free grammars with finitely many markers.

The main consequences are:
- computable saturated cones and finite-union linear hulls when each
  letter is invertible or has rank at most one, hence for all rational
  2×2 letter matrices;
- computable homogeneous identities and linear hulls of the cofactor
  products in every dimension, with no rank assumption on the letters;
- an explicit common length cutoff for cofinal ordinary closures even
  with arbitrary singular letters. This cutoff is not a full ordinary
  closure algorithm in the unrestricted model.

The proof uses actual-word tensor bases only in hidden off-spine
subtrees. It does not replace an algebraic existence problem with
universal zero testing, infer that projected tuples are independent,
or claim that the radial coefficients removed by normalization
can be recovered. A Post correspondence encoding illustrates why a
general closed guard is not allowed.

Read PROOF.md for the complete argument, UPSTREAM.md for sources and
scope, and RESULTS.md for exact finite sanity checks. Run them with
Python 3; no third-party package is required:

    sha256sum -c SHA256SUMS
    python3 -B verify_marked_skeleton.py
    python3 -B verify_rank_one_cofactors.py

These scripts test finite instances, not the termination of the
general algebraic operations. There is no runtime bound claimed.
