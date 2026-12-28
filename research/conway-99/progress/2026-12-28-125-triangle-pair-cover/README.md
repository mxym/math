# Paying for two-positive-edge 125s on two anticomplete triangles

Zhang, Yongxian

Let Π be the number of actual induced triangular prisms in an SRG(99,14,1,2), A₂ the number of genuine positive-charge 125 fields with two positive edges, and H₂ the total number of negative edges whose unique cap is positive, **counted separately in each of those A₂ fields**. For an unordered physical four-set X inducing the two-edge matching write t_X for the number of these fields positive on X; Rep=Σ_X max(0,t_X−1). Then at every rank, without a shell-absence hypothesis,
~~~
 A₂ ≤ 49896−6Π − ceil(20(4158−3Π)/7) + H₂ + Rep
    = floor(38016 + 18Π/7) + H₂ + Rep.
~~~
More precisely, at least ceil(20(4158−3Π)/7) different candidate X are unavailable to a field with no positive-capped negative edges. This is a distinct-four-set count, not a bound silently equating fields with their four-set. Neither the number of prisms nor the possible repeated mothers is being set to zero. It is a necessary supply inequality, not an exclusion of the first entrance.

**Initial supply.** A genuine 125 has seven positive and eighteen negative sites. For its two positive edges the four ends X induce 2K₂; no other site sees three members of X since D_X−Y is a genuine 341. Moreover Y is negative at every site seeing two X stations. For the latter, D_X−Y ≥−1 implies −2−Y_i ≥−1, hence Y_i=−1. See the [four-endpoint fiber and exact triangle count](../2026-12-28-125-four-endpoint-fiber/); only the unconditional parts are used. Each X is assigned to the unordered pair of distinct, disjoint physical triangles containing its two edges. Their crossing edges form a matching; any crossing must join their two omitted vertices, or an X-edge condition or the no-three-neighbor test fails. Thus there are nine candidate X for each anticomplete triangle pair and one for each triangle pair with a single crossing. (Disjoint triangles with no crossings have no external three-neighbor: any exterior point sees at most one point of each triangle, by the unique common neighbor of an edge.) Let Q_j count unordered pairs of disjoint triangles with j crossing edges. There are 231 triangles, sum Q_j=24486, sum jQ_j=24948 and sum binom(j,2)Q_j=4158; the last moment counts two choices of internal opposite edge pair on each of the 2079 physical squares. Q₃=Π, so Q₀=3696−Π, Q₁=16632+3Π, Q₂=4158−3Π. The uncharged candidate supply is 9Q₀+Q₁=49896−6Π.

**Local obstruction and distinct positions.** At one anticomplete triangle pair T,U, designate either triangle as the three rows, the other as three columns. Each of the nine pairs of a row vertex and a column vertex has two common neighbors; all eighteen sites are different, since no exterior station can see two points of either physical triangle. At a fixed row its six such sites lie in its matching link. Two from the same cell cannot be paired: they already have two common neighbors, the row and column anchors. Each matched edge within these six row neighbors therefore connects two distinct columns. Write m_(i,b) for the number of such edges at row i between the two columns other than b. The vector at a row belongs to
~~~
 M={v in {0,1,2}³ : every pair of its coordinates has sum ≤2}.
~~~
There are eleven vectors: total zero; total one; total two (either 2 or 1+1); and (1,1,1). The inequality reflects exactly two sites per cell. Define the analogous column vectors n_(j,a). Across the six rows/columns we use the FULL independent eleven-choice domain as a superset, not an assumed geometric realization.

Omitting row vertex a and column vertex b selects an X (the four remaining anchors), with eight physical common-neighbor sites in the resulting 2×2 block. Define
~~~
 w_ab = Σ_(i≠a) m_(i,b) + Σ_(j≠b) n_(j,a).
~~~
These counted edges are all different (there is no edge internal to a cell). In a genuine Y positive on X, both ends of each such edge must be negative, and their shared positive row or column is their unique physical triangle cap. Thus every actual field at a slot with w_ab>0 pays at least one real H₂ incidence.

For any slot, **the entire eight-site subgraph of this block has at most five edges**, not only those in w_ab. In fact the 12 sites Z comprising X and these eight sites have exactly 18+e edges: the two on X, sixteen from X to the tips and e among the tips. For D=3I−A, the actual integral field V=D 1_Z+1 has charge 3 and norm 123−14e; use d_i²=23, d_i·d_j=2−7A_ij for unequal stations and sum d_i=−11. (Here the last scalar means the sum of the entries of a single d_i.) At each tip z its value is 2−deg_8(z), so the tip subtotal is 16−2e. The absolute-sum mass bound is 33, hence e≥7 is impossible. At e=6 the norm is 39, leaving Σ V_x(V_x+1)=6. The tip subtotal 4 requires defect at least 8, because k(k+1)≥2k for every integer k. Consequently all physically possible tables have w_ab≤5 in every slot.

Let K be the number of the nine slots with w_ab>0. Writing s_i for the row or column sum of each of the six vectors, the complete finite integer inequality is
~~~
 K ≥ (10/7) Σ_(i=1..6) s_i/(1+s_i).
~~~
The self-contained checker enumerates all 11⁶=1,771,561 ordered arrays and only discards those with some w_ab>5. Every test is integer (12s/(1+s)=0,6,8,9). The minimum ratio is sharp in this conservative table domain; the equality label with nonzero price has K=5, sum 12s/(1+s)=42. This does not say that this label is physically realizable.

**Global normalization.** For each triangle U and point r blind to U (it lies outside U and misses it), the 14 neighbors at r form seven mate pairs. Six tips see U: each of its three vertices has two common neighbors with r and the six are distinct. Let s be the number of mate pairs in these six. The number of mate pairs among the other eight tips is exactly 1+s. Each such pair determines one triangle T through r anticomplete to U, and every such T occurs this way. At each of these 1+s occurrences the row count seen by r is exactly s. Their contribution to the total price s/(1+s) is therefore precisely s. On the other hand every one of its s double-visible mate pairs determines a triangle on r crossing U exactly twice: its two visible vertices see distinct U vertices, and r is blind. Conversely each unordered two-crossing triangle pair supplies one such incidence in either orientation (the unmatched vertex is unique). Thus summing the six row/column prices over each **unordered** anticomplete pair gives exactly 2Q₂; there is no further factor two. Distinct bad slots counted on different pairs are distinct four-end sets by the unique triangle assignment. Their total is at least ceil(20Q₂/7).

Finally the number of occupied distinct X is at most the raw number of slots minus this many, plus the number of bad slots actually occupied. At each occupied bad slot choose one mother; it incurs a positive-capped negative edge. Different occupied slots choose different fields, since an A₂ field has a unique X. Their number is therefore at most H₂. Adding Rep converts the distinct-occupied count exactly to the number of genuine fields as claimed.
