# The exact additive dimension of ambiguity

For a fixed real-time finite automaton, retaining the visible word, some finite metadata and additive integer counters distinguishes every run with the minimum number of counters equal to its polynomial ambiguity degree. Exponential ambiguity defeats all finite choices of counters. Separately, the full raw transition-count vector plus the visible word is injective exactly outside the exponential case.

The counters record lengths of monotone ambiguity levels. The finite tag records crossing transitions and bounded within-level ranks. Both forward observation and the inverse on a supplied valid signature work with straight-line compressed words, without expanding the horizon.

```sh
sha256sum -c SHA256SUMS
python3 -B verify_ambiguity_levels.py
python3 -B verify_slp_inverse.py
```
