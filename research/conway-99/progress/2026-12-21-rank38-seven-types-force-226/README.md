# Exactly seven, rank 38 without 018 or 026: all surviving supports contain a genuine 226

Zhang, Yongxian

Write Natt for the graph-wide genuine count, with both directions for neutral fields and one stated positive charge otherwise. Assume rank 38 and no true 018 and 026. The following hold without any support-size, Hoffman-coclique, or negative-triangle hypothesis:

| Count | Exact verified lower, rounded up |
| --- | ---: |
| N125+N226+N228 | 300 |
| N125+N226+N230 | 1998 |
| N226+N228+N230 | 1434 |

The [earlier seven-support sieve](https://github.com/mxym/math/commit/e932b2d04e668c71ef8bb6019ef26ed56f9c0260) listed eleven surviving exactly-seven supports. Exactly three of them omit 226, specified by the three triples above all having zero count. These are now impossible; thus at most eight of the original 120 remain (112 excluded) and each contains 016, 127, 226 and 337. There is no conclusion that 226 must occur if eight or more types occur, or that any of the eight supports exists.

## The native 028 edge row uses only rank 38, not the six-support palette

Let T=C123−99 be the actual positive-charge native unit 123 count, E=693·atom770 their total positive edges (one per unordered edge) and R=693·atom486 total positive-single edges over all oriented raw native 028s. Native means the original zero-class, not a seven-class extension. The native Fano shell C014=0 at rank38, **not** the global condition N014=0, by the [original Fano exclusion](https://github.com/mxym/math/pull/280). A native raw 123 is literal station or unit: a positive double subtracts its station to reach C014; a negative double after adding its station gives charge two cost22 with an impossible positive site; a +3 is a literal. Thus T is as stated. The +2 sites of raw native028 fields correspond bijectively to (true native123 b, marked positive x): f=d_x−b. There is exactly one positive double, and at most one negative double by negation. The overlap of the two sign classes consists of the 2E directions from an oriented adjacent positive pair in b. No triple can occur (one station shift would give charge ±1 cost at most nine). Consequently the unit 028 count is I=C028−12T+2E. See the [coordinate proof](../2026-12-21-last-six-native28-unit/README.md); do not import its numerical bounds.

For every genuine 028, each sign has 14 sites. The two shores have the same number e of edges, and each signed vertex sees four more opposite-sign than same-sign neighbors. The 91 positive pairs consume exactly 182−e common-neighbor slots. Negative sites consume at least 84+8e and the 71 zero sites at least (140−4e)−71=69−4e; hence e≤5. In nonunit directions, each genuine 123 b with e′ internal positive edges costs at most 26−6e′ positive-single edges across the two sign-lift families combined. For clarity, b has six positives and 17 negatives with 1+e′ negative edges; e′≤1 by 21+4e′≤30−e′. Write v for negative edges with a positive cap, u for positive edges with zero cap and w for negative-shore wedges. Summing over positive x, the positive edges in d_x−b total v−2w. In b−d_x the surviving old positive edges contribute 4e′; zero–zero edges among neighbors of x contribute 6−2e′−2u+v (the neighborhood matching), and mixed edges contribute 2(9−5e′−w−u) by the positive-pair budget. Total 24−8e′−4u+2v−4w≤26−6e′ since v≤1+e′. Double appearances only increase this upper estimate. The full [shore/edge derivation](../2026-12-21-last-six-native28-edge/README.md) uses no selected-family absence for these inequalities. Thus
\[
  R\le 5I+26T-6E,
  \qquad 5C028-34(C123-99)+4E-R\ge0.
\]
No native-028 numerical stock estimate, such as the old 47 high-edge lines, is used.

## Exact replay

Run `python3 verify.py ATLAS.json.gz UNRESTRICTED.tar.gz CONVEX.tar.gz` using the three hash-matched source files from the published seven-support sieve. The second and third archives may be their extracted certificates.json.gz. The script uses the real 138-coordinate station atlas. In atlas notation Natt=344 Uatt for these positive-charge genuine populations. It reads only the unconditional atom nonnegativities, the original uncontrolled colors and the indicated no018/no026 fullcone colors (same selection as the upstream sieve), the two absent unit coordinates, and the four named upstream inequalities N016≤2300, N121≤2772, 3N016+7N014≤6930 and 52N016+84N014≤83160+9N020. The last is the already verified no018 collision bound. No older six-support conditional equation, user-supplied private certificate, or individual missing triple assumption is used. The two source array payloads come from the seven-sieve's original public inputs. Each new rational multiplier identity is tested at all 138 coordinates and every inequality multiplier must be strictly positive.
