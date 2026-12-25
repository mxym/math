# Actual Hoffman zero sites bound ternary double fibers

Zhang, Yongxian

Assume the selected rank-42 N=412 face and hypotheses of [the unique-H theorem](../2026-12-24-rank42-sole-hoffman-412/README.md). Fix the true 22-coclique C. For a projective balanced word in the ternary null space of the C-to-exterior incidence B, retain only those exchanges that actually give a repeated projection among equitable 333 marks. The number of these is at most **9**. More precisely the bounds by shore internal edge count e=0,1,2,3,4,5 are 9,6,5,2,1,1; none for e>=6 by the previous physical switch bounds. Thus at least **376** of the 412 projections are distinct; the asymmetric nullity-two type or any one-dimensional kernel gives at least **403**, and the zero kernel gives all 412.

Write z for the balanced word on C with six plus and six minus, and v=(z,-B^T z/3) for its physical unit switch, positive and negative shores P,Q of size 14. Put Z=P union Q. Every exchange of this one switch has the form P union D_i, Q union D_i, of size 33. The two marks are high (intersect C in 12); hence |D_i intersect C|=6, |D_i outside C|=13. The 10 points in C outside Z and the remaining 61 outside both C and Z will be called inside and outside pools. For r outside Z put q_r equal to the number of neighbors on either one shore; these agree as Av=-4v. A point in D_i has q_r<=2, and summing degree two over P gives sum of its q_r over D_i equal to 28-2e.

Each block in the exterior has either signed sum zero or three up to sign, so each nonzero exterior switch coordinate corresponds to a four-block with exactly three of the same sign and one zero C site. Eight exterior sites have each sign, since v has 14 sites per shore. Consequently **sum of the ten inside q_r is exactly 8**; q_r<=4 since each such block uses three sign sites and each inside-sign site pair can appear twice (6*2=12). This bound concerns every kernel direction actually used.

Let n_r count visits to r by the m sets D_i. The exact energy E=sum n_r^2=19m+2 sum_{i<j}|D_i intersect D_j|. Its upper bound follows from [the known eight physical residue labels and distance list](../2026-12-24-rank42-333-disjoint-switches/README.md); the checker enumerates every label multiplicity, allowing every noncontradictory pair. For the lower bound, the global q histogram is enumerated by its size 71, its first sum 140-4e and its binomial second moment 98-9e-a2 where a2=0,...,2e counts internal degree-two sites in both shores, exactly as in the cited source. Take its q=0,1,2 pool sizes and subtract the inside sizes, trying every inside histogram on ten sites (q<=4 and sum 8). In each pool of b sites visited p times, the least squared energy is attained by distributing integer visits as evenly as possible. Enumerate the three occupancy totals in each inside/outside part: their unweighted sums are 6m and 13m and their combined q-weighted total is (28-2e)m. This only relaxes the true constraints and gives a valid lower energy. No sign-sensitive projection inequality is used. The complete contradictions are:

|e|forbidden m|lower energy|upper energy|
|--:|--:|--:|--:|
|0|10|706|690|
|1|7|373|367|
|2|6|298|282|
|3|3|97|91|
|4|2|56|50|
|5|2|66|50|

Larger populations contain a forbidden subfamily. Each double fiber has one direction and each fiber has size at most two, by the unique-H theorem. There are at most four usable projective balanced words, or at most one on the specified asymmetric or one-dimensional cases. Subtraction now proves the claim. This is a stronger necessary inventory, not an exclusion of N412 or a whole rank. Replay with Python 3 (standard library): `python3 -I verify.py`.

Source note: for y_i=1_(P union D_i)-1/3-v/2 the common value on P and Q is **+1/6**, not -1/6. The one-direction squared inequality in the switch paper is unchanged. The ledger above does not rely on that inequality.

