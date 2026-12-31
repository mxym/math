# Matching the two ends of ordinary full pairs rules out the 34-label star

Zhang, Yongxian

At a station supporting 23 ordinary 016 lines, suppose their four-tip sets use 12 neighbors, comprising five complete mate pairs. Let s count different full tip pairs and P the sum over them of binomial(load,2). Then **s=34 is impossible, and at s=35 one has P≥138**. In conjunction with the [previous complete-neighbor bound](../2027-01-01-ordinary-nonlinear-transfer-539/), s≥35. There is no assumption about 018 or 026, any Fano, or any native set. The proof below uses only the ordinary-core local rules and integer counts.

## Two-endpoint identity

Use the active-tip graph H whose edges are the full pairs. For tip u let a be the number of lines through it, b the number on which it is an endpoint of the private pair, c its degree in H, e the indicator that its mate is active. There are 10 paired tips and two unpaired. Every through line gives a four-tip block, all its tips nonmates; five pairs are full, and the sixth (its private pair) occurs just once across all blocks. No two blocks share three tips. These facts and the one-tip inequalities below are the inputs from the cited theorem. In particular two different lines contribute to at most one full pair, hence P≤binom(23,2)=253.

A full pair uv (an edge of H) has some positive load n. Of its n blocks, let x have their private pair incident with u, y incident with v, and r have neither. These disjoint cases give n=x+y+r. Write c,d for the H-degrees of u,v. All 2n other tips are distinct by triple uniqueness. In a block at u both other tips are full partners of u unless u belongs to its private pair, in which case exactly one is. Therefore
~~~
2n−x ≤ c−1,      2n−y ≤ d−1.
~~~
At u the n's over its full edges sum to 3a−b. Its r's sum to a−b: a block in which u is not private has just one edge out of u opposite to the private pair. The x's sum to 2b: if u is private, the block still has two full edges incident with u; the other blocks do not contribute. The load of any uv is at most floor((k−2−e_u−e_v)/2) by excluding both endpoints and their active mates.

## Complete finite relaxation

Core.py (actual filename: core.py) generates nonnegative integer population variables. One type of column is a single tip, possible e,a,b,c ranged without assuming its geometry reconstructs a graph. Keep 1≤a≤23, 0≤b≤a, c≥2, c+b≤k−1−e and 3a−b≥c. For L(w)=binom(w,2)−max(0,w−(k−j−1)), keep 3a≤L(c+b), 3a−2b≤L(c). These bound, respectively, the nonmate pairs of further tips in triples at u and those using only full partners. If h=min(c,k−2j−(1−e)), keep also
~~~
3a−b ≤ h floor((k−2−e)/2)+(c−h) floor((k−3−e)/2).
~~~
At most h full partners have inactive mates. Sum the tip columns to paired/unpaired populations and totals 4m,2m,2s for a,b,c, where k=12,j=5,m=23. Assign each tip to the class (e,c).

The second type is one full edge: an unordered pair of endpoint classes, all possible n,x,y,r as above, with objective binomial(n,2). For each class equate counts of incident edge ends, total n, total r and endpoint-private loads respectively to sums of c,3a−b,a−b,2b on its tips. Both ends of a within-class edge are counted. Every actual star gives a feasible vector of these columns; no sufficiency is assumed. Only the empty (unsplit) degree-partition option of the general generator is used here.

Each JSON supplies signed integer multipliers for the exact equality rows. With scale Q=10^6 the checker takes the largest nonnegative excess eps of any weighted column over Q times its objective. There are k+s≤k+binom(k,2)=78 columns counted with their actual multiplicities; subtracting 78 eps from the weighted right side therefore gives a rigorous lower numerator. At s=34 the resulting integer lower bound exceeds 253; at 35 it is 138.

Run python3 -IB verify.py. Python standard library only, no input files beyond this directory and no optimization software.
