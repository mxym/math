# Actual 020/022/024 supplies for four opposite signed pairs in a neighborhood

Zhang, Yongxian

This is a graph-wide statement for any true neutral field X with m positive and m negative entries. It does not assume a missing shell or require a 337 at all. A paying root p is zero with exactly four positive neighbors Q, their four neighborhood mates M negative, and the remaining six near vertices T zero. A selected same-slot long pair at r with unit X gives just such a root with m=38-r.

Set e equal to the edge count on either shore: both edge counts agree because the two ways of counting cross edges give 4m plus twice the internal edge count. Write L for the sum of binom(deg_own,2) over the two shores. For z zero put h_z=deg_P(z)=deg_N(z), and let n_i count zero sites of height i. If d_Q is the total positive-shore degree on Q and d_M the total negative-shore degree on M, then the m−4 remote positives have 2(m−4) near parents in all. Their parents in Q account for d_Q, and their parents in M account for 12+d_M (four M sites see 16+d_M positives, four are their mates in Q). A T site has no near positive neighbor; all its positive neighbors are among these remote positives. Hence
```
Σ_{z∈T}h_z=2(m−10)−d_Q−d_M.
```
This counts actual contacts, not just the size of a possible parent set.

For completeness the shore co-degree identity is
```
Σ_{z zero} binom(h_z,2) = m(m−1)−6m−9e−L,
Σ_{z zero} h_z=10m−4e,
n_0=m²−19m+99−5e−L−Σ_{j≥3}binom(j−1,2)n_j .
```
Indeed the total number of common neighbors over all positive pairs is m(m−1)−e; the positive vertices contribute their own-degree pairs, while a negative vertex of own degree d contributes binom(4+d,2)=6+4d+binom(d,2). The second identity subtracts the own/opposite incidences from 14m. The last follows by the elementary binomial identity for nonnegative heights.

At m=10 the six T sites are blind. The zero count forces e=0, n_0=6 and p is the unique zero of height at least 3, as in the farthest-axis proof. At m=11 the T contact sum is at most 2, so p sees at least four genuinely blind sites. Together with h_p=4, the last identity now implies e=0. If another root p' of this four-opposite-pair kind were present, the two height-four roots would imply n_0≤11−6=5. Their sets of at least four blind neighbors would overlap in at least three, violating λ=1 or μ=2. Thus for 022 the root is again unique on the entire underlying line. The statement is about eligible roots, not all height-four zeros unless specified.

At m=12 the six T sites similarly give at least two blind neighbors. If there are l eligible roots, n_0≤15−5e−3l; hence e≤2, and l≤4/2/1 at e=0/1/2 respectively. This uses only the actual X, not potential configurations. The sign reversal interchanges Q and M at each given root; it cannot create further physical roots.

Consequently with N_s[e] counting directed actual unit neutral fields whose individual shore edge count is e, the chosen cross-component pair tickets with unit X at each indicated distance have the global bounds
```
r28 ≤ N020[0],     r27 ≤ N022[0],
r26 ≤ 4 N024[0]+2 N024[1]+N024[2].
```
The endpoint receives (X,p) from the component-pair construction. The near positives recover Q and hence b+b' and the selected unordered component pair by the [physical midpoint inverse](2026-12-24-any-337-slot-charge-four-pair-two-roots.md). Thus each orientation is counted only once per root, including when the other mate slot is occupied. Nonunit X, or different costs and asymptotic shell counts in place of physical fields, are not covered here. The stronger r27 center comparison in [the preceding note](2026-12-24-same-slot-unit-long-mate-axis.md) also shows that two paying mate slots at r27 must use the same underlying axis. No nonexistence follows from this price alone.
