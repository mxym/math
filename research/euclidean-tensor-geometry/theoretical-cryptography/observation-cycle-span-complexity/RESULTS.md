# Exact finite checks

Run `python3 -B verify_first_true.py` and `python3 -B verify_clique_spans.py` using only the Python standard library.

```
40 CNF gadget rings, 1062 canonical cycles, 148 deficient witnesses PASS
129 loopless clique inputs; 11871 exact candidate spans PASS
```

The first checker enumerates actually represented directed simple cycles with a unique basepoint, tests all ranks and compares the deficient count with formula assignments, including repeated and opposite literals. The second independently uses rational span enumeration and directed cycle detection on the explicit pair gadgets, comparing with direct subset clique tests. These finite tests are not substitutes for the reductions in PROOF.md.
