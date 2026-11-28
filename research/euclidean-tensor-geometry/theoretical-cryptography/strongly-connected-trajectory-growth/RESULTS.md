# Finite exact checks

`verify_pair_spaces.py` compares the affine span algorithm with independently enumerated full distinct observations on small strongly connected graphs. It tests periodicity, fractional elimination, base vertices, a nonreal Jordan pair, and a case where the observable space is invariant only under the period power. The exact cubic fixture is counted independently by ordinary set dynamic programming at each length.

```text
reverse pair spans versus exact loop enumeration: 24
period-two rotation/Jordan: exact cubic law at 85 lengths, T-invariance fails
```

For the period-two fixture, a word gives (k) independent binary choices at the (q	o u) edges. Complementing the odd-time choices removes the alternating sign up to a common translation. Among subsets of cardinality (h), successive sorted indices fill every integer sum from (h(h-1)/2) to (h(2k-h-1)/2), giving (h(k-h)+1) observed sums. Summing gives ((k^3-k)/6+k+1).

`verify_twisted_drift.py` uses a separate three-dimensional instance whose quotient operator is genuinely unipotent and nonidentity. It constructs literal small block graphs, recovers the drift from multiple return lengths, and compares actual endpoint sets before and after normalization. It also verifies transient and non-strongly-connected boundary examples.

```text
twisted drift: 21 normalized-return identities and 24 exact endpoint panels
nilpotent transients: 9 lengths; one-way switch barrier: 24 lengths
```

These checks complement the proofs; they are not estimates of the asymptotic constants.
