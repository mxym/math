# Positive realization order inside an exact iid block-count fibre

For any fixed count-block cap `b` and rational Bernoulli mass, the word Hankel rank `3b+3` does not bound positive realization size even under exact iid block-count observations. For each `m>=3`, we construct positive rational stationary hidden models with `m+3b` states and a uniform mixing bound. Every nonnegative model for the same ordered law needs at least `m` states. The construction is polynomial in the numerical dimensions and input rational bit length.

Read `PROOF.md` and `UPSTREAM.md`. The two independent standard-library fixtures execute in this order:

    python -B check_positive_carrier.py
    python -B check_compressed_hankel.py

Output is in `RESULTS.txt`. The first fixture constructs the original rational probability matrices; the second checks the compressed ordered word Hankel and its shortest defects independently over finite fields.
