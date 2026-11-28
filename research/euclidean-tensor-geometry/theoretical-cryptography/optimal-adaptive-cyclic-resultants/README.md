# Optimal adaptive cyclic-resultant probes for positive expanding roots

A degree-d monic polynomial with all roots greater than one is determined by exactly d adaptive cyclic-resultant observations. A monic reciprocal polynomial of degree 2d with d positive expanding roots and their reciprocals satisfies the same d-observation theorem. First read indices 1 and 2, then use one explicit arithmetically spaced block of indices. If a positive lower gap from one is known in advance, the same number of observations is nonadaptive. Without a known lower gap, every fixed d-probe rule fails in odd ordinary dimension, even for arbitrary positive real probe times.

We prove the adaptive lower bound on the full real domains, including rules with no continuity assumption on their index selection. The reconstruction is exact and polynomial in the full received transcript for fixed d; a query index is short in binary but the exact answer may be huge.

An appendix gives the complete first-four ambiguity test for monic reciprocal degree six, the exact initial lengths six over the reals and seven over the complexes, and examples with no roots of unity. This is not a claim to settle the generic consecutive-probe conjecture of Hillar and Levine.

* [PROOF.md](PROOF.md): statements, proofs and boundaries.
* [UPSTREAM.md](UPSTREAM.md): fixed original locations and prior scope.
* [RESULTS.txt](RESULTS.txt): exact replays.

Run with Python 3.10 or later (standard library only):

~~~sh
sha256sum -c SHA256SUMS
python3 -B verify_bernstein_probes.py
python3 -B verify_orientation_and_cubic.py
~~~

The first checker proves exact nonvanishing of all leading Wronskians on full small-case intervals via cleared polynomial Bernstein certificates, and tests exact probe evaluation including repeated roots. The second uses exact fractions at two Jacobian scales, verifies the explicit rational error majorant, and computes reciprocal resultants independently as quotient-algebra multiplication determinants. The small-case indices certified by the first checker are deliberately much smaller than the uniform theoretical bound.
