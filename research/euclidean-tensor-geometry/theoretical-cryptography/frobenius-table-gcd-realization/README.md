# Realizing Frobenius tables by polynomial gcds

A primitive polynomial gcd family has, at each prime, an exact set of possible finite simultaneous valuations. This note characterizes the good-prime tables that can be prescribed using a fixed Galois field.

At each Frobenius element, the set must be a finite union of finitely generated additive monoids. Passing to a power of the Frobenius element can only enlarge the support. These are also sufficient: use disjoint polynomial root loci as selectors and realize different monoid generators by independent valuations within a selected block. The same table works over unramified extensions by taking the Frobenius power.

There is a sharp dimension obstruction for successively separated output scales. Full independent valuations on k output coordinates need k+1 polynomial parameters, not merely k. A biquadratic example gives a nonadditive union and reaches the obstruction.

- **PROOF.md:** classification, dimension bound, examples.
- **UPSTREAM.md:** prior root/prime-set classifications and log-resolution precedents.
- **verify_biquadratic_realization.py, verify_cyclic_table_flags.py:** finite checks, not proofs of general geometry.
- **RESULTS.txt, SHA256SUMS:** replay output and integrity manifest.

The table describes all sufficiently large primes. Neither an exact choice of the excluded local supports nor a uniform complexity bound on construction is claimed.
