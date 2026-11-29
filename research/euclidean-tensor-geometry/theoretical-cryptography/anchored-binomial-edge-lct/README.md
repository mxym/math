# Local log canonical polytopes of generalized binomial edge ideals

At an arbitrary column configuration, retain the zero columns and partition the nonzero columns by projective direction. The entire mixed log canonical region is an edge-mass projection of one polytope: impose forest bounds on subsets meeting at most one nonzero direction, and a degree bound of \(m\) only on zero columns. No enumeration of assignments of the zero columns is needed. A weighted uncrossing argument establishes this reduction and gives a sharp general capacity condition.

The [proof](PROOF.md) also gives exact counts with a prescribed residue tuple at unequal edge precisions, and shows why actual residues differ from closures of valuation strata. The local threshold can be three or four for the same zero pattern of \(K_{2,2}\). The statement is not a Frobenius or \(F\)-threshold computation.

```sh
sha256sum -c SHA256SUMS
python3 verify_local_residues.py
python3 verify_anchored_support.py
```

The two scripts use Python 3 and its standard library. They verify raw residue-stratified minors and compare all assignment LPs against the anchored LP with exact rational arithmetic. See [RESULTS.txt](RESULTS.txt) and [UPSTREAM.md](UPSTREAM.md).
