# Deterministic replay

```sh
python3 -B verify_small_paths.py
python3 -B verify_symbolic.py
```

Expected console outputs, in order:

```
fixed graphs / exact transition classes / queue replays / additive fibres / successors: 100 3324 14993 3223 11770
reachable DFA states / trim states / exact fibres / skipped cycles / binary queries: 657 403 1209 3012 6052
unexpanded binary-horizon successor fixtures: 101
```

The first checker explicitly enumerates small paths, checks queue sorting edge-for-edge and weighted fibres and successor choices against full lists. The second independently compares all relevant small path fibres to a declarative departure-order predicate and tests compressed first-divergence cases at binary horizons increasing through more than one hundred input sizes. These are finite consistency tests, not the proof of the theorems or a production implementation of the bit complexity algorithms.
