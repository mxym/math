# Finite exact checks

Run with Python 3 and the standard library:

    python3 check_invariant_entropy_flats.py
    python3 check_rare_pattern_transport.py
    sha256sum -c SHA256SUMS

Exact stdout from the first:

    invariant conditional entropy-density checks: 2079
    mixed affine product flats / sequential bounds: 28 252

The first checker constructs difference flats by exact rational row ranks, including lattices of a triangle and of a fourfold orbit with a fixed central point. It evaluates entropies as ratios of integer count powers, averages orbit-invariant posterior families, and checks the mixed product kernel bound on every flat.

Exact stdout from the second:

    equivariant patterns / score atoms / dual tie masses: 3504 945 36
    exact binary exposures / singleton endpoints: 52 16
    group count panels / atoms / dual tie checks: 9 3033 27

The second checker evaluates weights of short full product patterns at three Bernoulli parameters, verifies covariance under group permutation, checks the conditional score atom bound and selected dual tie events, and compares finite binary shared-margin exposure probabilities with their exact conditional fibre cardinalities. The final panel constructs the actual grouped truncated binomial laws (including sparse and dense proxies), checks their lost-mass bound, and verifies the grouped score anti-atom and dual tie bounds. These are separate finite checks, not simulations or substitutes for the asymptotic proof.
