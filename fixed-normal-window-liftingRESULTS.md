# Exact replays

With Python 3, both scripts use only the standard library.

```text
900 fixed-normal windows; 1800 integer-lattice and exact coset lifts; indispensable diagonal move PASS
30 thick convex windows; 180 exact inset obstructions; 80 slack saturation/translate identities PASS
```

The first script checks triangular integer elimination in axis-and-diagonal windows and explicitly preserves the doubled relation lattice (including coordinatewise parity) when rounding rational points. The second checks the formula for the sum of all nonapex evaluation weights and the resulting inset obstructions, as well as exact symbolic slack divisibility and compatibility with signed Laurent translations. These are replays of examples and identities, not proofs of the general theorem.
