# Exact algebraic tails of positive monomial orbits

The model is a rational point of an algebraic torus under a
monomial self-map with integer exponent matrix. The proof compares
three distinct exact questions.

1. A fully specified point target reduces to the polynomial-time
   linear Orbit Problem; one coordinate equality at any time is
   Skolem-equivalent even for strictly positive contracting maps.
2. Every tail residue has a saturated lattice and exact rational
   binomial coset. Any infinite subset of that residue is dense
   in the coset. Its lattice, binary gauge exponents and the whole
   cycle length are accessible in deterministic polynomial bit
   time. Listing every component may require superpolynomial output.
3. Infinitely many hits of one character equality are NP-complete
   without a prescribed residue, even for exponent entries 1 or 2.

The proof uses a pairwise Galois Gram calculation as an alternative
way of computing rational additive relation spaces. The general
additive-relations complexity result is already implied by Combot's
theorem; see UPSTREAM.md. None of the statements decides unrestricted
Skolem, ranks a general algebraic sum by sign, or expands the full
tail or its large rational coordinates in polynomial time.

Run the exact finite consistency controls with standard Python:

```sh
sha256sum -c SHA256SUMS
python3 check_exponent_lifts.py
python3 check_tail_lattices.py
python3 check_galois_gram.py
```

These scripts test the reductions, normalized exponent matrices,
cycle lengths and pairwise Gram identities in independent finite
fixtures. They do not replace the proofs or implement the general
algebraic-number subroutines.
