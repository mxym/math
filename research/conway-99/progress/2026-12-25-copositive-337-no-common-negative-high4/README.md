# A co-positive radius-eleven switch cannot have a common negative of height four

Zhang, Yongxian

In any SRG(99,14,1,2), let b and b' be genuine 337 fields with the same two positive sites and with eleven negative sites exchanged in each direction. Their difference is a genuine signed-unit neutral 022 line f. If a site y outside its two signed shores has four neighbors in each shore, then **b(y)=b'(y) cannot be -1**. This is rank-free and makes no marking-absence assumption. The high station can still be a common zero or one of the positive roots; the theorem does not exclude the whole 022 line or every radius-eleven exchange. The analogous common-negative case at radius ten is excluded by the shorter cost floor below.

## Why a height-four line here has independent shores

Let f=1_S-1_R, with both shores of size r in {10,11}. Write m=e(S)=e(R); equality follows because each signed site's number of opposite-shore neighbors is four plus its own-shore degree. Write h for the exterior common count of its neighbors in either shore and U for the sum of binomial(d,2) over both shores' own degrees d. Incidences and same-shore two-walks give
```
sum h = 10r-4m,       sum binomial(h,2) = r(r-7)-9m-U.
```
For example the pairs of S sites have 2*binomial(r,2)-m common-neighbor incidences. Those inside the opposite shore consume 6r+8m+sum_R binomial(d,2); those in S consume sum_S binomial(d,2). Consequently
```
sum (h-1)(h-2)/2 = 99-19r+r*r-5m-U.
```
If y has h=4, the six exterior neighbors of y have height sum at most 2r-20: A²1_S at y equals 2r-4, while its four R neighbors already contribute at least 16. Thus for r=11 at least four of the six are blind (six for r=10). The displayed nonnegative sum receives at least 3+4=7 units at radius eleven, or 3+6=9 at radius ten. Its constant is respectively 11 or 9. Both cases force m=0, so the shores really are independent. This also proves the input condition directly if the other short shells are present.

## The near and far signed sites

Orient f so b=-1 on S, zero on R, b'=b+f. Use the [symmetric physical midpoint](../2026-12-20-conway-337-common-pair-midpoint/README.md)
```
c=b-A1_S+3 1_R+1.
```
It vanishes on the two signed shores, thanks to their independence; outside them c=b+1-h. At r=11 its charge is 5 and its square is 81. Here (A+4I)v=-2a1 defines charge a, 1 has charge -9, and d_y=3e_y-1_N(y) has charge 1, square 23 and pairing d_y.v=7v(y)+2a. If y is negative then c(y)=-4. Form
```
z=-1-c-d_y.
```
The square of c+d_y is 81+23+2*(-28+10)=68 at charge 6, so z has charge 3 and square 68+99-132=35. It is a **genuine 335**, with one positive and 34 negative coordinates: the mass is -33 and the defect sum z(z+1) is 2; a sole -2 instead of a +1 would give charge 4 and square 35+23+2*(-14+6)=42 on adding its station, below its minimum mass 44. In particular each negative site has precisely two negative neighbors plus its number of positive neighbors, at most three.

Direct evaluation gives z(y)=0. All eight signed neighbors of y have z=0, and **every far signed site has z=-1**. The row of z at y sums to -6, so each of y's other six neighbors is z-negative.

As b(y)=-1, it has precisely two negative neighbors plus the number of its adjacent positive roots. Its four S neighbors alone are negative. Hence both original positive roots are neighbors of y. Choose either one, p. Because p is outside the f support, its value in z is h(p)-2. We have just proved z(p)=-1, so h(p)=1 and p has two signed neighbors. There is only one common neighbor of adjacent p,y. At least one of the two signed neighbors s of p is consequently far from y.

The nonadjacent s,y have just two common neighbors; one is p, which is not in the f support. Thus at most one of s's four opposite-sign f neighbors can be in N(y). At least three are far signed sites and hence z-negative. The distinct fourth negative neighbor p gives a contradiction at s, itself z-negative. This last step counts actual vertices in the graph, not a modular signature or a seat used several times.

At radius ten the same midpoint has charge 4 and square 60. A common negative with h=4 again has c(y)=-4, making c+d_y a charge-five field of square 60+23+2*(-28+8)=43, below 55. If no true 026 is present, one may also use the [common-cap theorem](../2026-12-20-unit-26-37-transport.md): both common neighbors of the positive pair of a 337 are negative. Consequently, for either radius 10 or 11 no such physical positive pair can be contained in the neighbor set of a height-four station of its difference line. This last consequence is conditional on the common-cap hypothesis; the main exclusion is not.

The short standard-library checker verifies the moments, charges, the two possible exterior height patterns and the integer lower degree at the fatal far signed station. It is an arithmetic replay; the actual-neighbor argument is above.
