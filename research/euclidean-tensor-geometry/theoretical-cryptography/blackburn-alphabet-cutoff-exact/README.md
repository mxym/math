# The exact eventual Blackburn alphabet cutoff

For non-overlapping length-n codes over q letters, let S_n(q) be the maximum size and B_n(q) the size of the best Blackburn one-block code. Chee proved that they agree for all sufficiently large q at each fixed n, and asked for the least eventual cutoff q_0(n).

We prove the exact formula q_0(n) = (n−1)(⌊n/2⌋−1) for every sufficiently large n. The largest exceptional alphabet is one less than this, and moving one word at the second partition level already gives a strict improvement there. The result implies q_0(n) ~ n²/2. The proof does not specify the onset or give a list of all exceptional pairs.

We also give the full third-order normalized optimum when q/n² tends to a positive constant and the fractional part of q/n has a limit. Its piecewise-quadratic/linear profile follows from a sharp nonnegative overflow term. To settle the exact last failure, a separate signed coefficient comparison reduces the remaining near-boundary competitors to at most a quadratic partition polynomial.

- [Proof and statements](PROOF.md)
- [Prior work and precise scope](UPSTREAM.md)
- [Finite exact controls](RESULTS.txt) and three standard-library Python checkers

Run the checkers with Python 3 without the -O flag. The finite controls are not needed for the proof.
