# Positive geometric progression convolution: unknown odds

[Proof](PROOF.md) gives an exact, zero-error expected-polynomial-bit test for an explicitly listed finite law, with rational locations and masses in a given real number field, to be a convolution of positive geometric progression increments. The odds can be arbitrary positive reals and are **not** part of the input. If legitimate they are totally positive relative to the chosen embedding and have degree at most one less than the support size. The algorithm gives one factorization and a polynomial representation of all of them, while exact counting is #P-complete.

The scope is the stated abstract probability family, not unrestricted nonnegative polynomial factorization. See [sources](UPSTREAM.md) and [fixture results](RESULTS.txt). Replays require Python 3 standard library only.

~~~sh
sha256sum -c SHA256SUMS
python3 check_unknown_odds_descent.py
python3 check_orbit_modular_system.py
python3 check_positive_flow_fibres.py
~~~
