# Deterministic replay

```sh
python3 -B verify_small_derivations.py
python3 -B verify_compact_stack.py
```

Expected outputs:
```
grammars / exact count classes / greedy status lengths / observed fibres / finite earliest ambiguities: 90 4375 53372 19814 326
arbitrary pending-stack feasibility tests / feasible: 65610 1137
typed first-hit comparisons / exact compact small words / unexpanded large cases / max macro visits: 175770 245 303 12
```

The first script enumerates small derivations, checks both extrema against the support-policy greedy rule, compares earliest ambiguity within these finite horizons, and independently checks the branching Euler feasibility test on arbitrary small pending stacks. The second compares typed first-hit validity to a direct stack parser, compares its compressed phase construction to a literal exact-count oracle, and validates huge horizons against analytic formulas without expanding the words. These are finite consistency checks, not an implementation of generic Presburger elimination or integer feasibility.
