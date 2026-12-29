# Every Hoffman exterior has ternary block defect at most four

Zhang, Yongxian

For **any** physical Hoffman 22-coclique C in a hypothetical SRG(99,14,1,2), with exterior blocks given by the 77 columns of the 22-by-77 incidence matrix B, the ternary code H=ker(Bᵀ mod 3) has dimension at most four. There is no rank or missing-shell assumption. For the exterior frame L in the [real and mod-seven exterior theorem](../2026-12-30-hoffman-exterior-tight-frame/README.md), putting h=dim H gives
~~~
rank₃ L = 21−2h ∈ {13,15,17,19,21}.
~~~
In particular at rank 38 the exterior 22-dimensional integer eigenspace has determinant 3^(21−2h)7^r, with r=16 or 18 according as C is native or nonnative. Every full-size exterior principal determinant is 3^(1+2h)7^(22−r) times an integral square. No value of h from zero through four is claimed attainable. The argument for h≤4 uses only the 2-(22,4,2) design with pairwise block intersections ≤2, including the short uniqueness calculation below.

## Words and their support

Write a,b,z for the numbers of positive, negative and zero sites of a ternary word of H, represented by signs 0,±1. Since BBᵀ=12I+2J, its coordinate sum is zero mod 3. The integer vector Bᵀx has coordinates 0,±3. From ||Bᵀx||²=12(a+b)+2(a−b)² one gets a+b divisible by 3, hence a,b divisible by 3. Every word is isotropic over the ternaries; polarization shows H is totally isotropic.

Complementing a given pair inside either of its two blocks negates the sum of the pair labels mod 3. This pairs equal multiplicities of the nonzero opposite sums amongst all C pairs. Consequently az+binom(b,2)=bz+binom(a,2): either a=b or z=7. At a positive site each of its fourteen blocks must contain a negative or at least two further positives. Hence 14≤2b+(a−1); the reversed bound holds if b>0. For a balanced nonzero word these facts give only (a,b,z)=(6,6,10) or (9,9,4). The unbalanced options have weight 15, and up to negation the (a,b) are (0,15),(3,12),(6,9). Thus there are five nonzero composition types up to sign.

## At most one monosign word pair

A monosign word of weight 15 normalized to positive has seven zero sites U. All blocks meet U either in one site or in all four. Exactly seven blocks are contained in U by the totals. For each such U form a signed incidence vector f_U equal to +1 on U and −1 on those seven blocks, zero elsewhere. Even without using any eigenvector theorem, two distinct U,V with t=|U∩V| have
~~~
f_U·f_V = (7/3)(t−1).
~~~
Indeed the exterior vector for the seven contained blocks is (Bᵀ1_U−1)/3; use BBᵀ=12I+2J and B1=14·1. It follows t=1 or 4. At t=1 the proposed zero inner product is below the one shared positive site. At t=4 it requires three distinct blocks fully contained in U∩V, which has only four sites. Neither is possible. Equivalently these are genuine Fano fields with positive shore in C, but that fact is not needed. This proves the bound for the whole kernel and any subcode.

## Excluding a five-dimensional subcode

Suppose a dimension-five subcode exists. Its ternary dual contains all 77 constant-sign block words as well as the all-ones word. The following are lower bounds in the dual for (number of +, number of −), before applying negation or adding the all-ones vector.
~~~
(4,0):77    (4,4):2310   (3,3):3080   (2,2):231
(4,2):231   (6,1):1540   (8,0):165
~~~
Each block meets 30/40/6 others in 0/1/2 sites from the design. For disjoint pairs and one-overlap pairs their ordered differences are injective: the positive and negative 4-sets or 3-sets each identify a block (triple intersections are forbidden). For two-overlap pairs the positive pair already has only two possible containing blocks, hence at most two ordered predecessors per difference. For sums with two-overlap, the common negative pair determines both blocks. For one-overlap, after removing the common negative point, another bipartition of the six remaining sites into triples would give a block sharing that point and at least two more with a first block, forbidden. For disjoint sums a given eight-set has at most 14 contained blocks, since no triple is repeated; each has at most one complement, thus at most seven unordered predecessors. The sign and all-ones symmetries permute the three color sizes without any multiplicative factor. In particular the dual has at least 2·77+231=385 words of weight four.

Enumerate the nonnegative numbers of antipodal pairs of the above five types, summing to 121. The standard character orthogonality identity gives the exact number of dual words with i pluses and j minuses: divide by 243 the coefficient of X^i Y^j in the sum over the primal words of the products of (1+X·omega^k+Y·omega^(−k)) over coordinates of residue k. Here omega²+omega+1=0. Require nonnegative integer values and the indicated physical lower bounds. For speed the verifier first checks ordinary weights 0 through 4 by the equivalent ternary Krawtchouk formula. Exactly ten ordinary profiles survive. The full exact check leaves only
~~~
(36,25,3,6,51) and (54,16,3,6,42).
~~~
The third component counts monosign 15-word pairs, so both demand three although at most one is possible. This excludes any five-dimensional subcode, proving the result.

Finally L≡−Bᵀ(I−J/22)B mod 3. The coefficient-sum-zero space on C is nondegenerate of dimension 21. The image of (I−J/22)B in it equals H-perp there, by ordinary duality and H⊂1-perp. This image has dimension 21−h and radical exactly H since H is isotropic. This proves the displayed rank and the determinant consequence follows from the cited projector result.

Reproduce with `python3 -IB verify.py`. Standard library only, no downloaded tables or linear-programming solver.
