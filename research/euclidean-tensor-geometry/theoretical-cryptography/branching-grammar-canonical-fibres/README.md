# Canonical observation fibres of fixed branching grammars

The exact production multiset of a fixed ordered branching grammar can admit many ordered trees. Nevertheless all classwise lexicographic extrema fit one bounded word-power language. With arbitrary binary additive weights on the productions, the resulting observation fibre at a binary horizon has polynomial-time emptiness, uniqueness and compressed extrema. Given just the weights, one can also compute the first ambiguous horizon, or decide that none exists.

The mechanism compresses the greedy stack in at most twice the number of productions plus one phases. Choice during a phase depends only on whether each remaining count is zero, one or more, and on the set of pending suffix types. An order-sensitive typed check then compiles into fixed-dimensional feasibility. This is a theorem about production/preorder words, or deterministic leading-terminal grammars, not about ambiguity of arbitrary CFG terminal yields.

```sh
sha256sum -c SHA256SUMS
python3 -B verify_small_derivations.py
python3 -B verify_compact_stack.py
```
