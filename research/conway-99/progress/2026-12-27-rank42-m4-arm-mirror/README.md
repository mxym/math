# One-repeat branch: exclusion of a positive remote, and the synthetic arm column

Zhang, Yongxian. Continue from the [at-most-one repeat theorem](https://github.com/mxym/math/commit/dfa41d900b809ce218ed1ae0da3fa84dbcfee701), only in the stated negative-center m=4 sector. The full sector is not yet excluded.

## The repeated remote R is not s-positive

Suppose s(R)=1. Label the two repeated arms 1,2, so their F_i physical footprints are (z,v,b_i) with distinct positive z,v and neutral b_i. Normalize so b_1 is matched to v and b_2 to z. The actual field T satisfies T(p)=1−s(R)−j, j the number of physical p-neighbors in {z,v,b_1,b_2}: this follows directly by evaluating Δ_R = d_z+d_v+d_b1+d_b2−s−T at p. As p is s-negative and is not one of the only two common negative sites F_1,F_2, T(p)≥0. Therefore j=0: all four displayed sites are remote.

First R cannot equal v. Otherwise each F_i is a nonneighbor of p with both its p-neighbors among C_1,…,C_4 (all its physical neighbors are remote). F_1 cannot see C_1 or C_2: their shared physical neighbor v is adjacent to F_1 and its edge with F_1 already has the common neighbor b_1. Thus F_1 sees C_3,C_4. The two F's already have both z and v as common neighbors, so F_2 must see instead C_1,C_2. This violates ordinary f symmetry: F_2~C_1 iff F_1~C_2. Also R≠z since their costs are six and eight.

The three remote s-positive points, known from the negative-center split into three local and three remote positives, must now be z,v,R. The only negative p-neighbor q has exactly three positive neighbors by As=−4s−2 and the unique negative edge p q. At most one is p-local (the matching mate of q in N(p)). Moreover q misses R: the two common neighbors of p and R are C_1,C_2 already, and q is neither. Finally q cannot be adjacent to both z and v because their two common neighbors F_1,F_2 are already used. Thus q can see at most one of the three remote positives and at most one local, not three. This excludes s(R)=1 uniformly for both placements of the q mate and every arm identification. Only s(R) in {−1,0} can remain.

In fact R has no physical p-neighbor at all, since its p-slot is {C_1,C_2}. Thus the previous native cross identity simplifies unconditionally to Δ_Uh(v)=ν_h−2 for either other arm h.

## A new exact charge-one trial applies even when no remote repeats

For any low arm i let π_i be its unmatched positive, and let μ_i be the other positive, so the unique internal edge in the footprint is μ_i~b_i. Define
```
θ_i=s+Δ_Ui−d_πi = d_μi+d_bi−Δ_Ri.
```
Then θ_i is a genuine charge-one, norm-29 vector, has s·θ_i=9, and has all coordinates in [−2,1], with at most one −2. Indeed ζ(U_i)=−1, equivalently s·Δ_Ui=−5, by K_pUi=0 as in the at-most-one repeat theorem. The single-arm entries give Δ_Ui(π_i)=1, so (s+Δ_Ui)(π_i)=2. Thus s+Δ_Ui has charge two and squared norm 42; subtracting d_πi yields 42+23−2(7·2+4)=29. Its product with s equals 23−5−(7·1+2)=9. The alphabet and uniqueness proof for *any* such integral charge-one field is exactly the native −2 argument; it does not require θ_i itself to be a matrix column. At an ordinary o it equals −[o∈F]−[U_i∈S(f(o))]+[π_i∈S(o)], which never equals −2: on F_i the last term is 1, and for F_j, j≠i, the middle term vanishes.

Consequences:
- π_i is the **only s-positive** site at which Δ_Ui=1. At a different s-positive site y, the positive set is independent and θ_i(y)=1+Δ_Ui(y)≤1.
- At the eleven s-negative sites not adjacent to π_i, Δ_Ui is nonnegative with at most one exception of value −1: each such site has θ_i=Δ_Ui−1. There are eleven because every positive has exactly six negative neighbors.
- The native Δ_Ri is 1 at both ends μ_i,b_i. Among their other neighbors, at most one further Δ_Ri-positive site can occur, and any Δ_Ri entry −2 must be adjacent to at least one end: use θ_i=d_μi+d_bi−Δ_Ri, and its alphabet and unique −2. The unique common neighbor of the adjacent ends is F_i, where Δ_Ri=−1.
- In the no-repeat topology the other three disjoint (a_j,b_j) pairs obey
  Δ_Ui(a_j)+Δ_Ui(b_j)=ν_i−2−[U_i~R_j].
  If ν_i=0, there can be at most one j with U_i~R_j: each such pair needs a −2 entry, and the three pairs are disjoint. On all but at most one of the three other pairs the two entries are both −1. Indeed without a −2 at either endpoint, each is ≥−1, forcing the sum −2 and equality in both entries.
