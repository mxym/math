# The mixed corner costs an exceptional 123 pair

Zhang, Yongxian

Work on the selected rank-42 three-type face with unit support contained in {026,228,230} and the raw absences recorded in the [339 census](https://github.com/mxym/math/commit/fc837b07ca5922ebd80070b1415256c9a86db73e). Recall B is the signed 014 count (0 or 2) and S=G123−99−7B counts the genuine remaining six-positive/seventeen-negative 123 fields. Let S₁ count just those among S with a positive edge. Let H count **unordered pairs of triangle axes through a center** whose two directional deficits are both 1, summed over all 99 centers, as in [Cinna Davis and Orda's grid crossing argument](https://itsdavis.com/solved-conjectures/docs/conway-99-crossings/proof/).

**H ≤ 4S₁ ≤ 8⌊S/2⌋.** In particular every single one of these mixed corners is absent whenever S≤1. This is simultaneous over the entire graph, both with or without a Fano. It applies to both no-Fano minimal 333 inventories N=412 and both one-Fano minimal inventories N=524 of the [physical ledger](https://github.com/mxym/math/commit/fc837b07ca5922ebd80070b1415256c9a86db73e). It does not say the graph or these inventories are excluded.

## From a mixed corner to a signed charge

Use axes (p,A₀,A₁), (p,B₀,B₁). Let Xᵢⱼ be the other common neighbor of Aᵢ,Bⱼ. These four vertices are distinct and each touches only its indicated Aᵢ,Bⱼ among p and its neighbors, by the two-common-neighbor bound with p. The two deficits are 2 minus the numbers of present far horizontal and vertical links. If both are 1, the two missing links meet in a single far vertex. Rename rows and columns so this vertex is x=X₀₀, with y=X₁₀, z=X₀₁, r=X₁₁. The far links present are r–y and r–z; the missing ones are x–y and x–z. The far diagonal y–z is impossible: its endpoints already share r, and creating a triangle at r–y would add z as a second common neighbor beyond A₁. The only remaining potential non-rook edge is x–r.

Write X for the nine points, h=1_X. The actual neutral field v=(3I−A+J/9)h is integral; its norm is 7(27−2e(X)+9). At an interior point it takes the value 4 minus the induced degree. If x–r were present, e=17 and v would be Fano. Its values at x and y would be +1, and at B₀ zero. Yet x and y have common B₀, whereas every pair of Fano positives has its two common neighbors among the negatives. Thus **no** x–r. Then e=16, v has cost 28 and is +2 at x, +1 at y,z, and zero on the other six points of X. This argument explicitly accounts for both possible far diagonals.

Define w=d_x−v, d_x=3e_x−1_{N(x)}. The field w is a true charge-one, cost-23 field since d_x·v=7v_x=14. Its exact values on the patch are
```
w(x)=1;   w(A₀)=w(B₀)=w(y)=w(z)=−1;
w(p)=w(A₁)=w(B₁)=w(r)=0.
```
In particular w cannot be one of the 99 original station fields. Two **disjoint** negative edges are compulsory: A₀–z and B₀–y. Their near endpoints A₀,B₀ are neighbors of x, and their other endpoints not.

## No shifted Fano can pay

The [physical inventory](https://github.com/mxym/math/commit/fc837b07ca5922ebd80070b1415256c9a86db73e) separates the other 123s into the 7B shifted Fano fields and S ordinary units. A shifted field w=f+d_t has f=+1_P−1_Q, t∈Q. Its only +1 points x are the three P nonneighbors of t. Its negative points are the six Q other than t and the ten exterior neighbors of t (those not in P). Inside this negative set the only three edges are the three mate pairs at t having two exterior ends. In fact the six Q form a coclique, and each has both its common neighbors with t already on P, so sees none of those exterior ends. The graph at t consists of seven disjoint mate pairs, four pairs with a P end and three without one.

The required near endpoints A₀,B₀ would therefore both lie in N(t). Their two common neighbors are precisely p and x. Since t∈Q and x∈P, one must have t=p. But the mate of A₀ at p is A₁; since A₀ lies on a two-exterior-end negative edge, this mate would have w=-1, not 0. This rules out every shifted candidate, even when B=2.

## Counting genuine preimages, and the even input inventory

For an ordinary unit w=1_P−1_Q with |P|=6, |Q|=17, write e_P,e_Q for the edge counts in these sets and m for their cross edges. The charge equation Aw=−4w−2 gives m=36+2e_P=34+2e_Q, hence e_Q=e_P+1. Each point of P sees 6+deg_P negatives. Counting common negatives for pairs of Q is one option; more directly count common positives of pairs of negatives or use common negatives of positive pairs:
```
sum_{q∈Q} binom(2+deg_Q(q),2)
 ≥ 17+4e_Q,
sum_{q∈Q} binom(|N(q)∩P|,2)
 ≤ 2 binom(6,2)−e_P = 30−e_P .
```
The displayed bound gives e_P≤1 because binom(2+d,2)=1+2d+binom(d,2), so 17+4(e_P+1)≤30−e_P gives e_P≤1 (integer). Thus a mixed-corner receipt must have e_P=1 and e_Q=2, and the two negative edges already exhibited are its **entire** negative-edge list. Choose which vertex on each negative edge is the near endpoint, at most 2² possibilities. These two endpoints are nonadjacent, and their two common neighbors in any realization are respectively x (w=+1) and p (w=0). So the ordered roles, the two axes through p, and their four far corners are forced. No multiplicity from naming an axis or its two ends remains in H. This gives H≤4S₁.

If the unique positive edge of w is ab, put w′=d_a+d_b−w. This is again a genuine charge-one cost-23 field: the station pair has cost 36 and (d_a+d_b)·w=18. Its values at a,b are both +1. An original field has no +1, and a shifted Fano has an independent +1 set (and its +2 center is nonadjacent to it), so w′ is another ordinary unit with the same unique positive edge. This is an involution. A point adjacent to a but not b gives an odd value of d_a+d_b, ruling out 2w=d_a+d_b. Consequently S₁ is even, proving the asserted bound. In the minimal no-Fano inventories (M,S)=(0,1),(1,0); in the minimal one-Fano inventories they are (2,1),(3,0). This is why the zero bound holds for all four.

Run `python3 -I verify.py` for the elementary local checks.
