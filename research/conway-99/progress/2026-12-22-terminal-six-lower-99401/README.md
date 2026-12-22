# Excluding B=99,400 on the terminal rank-38 six-family face

Zhang, Yongxian.

Combining the [previous full lower bound](../2026-12-22-terminal-six-lower-99400/README.md) and the two independent exact packages here proves **B≥99,401** throughout the terminal rank-38 six-family face. B counts actual whole-graph 337 markings. This does not exclude the terminal face, rank 38, or the graph.

**Zero native unit 123 count (T=0).** All Q, shared-zero-flag and stock cases still available at 99,400 are covered by 11 exact trees, 1,795 integer interval nodes. Q=1 uses the original affine bounds on G335 plus the mod-five and mod-seven necessary stock conditions. The stored stock-28 cases were replayed as well, even though [a separate finite-field proof excludes that stock](../2026-12-22-terminal-six-335-stock-28/README.md). Q=2 covers all three flags with no restriction on G335. No global 014 absence is assumed.

**Positive T.** The same branch bounds as in the [preceding positive-T package](../2026-12-22-terminal-six-positive-lower-99400/README.md) show only Q=1,E=H=0,T=1 has to be tested at the present endpoints. The new proof excludes every B from 99,400 through 99,403 for T>0 (four trees with 13, 3, 1, and 1 nodes), using original chart inequalities, physically integral branches including [J1](../2026-12-21-last-six-native339-unit-inventory/README.md), [the whole-shell lifts](../2026-12-22-terminal-six-shell-7-49-343-congruences/README.md), and the previously proved phase law. The positive-T result by itself does not raise the zero-T lower bound beyond 99,401.

Replay from the pinned original sources (no optimizer):
- `python3 verify.py LOW99381 OLD TRANSFER STATION UNRES CONVEX STOCK JOINT`
- `cd positive; python3 verify.py LOW99381 OLD TRANSFER STATION UNRES CONVEX STOCK JOINT POS-Q1-E0`

The positional names stand for actual file paths; the eight common inputs and the additional positive-T source are identified in the preceding proofs. Both exact replays completed from the original charts. The zero-T certs.json.gz SHA-256 is `47393865d44bd009b8d0ca66b40b98535d2d037d86a61d0435eeceeecdedfd13`; positive tree hashes appear in its adjacent manifest.
