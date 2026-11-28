# Uniform periods for valued-support towers

For a fixed polynomial format and bounded absolute ramification, one modulus and one initial cutoff suffice for the exact valuation support over every unramified tower, uniformly in the prime, the base field, and the polynomial coefficients. If the base residue field is large enough there is no initial cutoff. In sufficiently large residue characteristic this last conclusion holds even without a ramification bound.

The uniformity is not a bound on the description length when the format varies. One group of quadratic equations with (O(n)) variables and generators can force a shared modulus for its format to be divisible by (operatorname{lcm}(1,ldots,2^n)). At a fixed small residue field, the initial cutoff can also be forced to grow. These are statements about exact support sets and a shared modulus, not claims about the time to compute every representation.

See [PROOF.md](PROOF.md) and [UPSTREAM.md](UPSTREAM.md). The two independent replays are `python3 -B verify_period_obstruction.py` and `python3 -B verify_eisenstein_and_cutoff.py`; expected output is in [RESULTS.md](RESULTS.md).
