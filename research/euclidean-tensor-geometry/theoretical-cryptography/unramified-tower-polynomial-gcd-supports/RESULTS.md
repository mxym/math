# Exact finite replays

Both checkers use only Python's standard library. The first replays the inert-prime example (3, initial cutoff 1, modulus 2) from the proof. It tests all inputs of the large-address equation in small Galois rings of precision two for degrees one and two, and then combines independent valuation signatures at four finite precisions in the first four unramified degrees. The lift polynomials are checked irreducible modulo 3.

```text
finite ring gate pairs: 6642
exact truncated fixture panels / signature combinations / cap 5 sizes: 16 1022160 [2, 10, 3, 10]
```

The other script independently checks the orbit equations for a cutoff-two address partition over the binary residue field, including the regions outside the small-address set. It also checks the scalar content obstruction and compares the three finite inclusion tests with actual pairs of positive degrees under divisibility. For the tested cutoffs and periods the search range covers the witnesses from the proof: a tail representative in any gcd class can be chosen in the first full period past the cutoff, and its least common multiple with an admissible target divisor is at most the displayed range bound in the source.

```text
small-orbit equation checks / partition sizes: 13640 [4, 16, 4, 16, 4]
scalar content-obstruction support sizes: [1, 2, 2, 2, 2]
finite divisibility tests / realized panel pairs: 164 10553
```

These are finite checks of the construction, separate from the proofs of uniform periodicity, valuation directions, and sufficiency over the entire tower.
