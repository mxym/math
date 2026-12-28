# The first rank-38 support: no bad 337 forces at least 138 ordinary 020 axes

Zhang, Yongxian.  Here the 7-rank is 38 and there is no genuine 026. In particular this applies to the live first entry (+018). Write D,N,L for the unoriented genuine 016,018,020 counts, B=G337 for the bad 337 count, g=G121 for the actual 121 fields of positive charge, J=C222 for native Hoffman 22-cocliques and G=G226 for genuine 226 fields of positive charge. Native J is not the all-coclique count. Assume B=0. We prove **D=2 implies L≥142**, hence **without restricting D, L≥138**. This excludes subfaces, not the entire first entry. The last inference uses the earlier first-entry concentration theorem (commit 4af2a9c3e2551d3e2bae83aa6dcdb8d619b88e53): L≤137 already forces D=2. In particular this includes D=0.

## A centered frame of native 22-cocliques

Let P be the real orthogonal projector onto the 44-dimensional −4 eigenspace. For a native Hoffman coclique H put h=1_H−(2/9)1. Then Ph=h and its squared norm is 154/9. Distinct native blocks meet in 1 or 8 points, so their centered inner products are −35/9 or 28/9. See 2026-12-25-rank38-global-hoffman-cap and 2026-12-25-rank38-unique-042-stock for these restrictions and J≤42. For any k≤J choose k distinct actual blocks and set U=Σhhᵀ and Y=U−tr(U)P/44. Hence
  tr(Y²) ≤ b_k = (23716k+1225k(k−1))/81−23716k²/(81·44).

Choose one orientation of each true 018 axis f. The sign-independent operator X=Σffᵀ−18NP/44 has
  W=tr(X²)=324N+2Σ_i i²a_i−(81/11)(N+2Σ_i a_i),
where a_i counts unordered pairs of distinct 018 axes at absolute angle i, so that N+2Σa_i=N². See 2026-12-28-first-entry-018-frame-variance, commit 50035116465dadfea2dc626bfb474aae01f81690. By native integrality f·h=0 or ±7. Every nonzero contact, with its sign fixed by +7, transfers to a genuine 226 field via f−1_H; the known inverse multiplicity is at most two (2026-12-21-compatible-018-cap2 and 2026-12-24-018-native-hoffman-transfer-motifs). Thus the squared contact sum over selected blocks is at most 98G. The same sum by centered trace is 7kN+tr(XY), since (18/44)(154/9)=7. From tr((√tX+Y/√t)²)≥0 at rational t>0 follows the promised linear row
  **196G+tW+b_k/t−14kN≥0.**
Neither independence of cocliques nor a fixed number of blocks for all graphs is assumed. k=0 needs only the unconditioned W≥0.

## Exact prices

Suppose D=2 and L≤141. The previous first-entry ledger (4af2a9c3e2551d3e2bae83aa6dcdb8d619b88e53) supplies all original cone/edge rows. In particular the union of the two sources' 32 edges omits at most 5 common edges, so at least 59 edges cannot be doubly 121-centered, and g≤2772−2·59=2654. There is exactly one unordered 016 pair. The independent-020 clique-number / Turán price Q20,20,32≤5·141L/12 is the same row as in the concentration theorem with cap 141. Each certificate is a rational linear combination of full original-221 rows and the physical rows above.

| integer J | 0 | 1–2 | 3 | 4 | 5 | 6 | 7–8 | 9–42 |
|---|---|---|---|---|---|---|---|---|
| integer lower bound on L under L≤141 | 165 | 156 | 152 | 148 | 146 | 159 | 175 | 207 |

All cases contradict L≤141. The table is conditional on that upper cap; its entries are not unconditional lower bounds per J.

Run `python3 -IB verify.py` in the repository, or `python3 -IB verify.py ATLAS.zip BASE.py STOCK.py`. The verifier reconstructs the original 221 coordinates, checks exact source and price hashes, all signs, 903 multiplier terms and coverage J=0,…,42. It uses only Python's standard library. The two accepted exact Git blob IDs of the stock helper differ by a single trailing newline.

Independent maintainer-side complete cold replay on restored persistent sources exited 0: all eight 903-term exact original-221 certificates covering every integer J from 0 through 42. D=2,B=0 implies L≥142; previous D concentration then gives L≥138 without fixing D.
