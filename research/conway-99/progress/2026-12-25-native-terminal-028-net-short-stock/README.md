# The exact terminal-five native 028 allowance in the seven-family physical short-pair budget

Zhang, Yongxian

On the rank-38 seven-family face 016,020,121,125,127,226,337 let S=0 or 1 specify the absence or presence of the exceptional nonstation native 123. Work with **actual unordered 337 pairs at the same positive pair**, not oriented differences, vertex pairs or abstract shells. Put F for those with radius 14 whose actual difference is an original-native signed-unit 028 with five internal edges on each shore.

Every member of F identifies its actual unoriented difference line uniquely. A line untouched by this class provides zero exchanges. By the [full terminal proof](https://github.com/mxym/math/commit/667744d29d64943e702dd5c388d2850d88610462), a touched line has at most two exchanges if J=0 or 1 and one if J=2, across all positive pairs together; no J>2 is used. For any chosen subset of the actual exchanges write U for the full native signed-unit line population, V for its lines untouched by the chosen F, M2 for touched J=2 lines, and M01_one for touched J=0 or 1 lines used exactly once. Then

    |F| = 2U − 2V − M2 − M01_one.

In particular [U≤466 when S=0, U≤452 when S=1](https://github.com/mxym/math/commit/b0a7f2b92ee24f0840d5cd2fcc61dc675b88387a) gives **|F|≤932 or 904** respectively. Every true native line used for a radius-fourteen exchange with four or fewer shore edges lies in V; so does every unused native line. In particular a line cannot receive both two terminal allowances and a separate positive low-edge allowance. This bound cannot be used for ordinary nonnative 028s.

Subtracting this actual *single pool*, not one new full pool at each positive pair, from the [component-aware joint lower prices](https://github.com/mxym/math/commit/fb8101235058b8c5a7065a775de924c42d05846a) gives the following numbers of actual short pairs **outside F**:

| Further exclusions from the same population | S=0 | S=1 |
|---|---:|---:|
| Adjacent H3–H2 class A, and all radius-seven pairs | 18,903 | 22,287 |
| The previous row, and all double-blind radius-ten pairs | 12,575 | 15,971 |
| A and the nonadjacent double-high class C (an alternative row) | 4,993 | 6,710 |

Here A,C are the specified radius-eleven physical classes in the cited theorem. No claim about *all* radius ten or eleven is made. Every entry may be increased by **the same nonnegative unused-capacity slack** 2(U_max−U)+2V+M2+M01_one, with full-graph choices for the shared terminal pool. To see this, for each of the three previously priced sets K one has |K minus F| >= |K|−|F|. This does not add different lower bounds or use the same physical line budget one time for each of several disjoint source pools. In particular the third row retains every convention in the earlier packing recurrence. These are necessary lower bounds, not an exhaustive classification of the leftover radii and not a contradiction. Run `python3 -B verify.py` for the exact substitutions.
