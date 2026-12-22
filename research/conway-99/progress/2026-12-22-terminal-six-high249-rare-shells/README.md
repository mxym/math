# Five exact rare-shell bounds in the top twelve terminal-six counts

Zhang, Yongxian

Assume the terminal rank-38 six-family face and \(H=0,\ Q=1,\ T=E=0\). In the range \(100249\le B\le100260\), the independently established [high-band certificates](../2026-12-22-terminal-six-high-band-Hoffman-degree/README.md) give \(G_{014}=0\). Integral rounding of the five exact rational certificates here gives
\[
G_{123}\le102,\qquad 91\le G_{222}\le107,\qquad G_{333}\le13,\qquad G_{335}\le15.
\]
These are counts of actual fields with the same conventions as the original terminal-six chart. No value of the separate shared-zero flag \(G\) is assumed; the proofs work throughout the stated slice.

For every real \(22\)-coclique in this slice, the [quasi-40 incidence tradeoff](../2026-12-22-quasi40-favorable337-tradeoff/README.md) gives at least 5,586 actual \(337\) fields \(b\) with \(b(C)=-5\), since its three relevant restricted counts cannot exceed the corresponding global counts. With \(H=0\) all the cocliques are nonnative in the original lattice. The [at-most-three inverse theorem](../2026-12-22-favorable569-three-inverses.md) for \(b-\mathbf1_C\) therefore requires at least \(5586\cdot91/3=169442\) distinct actual narrow \(569\) fields. This is a conditional demand, not an upper bound on that inventory or an exclusion of these twelve values.

## Replay

Use the [public original verifier](../2026-12-22-terminal-six-low-tail-envelope/README.md), its six byte-pinned input artifacts in their original order, and the [public full-deck inequalities](../2026-12-22-terminal-six-double-private-deck/README.md). Run:

```sh
python3 verify.py OLD ATLAS STATION UNRES CONVEX STOCK JOINT shells.json
```

The verifier constructs the same reduced physical rows and replays the 48- or 49-term positive rational combinations. It uses exact python-flint when present and exact Fraction arithmetic otherwise. The upper cutoff \(100260\) is the [previous exact integer tree](../2026-12-22-terminal-six-exact-tree-100260/README.md), not a consequence claimed here.
