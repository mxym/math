# True high-overlap 337s use all four caps; a full 226-square cap inventory

Zhang, Yongxian

For any square-marked genuine 226 g (positive nonadjacent pair H, both common neighbors P negative), let b be a genuine 337 with its two positive vertices P and its hats H negative. Write K for their common negative support size, ℓ for the number of b-negatives on the 12 leaves L=M∪G, and a for the number on the four square-edge caps M. **At every rank**, with no marker absence assumed, the following are necessary:
  
| a | 0 | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|---:|
| maximum K | 5 | 7 | 11 | 14 | 16 |

In particular K=15 and 16 each require (ℓ,a)=(8,4). These produce a genuine signed-unit **127** and **125**, respectively. A rank-38 22-set containing a tight Q=4 co-positive 21-set, with no genuine 024 or 026, therefore has Q≥7 if there is no genuine 127. When 127 is allowed, the Q=6 possibility is not excluded. Neither the full last seven-marker branch nor an entire rank is ruled out.

## Direct all-rank cap argument for the high overlaps

Let D=3I−A and D_P=D1_P. The integer field u=g−b+D_P has charge one, squared norm 57−2K, equals +1 on each P and zero on each H. In fact g·b=K−4, D_P²=50, g·D_P=−6 and b·D_P=26. At an unmarked cap x adjacent to P_i,H_j, the three summands of u yield −1−0−1=−2.

If K=16 the rank-free edge inequality in the [preceding theorem](https://github.com/mxym/math/commit/829865d7ddb88a303223c6d7d64157a7b8282584) already forces a=4: the marked T and G require at least 2(K−8)+(8−a)+(8−2a) edges to the 4+a unmarked A, which have at most 3(4+a) such edges.

For K=15, g′=u+D_x would have charge two and squared norm 26. It is genuinely signed-unit: subtracting the station of any positive double produces a charge-one vector of norm at most 13, and adding that of a negative double produces charge three of norm at most 29, both impossible. For the former, the charge-one minimum 21 follows from the established short-field hierarchy. The coordinates at x and P_(1−i) are both +1, hence exhaust all positives. These sites are nonadjacent; x has no neighbor on the P diagonal other than P_i. Their two common neighbors are H_j and x's unique A neighbor y, which is on the other P side because the unique common neighbor of x and P_i is H_j. At H_j the new field g′ equals −1. At y, u(y) is 0 or −1 (g(y)=0, D_P(y)=−1), so g′ must also be −1 since it is signed-unit. Thus g′ itself has the square property, and both common neighbors are negative. Its four square caps must all be negative by the [all-rank square theorem](https://github.com/mxym/math/commit/ca838597d814bd4bc5ba2cbeeaa4d7fa62e2af7b). But the cap of its edge x–H_j is precisely P_i, where g′(P_i)=1−1=0. This contradiction excludes even one unmarked cap.

At either high K, ℓ=8 by that square theorem. All four caps are now marked in b, four of the eight G are marked, none of Z, and 12 A sites are marked. The vector u is genuinely signed-unit without invoking a shell classification: on M it is −1; on A,G,T it is zero or −1; on Z it is zero; on the 41 ordinary dark sites its positive coordinates are exactly the b-negative ones. This gives its positive pair P plus exactly 21−K ordinary dark vertices, and no others. Its true 127 or 125 status follows from its norm. For fixed g,P this transform is injective, with b=g+D_P−u. We do not assert distinct u for different g. The application to the additional source uses the [unique Q6 extension theorem](https://github.com/mxym/math/commit/829865d7ddb88a303223c6d7d64157a7b8282584), not an assumption that a 21-subset is already a complete fiber.

## Full all-rank cap grid

Begin with the [nine degree profiles](https://github.com/mxym/math/commit/be52d3da0e7bc5ea2f5b15470568908e2739d62a) for d(v)=|N(v)∩L|, including no degree zero on Z or D0. In the exterior roles M,A,G,Z,T,D0 the b-negative counts are a,16−a,ℓ−a,8−ℓ,K−ℓ,9+a−K+ℓ. The sum of d on these exterior negatives equals 64−4ℓ. Choosing the prescribed number of sites in each known degree histogram leaves 158 integral triples (K,ℓ,a); they are *necessary* profiles, not realized configurations.

Split the eight physical vertex roles P,H,M,A,G,Z,T,D0 by their b-negative bit, retaining only nonempty cells. For each root enumerate its possible numbers of neighbors in all these cells. The five special role rows and the three ordinary role rows are exactly as in the nine-profile theorem. Split each row respecting all actual populations (omit the root) and impose the exact b row: its number of b-negative neighbors is 6 + its number of P-neighbors + 4b(root). If a nonempty root type has no row, the triple is impossible. Globally the types have known sizes n_i. For distinct i,j their directed edge totals agree; further, writing x_i for the number of i-neighbors at a varying root,
  
    Σ(x_i x_j + [root of type i] x_j) = 2 n_i n_j + 12[i=j] n_i.

These identities include i=j and are precisely A²=12I−A+2J. Each sparse integer price computes an exact weighted total T from them and a rigorous upper bound M by maximizing its integer score over all rows separately for every root type and multiplying by each type's population. All 42 reported margins T−M are strictly positive. Nine more triples have an empty root type. The other 107 are not excluded by this package; feasibility of a genuine graph is not claimed. In particular the K15 three-cap case has 813 different rooted count rows with an integer margin of 266, independently of the short proof above.

Replay with Python 3.10+, standard library only: `python -I verify.py`.
