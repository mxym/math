# A physical 121 inventory for the nonunit six-use 26 bin

Zhang, Yongxian

Consider the [remaining squared-26 case](https://github.com/mxym/math/commit/485ca7ca021dc690adbd14b1a7e1bf2269e87a2a) for genuine 125 pairs Y,V sharing four positives S and six equal isolated-negative stars R. This is rank and palette free. The true-020,022,024 difference bins are not counted here. If g is the positive-charge true-121 population, there are at most **36g physical pairs** in this bin. A stronger per-axis formula below can be used in place of the worst-case constant 36. This upper bound is not a global contradiction.

### Actual axis and its core

Write F=Y−V. Its sole positive and negative doubles i,j are adjacent. The three A--B edges are i-j, j-a and i-b, where A={i,a,p}, B={j,b,q}; the remaining ordinary positive points p,q have no A--B neighbor. In each field respectively i or j is an isolated negative. A and B are individually independent and miss all of S. These assertions follow from the saturation of the three private-positive neighborhoods: the unique three-edge degree-at-most-two board with one degree-two vertex on each side is that three-edge path plus isolates.

H=d_i−F, H'=d_j+F are charge-one fields of norm 21. In H, i,j are positive. H has no coordinate outside 0,±1: equivalently one may invoke the genuine 121 minimum-shell classification. For a direct check at any negative double, adding d_v would give charge two of norm 20, below its sum floor 22; a positive double cannot occur by direct inspection of d_i−F (the sole negative double j neighbors i). Likewise for H'. A true 121 has five positives, sixteen negatives, independent negative shore and exactly one positive edge, so in both H and H' this positive edge is i-j. For reference, its negative independence also follows by counting Y-positive contacts for a true 121: for a positive edge the other three positives have to remain within the short shore; equivalently use the established [true-121 core](https://github.com/mxym/math/commit/57b3f59bddea51f8540ac75eaba5f98ce3822828). The cited structural fact, not just the norm, is used here.

No I-shore neighbor touches i, nor any J-shore neighbor j, since the doubles are isolated negatives in the other source. Every positive single of F is therefore H-negative, so the entire weighted I shore is independent. Likewise J. On either shore distinguish the six singles adjacent to the opposite double (I1 or J1), and the three singles not adjacent to it (I0 or J0). Indeed each double has weighted opposite degree eight, of which its opposite double consumes two. The points i,j are not counted as singles. H has as its positives precisely i,j and the three J0 points; H' has i,j and I0.

An I1 point sees its opposite double j, so has two ordinary J neighbors. Of these at most one can be in J1, since this vertex and i already share j. An I0 point has four ordinary J neighbors; at most two can be in J1 by the same common-neighbor bound with i. The total minimum number of contacts with J0 is therefore 6·1+3·2=12, exactly its 3·4 available contacts. Equality throughout, and symmetric counting, give:
```
I1--J1: a perfect matching of six labelled edges l;
I1--J0: six to three, degrees 1/2;     J1--I0: likewise;
I0--J0: 3-by-3 complement of a matching.
```
Label I0,J0 by 0,1,2 so equal labels are nonneighbors, and write u_l for the unique J0 neighbor of I1_l, v_l for the unique I0 neighbor of J1_l.

The distinguished p∈I0 immediately fixes q∈J0 as its equal-label partner. Write a=I1_l,b=J1_k with l!=k. Both l and k must avoid the p label in **both** their u and v coordinates. For example u_l!=p since a misses q. The two A points a,p must have an exterior common negative: each of the four unpaid common negatives K sees A but misses i, and their incidences with a,p total 3+2=5. Consequently a,p have at most one common core vertex. Their common J0 point u_l already uses this slot; J1_l may not neighbor p, i.e. v_l!=p. Reversal treats k. If t_p counts labels with u_l=v_l=p, the number of eligible labels for that p is 2+t_p (remove the two u and two v matches from six). Thus the whole number of candidate cuts per fixed oriented physical axis is at most
```
sum_{p=0}^2 (2+t_p)(1+t_p) <= 36.
```
The worst combinatorial value presumes all six labels have u=v, not that this is a real axis.

### Fixed cut: all common negatives and at most one realization

In the 26 case there are four K points. They miss i,j, just as R does, and every one touches a or p and b or q. Using independent shores and the neutral row, a has three K neighbors and p has two (six negative neighbors required, less its other core negatives); similarly b has three and q two. Hence there is one forced physical point z_A with two neighbors in {a,p}, namely their unique exterior common neighbor; similarly z_B for b,q. All other K sites have precisely one neighbor in each ordinary pair.

If z_A=z_B, the three remaining K points must occupy the three (A,B) cells (a,b),(a,q),(p,b), one each. Each of those nonadjacent pairs already has the forced common neighbor, hence at most one other. If z_A!=z_B, put r=the A neighbor of z_B, c=the B neighbor of z_A. The remaining two sites occupy a 2×2 matrix of cells with capacities 2−[row=r]−[column=c], margins (2,1) minus one at the row r and similarly for the column c. The physical K-set counts are at most 1,2,2,1 for (r,c)=(a,b),(a,q),(p,b),(p,q). If there are two choices all three other K sites agree; the variable fourth site is a common neighbor of exactly the same named pair, either (p,b) or (a,q). These are bounds whether or not both candidates occur.

For this weighted F, each exterior site has equal height h into either shore, with the double weighted two. There are 79 exterior sites with sum h=110, sum h²=190: G²=12I−G+2J, shore mass 11 with square sum 13, independent shores, and subtraction of the core gives these numbers. Therefore
```
w+sum_{h>=3} binom(h−1,2)=9
```
for w blind sites. R⊂W and all K see private positives, so R consists of exactly the six common blind negatives. At each blind site the 14 neighbors have total height 22. Thus 22<=2(14−deg_W)+9−w, and deg_W<=4 since w>=6. Any blind common positive needs at least six negative neighbors, hence sees at least two points of K. With all but at most one K fixed, no shared positive of one candidate can become a blind negative of another, and no K site (which touches the private positives) can become a shared positive. Therefore the neutral difference Q between the A-positive source of two distinct completions is signed-unit. Put t=|S outside S'|<=4, d=|R outside R'|<=3, and c=|K outside K'|<=1. Its norm is 2(t+d+c)<=16. Moreover i,j are adjacent blind sites for Q: they see none of the varying S,R,K. This rules out 014, as a [physical Fano's blind set is independent](https://github.com/mxym/math/commit/5f7b2739de2be6fb02cd50c6b195b894c07077da). By the neutral minimum, only 016 with (t,d,c)=(4,3,1) remains. In particular all four S change, R∩R' has three different points, and the variable K choices are exactly those specified above.

In a physical [016 deck](https://github.com/mxym/math/commit/80fd6797d19270676a11b4aef7adac916893458f) there are eight high sites H2, and every blind site w0 has deg_H2(w0)=2+deg_W(w0). Each of the three common R sees two sites of S (all traded) and no changed negatives: the old F is blind there and both fields' R are isolated. Thus it is a **high site of Q** and is nonadjacent to i,j (it is blind to the original F). If the variable K cell is (p,b), then a is also blind to Q and adjacent to j; if it is (a,q), then b is blind and adjacent to i. Consequently deg_W(i)+deg_W(j)>=3 in Q. Together i,j require at least seven high-neighbor incidences, and as adjacent sites have at most one neighbor in common, these require at least six *distinct* high sites. Only five of the eight are available. Contradiction. This proves that every physical cut has at most one entire field pair, including both variable-K options.

Finally H,H' have different positive sets (J0 vs I0) and invert from a chosen endpoint on their unique edge: F=d_i−H or its sign reversal. There are 2g such marked 121 choices and each unsigned axis consumes two of them, independently of how many cuts it supports, hence at most g axes. This proves 36g.

The standard-library checker reproduces the 90 endpoint-multiset permutations, all 26 cut shapes up to relabeling and reversal, and every residual cell count. The proof does not promote those necessary shapes to real host diagrams.

Run `python3 -IB verify.py` to reproduce the finite cut and cell counts.
