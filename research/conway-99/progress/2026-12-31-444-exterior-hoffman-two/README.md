# The 55-site complement of a true 444 contains at most two Hoffman 22-cocliques

Zhang, Yongxian

In any SRG(99,14,1,2) let −1_Z be a genuine 444 and B its 55-site complement. There are **at most two** Hoffman 22-cocliques inside B. No binary rank, seven-rank, missing shell or numerical infeasibility is used. By the [exterior short-lattice theorem](../2026-12-31-444-exterior-short-lattice/README.md), this also gives at most one actual 022 supported there. The pairs (Z,C) counted have an equivalent description as partitions into pure 44-, 22- and 33-sets: T=B minus C satisfies (A+4I)1_T=6·1. This is not an assertion that all true 333s admit such a partition.

Suppose that three distinct Hoffman sets C₁,C₂,C₃ avoid Z. By the exterior short-lattice theorem their pair intersections t are in {6,7,11}; an 11-pair forces the other two intersections to be six. Let r be the triple overlap and O the points in B lying in none of the three. With I=C_i∩C_j and W=B minus (C_i∪C_j), the six B-neighbors of any I site are all in W. For every w∈W,
    d_I(w)=2+d_W(w)
since B has degree six and C_i,C_j each contribute four neighbors. In particular W induces exactly (6t−2(11+t))/2=2t−11 edges. For the remaining C_k let u_ij be the number of these W-edges incident to C_k. This counts endpoints without multiplicity since C_k is independent. The sum of d_I over C_k∩W is 4(t−r): each site in I minus C_k has four neighbors in C_k, those in the triple overlap none. Thus
    u_ij = 4t−44+2(t_ik+t_jk)−6r,     0≤u_ij≤2t−11.
Also |O|=t₁₂+t₁₃+t₂₃−11−r, and exactly 2t−11−u_ij edges of W have both endpoints in O. All three calculations therefore give the same edge count on O.

Before using even that last equality, the integer intervals leave only two patterns up to permutation:
* (6,6,7), r=1, (u₁₂,u₁₃,u₂₃)=(0,0,2);
* (7,7,7), r=2, all u_ij=0.

In the second case |O|=8. Each of the two common points has all six B-neighbors in O; they would have at least four common neighbors.

In the first case |O|=7 and O induces exactly one edge. Any edge from O to a site in exactly one selected set, say C_k, counts in u_ij for the other two indices. There are at most two such edges in total. Therefore only **four** sites of O at most can touch a site of membership zero or one (at most two endpoints from the single internal edge, plus at most two more sites from single-membership edges). But the unique common point has six distinct B-neighbors in O. Each such neighbor w sees four points in each of the three sets, total membership 12 among its six B-neighbors. One is the common point, of membership three; if the other five all had membership at least two the total would be at least 13. Each of the six w must therefore touch a site of membership at most one, contradiction.

Run `python3 -IB verify.py` for the complete intersection/charge arithmetic. Distinct 444 owners and different marked partitions should not be merged for a global incidence count.
