# Deterministic replay

```sh
python3 -B verify_packed_stacks.py
python3 -B verify_weighted_fixture.py
```

Expected outputs:
```
exact packed single steps / accepted / rejected / multi-step trials / mixed rates: 161280 70172 91108 67500 5000
toy weighted/skew decision panels / yes / huge closed-form horizon witnesses: 196820 1300 100
```

The first checks packed stack arithmetic against independently updated explicit stacks, including top replacement and mixed normalization rates. The second checks weighted same-word ambiguity in a two-branch fixture and its unexpanded first horizon. The scripts do not implement general semilinear compilation, simulate a universal machine, or substitute for the proofs.
