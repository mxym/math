# Exact finite replays

Both scripts use Python's standard library. Neither is a proof of the theorem or a test of the general resolution or Chebotarev steps.

## Local supports

The quadratic example has two finite sets at the ramified prime 2 and inert prime 3, and two distinct translated monoids at the split prime 7. The script checks their joint valuation sets, capped at each precision from 1 through 4, by exhaustively combining independent selector, address, tag and ray signatures. At precisions 1 and 2 it also enumerates all address integers modulo the stated precision to check the compression to (T=0,1). Nonmatching binary tags have valuation zero in at least one tag generator; matching residue types may be represented by the exact binary vectors for support, since smaller tag valuations only truncate permitted ray coefficients.

```text
capped support panels, signature combinations: 12 78312
precision 4 sizes: [2, 2, 9]
```

## Selectors

The second script checks a simultaneous nontrivial content division at 7 and 17 and the exact affine congruence change at other primes. It tests removal of an inert false residue root, verifies all fixture primes up to 1000 outside the stipulated set with no omitted primes, and checks selection even where two selectors have identical roots. The final panels test the quadratic integral-algebra multiplication equation before and after a degree-two extension of the residue field at inert primes.

```text
normalizer disabled-unit / enabling-congruence checks: 338 3440
inert false residue roots before/after: 1 0
all good-prime panels / split / inert / root evaluations: 165 79 86 228345
common-selector roots / tag checks (no good-prime omissions): 158 685035
inert quadratic-extension panels: 12
```
