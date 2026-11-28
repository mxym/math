# Sharp one-point reciprocal radix decoding

An oversized nonnegative coefficient list can carry heavily when
evaluated at a radix \(b\). At a given degree, reflection symmetry
nevertheless makes the list uniquely recoverable from one evaluation
up to the exact height \(b^2-b\). An outside-in carry recurrence gives
a polynomial-bit-time computation. Going just one unit higher allows
exponentially many same-degree lists with the same evaluation.

A separate consequence concerns a restricted integer class: at fixed
radix, an integer whose normalized raw product of its prime digit
polynomials is reciprocal and within that height bound can be
recognized and fully factored from the integer alone. Multiplicities
are unrestricted. The method uses classical Cohn irreducibility and
rational polynomial factorization; the raw reciprocal promise is not
satisfied by general integers. A binary-supplied unbounded radix needs
the extra primitive-content restriction.

See [PROOF.md](PROOF.md) for the theorem, corollary and a height-boundary
prime-product example; [UPSTREAM.md](UPSTREAM.md) for the close
reciprocal Kronecker substitution and carry-method precedents; and
[RESULTS.txt](RESULTS.txt) for exact finite checks. The included scripts
check the coefficient identities and fixed mathematical examples.
They are not an integer factorization implementation.
