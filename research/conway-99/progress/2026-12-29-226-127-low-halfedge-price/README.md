# Opposite one-cap 226 sources use genuine low-to-low 127 halfedges

**Zhang, Yongxian.** At rank at most 38, let A_i denote genuine 127s with i positive edges, A their total and E their positive-edge count. Write n1 for genuine 226s with exactly one negative common cap and Z0=2(C+M−G226) for all zero-capped isolated positive edges of 127s. Among the unordered opposite-diagonal one-cap 226 source pairs with L=8, whose two receipts have norm 27, let K+ count those with at least one receipt having more than one positive edge. Partition the remaining K0,K1,K2 by the maximum of the two mothers' positive-wing matching counts m (0,1,2). Thus their sum plus K+ is the previous K_8. Then
~~~
75 E + 74 n1 + 37 Z0 + 224 A0 + 112 A1
   + 74 (K+ + K0/12 + K1/8 + K2/4) ≤ 224 A.
~~~
In particular on the equality face 75E+74n1+37Z0=224A there is **no** such L=8 source anywhere. This conclusion does not require M=0. These are rank-38 inequalities; the inverse and the port counts used below are rank-independent.

## Which pair of m values is visible?

Use [the unmarked inverse](https://github.com/mxym/math/commit/b9d98c60a74f388640ec3647957126ebe47fecf0). In the norm-27 receipt Y=D_p−b+d, identify its main positive edge ph by its isolated-negative cap as in that theorem. At p, deleting h and the ph cap leaves six physical matched pairs. Exactly five are the pairs of V_p, on which Y=−1−b and b has five negative and five zero entries. The remaining pair is z with the pz leaf, with Y values (0,−1). Thus the six pairs contain exactly m(b) pairs of two negative Y-values, m(b) pairs of two zero Y-values and 6−2m(b) mixed pairs. Indeed among five pairs with five negatives the number of double negatives equals that of double zeros; interchanging zero and negative does not affect that number. At h the other five pairs are V_h with Y=d and the sixth is q with the qh leaf, of values (−1,0), giving m(d),m(d),6−2m(d). Interchanging Y and its companion D_p+D_h−Y interchanges each wing's zero and negative values, preserving these two numbers. Hence even without an ordered edge one can recover the unordered pair of mother m values and its maximum from the receipt alone.

For fixed Y on edge ph, admissible q and z must lie at the two ends of one of the 12 matched cross ports between its exclusive wings. Each must lie in a mixed wing pair, by the actual signs just computed. At a wing of parameter m there are precisely 12−4m sites in mixed wing pairs; each site lies on precisely one cross port. This gives at most 12−4 max(m(b),m(d)) possible ports, not twice that: a cross port carries a negative and a zero, determining which endpoint is q. Each fixed port gives at most one source (L=8<11). This reasoning applies also to the two receipts viewed as an unordered pair: either member is fixed and, if a receipt has two positive edges, the stronger unmarked inverse makes the source globally unique.

## The 817-potential must not spend either halfedge twice

In the genuine 127 reflection graph a vertex is an actual 127 field; an undirected edge joins genuine partners along a marked isolated positive edge. Distinct reflecting directions out of a field give distinct neighbors, since their endpoint pair is recovered from their two station vectors' sum. There are no loops. Every 226 source counted here selects the edge between its two genuine receipts Y,Y' (their sum is D_p+D_h). Let J count the **distinct** undirected reflection edges selected by one or more sources, not source occurrences. Both endpoints have positive-edge count at most two; if they have two, their positive graph is a matching. The classification above is constant on each selected edge and gives
~~~
J ≥ K+ + K0/12 + K1/8 + K2/4.
~~~
Each of these edges consumes two genuine low-field halfedges. They are distinct from all Z0 zero-cap marks (their ph cap is negative), and from the P3 marks that cannot genuinely reflect. In the [palette-free three-edge theorem](https://github.com/mxym/math/commit/61786d5a66fbe0741e604c83651b4caa85b49177), the rank-38 potential proves A3≤37R, with R the number of nonregular three-edge fields; each nonregular three-edge field needs at least one genuine neighbor of lower edge count. Hence R is at most the number of low-to-three halfedges. Of the A1+2(A2−n1)−Z0 genuine lower-field halfedges, at least 2J instead connect a low field to another low field, so
~~~
 A3 ≤ 37[A1+2(A2−n1)−Z0−2J].
~~~
Using E=A1+2A2+3A3 and A3=E−2A+2A0+A1 proves the displayed result. This is not a second deduction of n1 from an already reduced pool: the P3 terms and the low-to-low halfedges are disjoint. More generally, any independent verified bank of different low-to-low reflection edges could use the same inequality in place of J, but overlapping banks cannot be added.

Original rank-38 units: A=344U127, E=693·344(a774−a3808)+2G226−2·8316·344a2633, C=8316·344a2857, M=693·172a3808−C, n1=2G226−C−2n0. Dropping nonnegative A0,A1 and using the conservative weight 1/12 yields the direct row 37K_8≤6(224A−75E−74n1−37Z0). It is a joint weighted source bound, not by itself a closure of a marker support.

Run `python3 -IB verify.py` for all 252 five-on-ten signs, both wing orders and exhaustive finite checks of the inventory identities and rational weights.
