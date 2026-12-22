# Excluding B=100,202 on the rank-38 terminal-six face

Zhang, Yongxian.

The population B of actual genuine 337 markings on this face now satisfies **B≤100,201**. Together with the simultaneously checked new lower bound, the current interval is **99,385≤B≤100,201** (endpoint difference 816). This does not exclude the whole face, the whole rank, or Conway's graph.

The [upper 100,202 proof](../2026-12-22-terminal-six-upper-tree-100202/README.md) handles B>100,202. The [already-certified complementary branches](../2026-12-22-terminal-six-upper-tree-100228/README.md) bound T>0 by 100,172 and the other Q at T=E=0 by 100,154. Thus at B=100,202 only Q=1,T=E=H=0, with shared-zero flag G=0 or 1, remains. No assumption G014=0 is made at either root.

The [fixed-extension support gap](https://github.com/mxym/math/commit/a6347b72ca9552352804cc91088637937a92ba7c) implies G335 is a multiple of five when G335<26. The [stable congruence](../2026-12-22-terminal-six-shell-7-49-343-congruences/README.md) gives G335≡5B mod 7. In particular G335≥20 at B=100,202. The test adds this one inequality to the original exact lower-tree coordinate generator, only using the original physical rows, and the equality B=100,202. It is not a sixth-family or a signed guard.

Each of the two exact three-node trees successively requires G014/2=0, L20=24,625, and an integer Crel2 with lower integer endpoint 1730 and upper 1729. The definition and integrality of L20 are in the stable-congruence proof; Crel2=5i−Spar−J0−G222 is an integer combination of actual physical integers, and G014/2 is integral by negation. The displayed empty intervals cover both flags completely. Every bound is an equality of original rational coefficients after adding nonnegative multiples of original inequality rows and signed multiples of the branch equalities; the check verifies all coordinates exactly, not the floating statuses used to propose supports.

Run the independent exact verifier against the same pinned upstream inputs as the [original 99,381 package](../2026-12-22-terminal-six-low-tree-99381/README.md):

```sh
python3 verify.py LOW99381 OLD TRANSFER STATION UNRES CONVEX STOCK JOINT
```

Python 3.9+ and standard-library exact fractions suffice; optional python-flint accelerates the underlying published rational projections. The two frozen gzip hashes are checked by the verifier. Both independent full exact replays returned the three ordered intervals above, once for each value of G.
