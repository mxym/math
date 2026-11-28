# Finite exact replays

The phase checker enumerates literal affine steps on a three-vertex bipartite graph for small cubes, comparing both oriented integer slices with closed moment-interval formulas. Larger cube counts use the interval formula and an exact rational enclosure of the limiting constant; that comparison is diagnostic, not proof of convergence.

```text
literal graph counts and signed slice checks: 14 572
exact R=6 phases, n=12/23/46/125/256/511: [18008, 168131, 519854, 17309607, 70086048, 1083109079]
```

The row checker exhausts all simple directed three-vertex graphs and examines their sufficiently late period classes when strongly connected. It independently enumerates short matrix words in three fixtures, checks normalized plateau and the fixed-cut equality at later lengths, and tests grade profiles. A raw gauge fixture has edges that are not individually unipotent, and checks exact products after normalization.

```text
period/conductor graph cases: 144 3888
paths/plateaus/fixed cuts/grade profiles: (15, 3, 90, (3, 2, 1)) (15, 4, 120, (2, 2, 1)) (5, 1, 10, (3, 2, 1))
literal raw-gauge telescoping replays: 73
```
