# Initial moments of weighted Bernoulli sums

For k independent two-point increments with unknown positive steps and probabilities, plus a translate, the first 2k+1 scalar moments have generically full local rank. They nevertheless leave open sets of genuine global ambiguities. For every k >= 2 even the first 2k+2 consecutive moments can coincide; at k = 2 exactly seven are needed in the worst case. One fixed shifted higher-order moment suffices at a generic configuration. For a worst-case guarantee, first use 2k+1 fixed rational linear combinations of moments, then one adaptive shifted moment; even critical transcripts then have only finitely many candidates.

[PROOF.md](PROOF.md) gives a two-increment algebraic example and a singular-scaling continuation that simultaneously raises the matching order and preserves the relevant ranks. The exact upper bound for arbitrary k beyond the listed finite-support bound remains open here. This is an exact mathematical observation model, not a sampling or efficient algorithm statement.

Replays: `python3 check_base_cumulants.py`, `python3 check_continuation_jets.py`, and `sha256sum -c SHA256SUMS`.
