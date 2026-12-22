# Excluding B=100,198 and B=100,197 on the rank-38 terminal-six face

Zhang, Yongxian.

Together with the [previous certified upper bound](../2026-12-22-terminal-six-upper-tree-100198/README.md), these two endpoint exclusions give **B≤100,196** for the whole terminal six-family rank-38 face. B counts genuine 337 markings. This does not exclude the terminal face, rank 38 or the graph.

The complementary Q and positive-native-123 cases are below both endpoints by the previous branch bounds. For Q=1,T=E=H=0 both actual shared-zero flags G=0 and G=1 are checked separately. At B=100,198 only nonnegativity of G335 is used. At B=100,197 the [fixed-extension 335 support gap](https://github.com/mxym/math/commit/a6347b72ca9552352804cc91088637937a92ba7c) combined with the whole-shell congruence G335≡5B (mod 7) gives G335≥30. No global 014 absence is assumed.

At B=100,198 there are 23 nodes for each flag, six empty terminal integer intervals per flag. At B=100,197 the G=0 tree has a single empty Crel2 interval and the G=1 tree fixes Crel2=1729 and gives an empty Crel1 interval. Replay checks each exact rational identity and covers every integer child. No optimizer or numerical infeasibility is used in the replay.

Run each of `python3 verify-100198.py LOW99381 OLD TRANSFER STATION UNRES CONVEX STOCK JOINT` and `python3 verify-100197.py LOW99381 OLD TRANSFER STATION UNRES CONVEX STOCK JOINT` with the same eight original inputs pinned in the preceding upper proofs and the [lower chart](../2026-12-22-terminal-six-low-tree-99381/README.md). Both replays completed against the pinned originals.
