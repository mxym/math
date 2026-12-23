# A global lower bound for genuine 129 fields and repeated signed stars

Zhang, Yongxian.

Scope: the rank-38 remaining seven-family face (no 018, 026, 024, 228, 230). No conclusion of nonexistence. Counts of charge-one fields use their actual signs, not signs up to a global minus. This note uses the eight exact source inputs of main ca393bc62e591db2c81e8d37a95ec80565a3ed6f and the all-rank 335 inverse bound of main 30a94832.

Let U be the number of genuine 129 fields, and E the total number of unoriented edges with both endpoints positive over all such fields. In each such field the nine positive stations span a matching plus isolates. Indeed, for a positive edge e=uv the reflected field D_e−f has charge one and norm 29 (station Gram 23 diagonal and −5 on adjacent stations, giving ||D_e||²=36; inner product of a charge-one f with d_u is 7f_u+2=9 at either endpoint). At a third positive adjacent to at least one endpoint, its entry is at most −2, which cannot occur in this shell: adding that station would produce a raw charge-two field of norm at most 28; if the entry were less than −2 the new norm would be below 28. At norm 28, a double of either sign reduces again to charge one of norm at most 15 or charge three of norm at most 31, both impossible (respective minima 21 and 33), so a charge-two field there would be a missing genuine 228. Thus each of the E edges uses two different positive stations in its field. Every genuine 129 has at most four positive edges, and the number with four is at most ten per 335 image, by the cited 335 inverse theorem. Hence E ≤ 3U+10G335. Using G335, which includes all genuine possibilities, is a valid upper stock.

The only nonunit raw 129s have a single +2: subtracting its station d_z gives a neutral norm-20 field y with y(z)=−1. Raw 020s are unit (a double would shift to a charge-one field below norm 21). Conversely each y and each of its ten negatives z produce a raw 129 as y+d_z. A same-sign edge in y would shift on both endpoints to a missing 228, so its two shores are independent. The site z sees four positives and no negatives, by (A+4I)y=0. Consequently y+d_z has one double (+2 at z), six +1 stations among the old positives not adjacent to z, no negative double, and no adjacent pair of positive entries. This inversion is unique. In particular the discarded raw fields collectively contribute exactly 60G020 occurrences of +1 but no ++ edges.

The rank-38 nonisotropic shell normalization is 344 (9·29−11=250 nonzero modulo 7). For an ordered neighboring pair whose first site is +1 in a raw 129, the second can only be zero, −1, or +1. Their public canonical rows are respectively 440, 501, 776; the verifier checks these exact raw labels, or they can be obtained by the station shifts in the source atlas. Uniformly counting the first vertex and any of its fourteen neighbors gives the following rows (a denotes public station-atom coordinates):
* 9U=99·344(a440+a501+a776)−60G020.
* E=693·344 a776 (each physical edge counted once).
* I=9U−2E counts genuine isolated positive-root flags.

The verifier proves a separate exact nonnegative combination of the prior signed rows and 3U+10G335−E for each lower bound; no floating point or optimizer is needed. Every coordinate and all inequality signs are checked. One obtains U≥197529 and I≥590869. For an isolated positive p, (A+4I)f=−2·1 implies exactly six negative and eight zero neighbors. Therefore there are only 99·C(14,6)=297297 bins (p and its literal six negative neighbors). For bin multiplicity b, C(b,2)≥b−1, even if b=0. The number of unordered pairs of distinct genuine 129s with the same entire signed rooted star is consequently at least **293572** when counted with the common isolated root. This is not a bound for distinct unrooted pairs without a bound on the number of shared roots.

Run: python verify.py prior-verify.py input0 input1 input2 input3 input4 input5 input6 input7. The prior source and all eight files are pinned byte-for-byte. Expected output:

true129 terms 137 exact 635052158126388038927958544606005240921178700/3214994576862701377681242725698197637747 integer lower bound 197529
true129 isolated positive flags terms 136 exact 1299908161254427853225472468035950174131074350121936/2199995187054357577592332647461000127092825025 integer lower bound 590869
unordered equal signed-star pairs rooted at an isolated positive >= 293572

Independent exact replay: both full 144-coordinate certificates and expected integer lower bounds passed against all eight pinned source inputs in a fresh cloud run.
