# A common-extension two-row fiber contains at most six 337s

Zhang, Yongxian

On the last no121 rank-38 support {016,020,125,127,226,337}, fix one maximal extension H, a closed-star seed (p,O), and the complete far-label projection on two chosen O parent seats. Consider only the true337s in that seed and fixed projection which are eligible in H. The old second positive roots may differ. There are at most six such fields. If the far label having the two selected parents is nonnegative, there are at most four. No sum of this cap over different maximal extensions is asserted.

The physical projection and counting source is the [three-row projection and two-row counting note](2026-12-21-337-three-zero-seat-projection.md) on the same project. Write c for the common projection's number of fixed far negatives, either 11 (the internal parent label is negative) or 12 (not negative). For m fields in a two-row fiber with angle sum Q, the following bound does not use eligibility:
```
             Q ≥ (11+c) C(m,2)+L_m−m,
             (L_3,L_4,L_5,L_6)=(3,11,19,32).
```
Indeed, with a_v the multiplicity of far second root v and n_e the number of negative markings on an unretained label e, Q=(11+c)C(m,2)+Σ_v C(a_v,2)+Σ_e C(n_e,2)−Σ_v a_v n_v. At a root label v, C(n_v,2)−a_v n_v≥−C(a_v+1,2), canceling its repeated-positive bonus and leaving −a_v. The two remaining O rows have ten unretained sites each and a single shared site; each needs at least four negatives per field and contains no second positive root. If the shared site occurs negatively x times, their pair-overlap sum on their union is at least C(x,2)+2B(9,4m−x), where B(n,s) is the minimum sum of C(n_i,2) at total s over n integer entries (take the entries as equal as possible). Minimizing over x=0,...,m gives the displayed numbers, and all overlooked non-root overlaps are nonnegative. In particular any equal-angle-23 clique has size at most three.

## Residual classes and allowed products

For the anisotropic binary quotient H⊥/H (as in the [maximal marked lattice](https://github.com/mxym/math/blob/main/research/conway-99/maximal-marked-lattice/README.md)), the centered 337 evaluation vector has squared norm 26≡5, and centered pair products are q−11 modulo seven. Choose an orthogonal basis of two vectors of norm five: the norm on a complementary line can be rescaled to five since an anisotropic binary form over F_7 has square determinant. In that basis the eight norm-five vectors have coordinates, in cyclic order,
```
 (1,0), (2,2), (0,1), (-2,2), (-1,0), (-2,-2), (0,-1), (2,-2).
```
Their dot products by cyclic step 0,1,2,3,4 (up to reversal) are 5,3,0,4,2 respectively.

The two agreeing O rows require at least eleven additional common far negatives and ten common near negatives, so every physical pair product is at least 20 (use the common positive p and at most two directed cross-negative terms). As usual q=24 is forbidden by raw026→026 or 121, q=25 by 024, q=28 by 018; q≥31 is below the short neutral minimum. The same-star angle30 is forbidden on these absences. Angle29 cannot occur here: in its [common-star unit016 midpoint](2026-12-21-337-q29-rooted-midpoint.md) g of charge one and norm31, agreeing two O rows would give two nonadjacent positive doubles, which on subtraction of both stations yields charge −1 norm17 below21. Accordingly the products are:
```
  step 0: 23     step 1: 21     step 2: none     step 3: 22     step 4: 20 or 27.
```
At q20 the two-row lower bound is attained only with c=11, distinct second positives mutually negative, and no common negative outside the fixed rows and old closed star. Indeed q=11+c+ρ+I−σ, with ρ≥0 the number of negative overlaps outside the retained projection and beyond the old star, I=1 for repeated second root, and σ≤2 the directed cross-negative count. In particular q20 is a nonunit reciprocal-double event and is unavailable at c=12.

## Counting classes and the larger fibers

Any residual class has size at most three by the q23 clique bound. If two classes are at step 1, they can only occur once each: a subfamily of two of one and one of the other would have Q=23+2·21=65, below the lower bound 3(11+c)+L_3−3≥66. If two classes are at step 3, their total size is at most three: a four-set meeting both classes has at least three q22 cross angles and hence Q≤6·23−3=135, below 6(11+c)+L_4−4≥139. For c=12 step 3 permits only one of each (apply the three-field bound).

Step 2 is absent. Thus each of the two cyclic parities can support at most two different classes, and if two they are antipodal. If there are four classes, then each has a step-1 counterpart in the other parity, so all are singletons. This four-class choice cannot occur at c=12: its six angles sum to at most 2·27+2·21+2·22=140, below the four-field lower bound 145. If there are three classes, the single class of one parity forms a step-1 pair with one class of the other parity and a step-3 pair with the other; the corresponding size bounds give at most four fields (at most three if c=12). If there are two classes, only an antipodal pair can yield more than four, with size at most three on either side.

For an antipodal pair of classes, the cross graph of edges of angle 27 has no four-cycle. With two fields on each side and all four cross angles27, the signed sum of the two pairs would have neutral squared norm 4·37+4·23−8·27=24, forbidden. Thus when c=12 (q20 unavailable) at most one class can have more than one field, proving size at most four there.

When c=11, a size-six fiber must have three fields per antipodal class. If h is the number of q27 cross edges and l the number of q20 cross edges, the angle sum is 23 C(m,2)+7h−3ab with class sizes a,b. The lower bound at m=6 forces h≥6. A four-cycle-free bipartite graph on 3+3 has at most six edges, and at equality is a six-cycle (a degree-three vertex would leave at most one edge at each of the other two vertices on its side). Thus all size-six fibers have q27 cross-edges making a six-cycle and q20 cross-edges making its complementary perfect matching. Similarly a size-five fiber must have sizes 3+2, at least four q27 edges by the same angle bound, and at most four by the absence of a four-cycle. These are necessary angle patterns only; no construction or exclusion of those remaining patterns is claimed.

