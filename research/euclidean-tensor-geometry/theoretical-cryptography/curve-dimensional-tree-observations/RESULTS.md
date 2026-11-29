# Exact finite controls

These are two independent small scripts. They confirm explicit identities and indexing, not inferences about an infinite sample's Zariski closure.

The first uses actual typed unary production trees. Its four disjoint output branches are a parabola, a quadratic norm-one sequence, a repeatable isolated point and a one-shot isolated point. For each mask it independently compares the recovered rational points against the direct branch values over the entire test panel. It then uses a genuinely singular matrix action with an invertible binomial block and a nilpotent block of index two. Both isolated initial outputs are checked explicitly; neither occurs after index one.

```text
genuine terms: 214 distinct outputs: 144 mask reconstruction: [144, 73, 2, 1, 0] tail panels: 71
singular pump: 85 prefix exceptions: [(0, 0, 2), (1, 1, 1)] tail points: 83
```

The second works directly with rational matrices, without the first script's grammar, masks or state recurrences. It compares binary powering in three quadratic fields against the rational block matrix recurrences, checks Galois invariance of signed Laurent exponents, and uses a common readout of the actual products of block and seed matrices to produce a cusp, a split torus and a rational point. A bounded-frequency sign/scale/unipotent-time panel checks exact rational rank at three offsets.

```text
norm-one quadratic updates: 702 rational readouts: 78 distinct parameters per field: 26
common word-matrix readout: 79 case blocks: 3
cyclic sign/scale/time bounded rank: 32 shifts: 3
```
