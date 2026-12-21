# One five-type support remains in the rank-38 121/337 branch

Zhang, Yongxian

Let the graph have rank 38 in the modulo-seven chart and assume there are no signed-unit 018 or 026 markings globally. Among supports with exactly five of the twelve selected marking types, including both 121 and 337, the [54/56 exact census](2026-12-21-rank38-five-support-54/README.md) left two possibilities. The support **016/121/127/230/337** is impossible.

Indeed its exact positive bound requires the graph-wide oriented count (N_{016}\ge45838/11). This is the number of ordinary oriented integral (-4)-eigenvectors of squared norm 16: the chart's native coordinate is multiplied by 344 for the graph-wide count. In particular both orientations are counted, so (N_{016}\ge4168). The [no-four-matched-cubes corollary](2026-12-20-no-four-matched-cubes/README.md#6-counting-consequences) applies to this same graph-wide oriented count, without a rank or absence hypothesis: it gives (4N_{016}+D_2\le13860), with (D_2\ge0), hence (N_{016}\le3464) by evenness. These bounds contradict one another. The lower-bound certificate is in the previous checkpoint's `floors.json.gz` and is replayed by `python3 verify.py`.

Thus **55/56** supports in this branch are excluded. The sole unexcluded support is **020/024/121/127/337**, which requires (N_{337}\ge89160), hence at least 22 different 337s sharing one positive pair. It is not known to be realized. This result does not cover five-type supports missing 121, larger supports, or all of rank 38.
