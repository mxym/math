# A fixed neutral switch and fixed positive pair have at most one physical double-root collision at every radius 13 through 17

Zhang, Yongxian

Fix **one unoriented physical signed-unit neutral switch line** and **one unordered positive pair** P={p,q}. For every radius r=13,14,15,16,17 there is at most one unordered pair of true 337 fields with this difference, these positives, and both actual root slots in common. Although the two fields of a given pair must agree on both stars, the four zero neighbors at either root may be *different from one hypothetical source pair to the next*. No rank, marking-absence, or prescribed zero-intersection assumption is made.

## A common secondary difference

Orient the fixed switch once, as delta=1_U−1_V, |U|=|V|=r. Write b for the member which is -1 on U and 0 on V; its partner is b+delta. Any other instance has this same orientation. The common P is independent and misses both shores and their neighbors. If b1,b2 were two different first members, their difference would vanish on U,V and P, and everywhere else would only switch 0 and -1. Write 2k=||b1−b2||². The nonzero neutral minimum 14 gives k>=7. Equivalently 2k sites have different negative status outside these fixed sets.

Let m=e(U)=e(V), and put s2=sum of squared internal degrees on the two shores. An individual shore vertex sees four plus its internal degree on the opposite shore. For each y outside U,V,P, put h=|N(y) intersect U|=|N(y) intersect V|, a=|N(y) intersect P|, and t=1_{b1(y)=-1}+1_{b2(y)=-1}. Thus t=0,1,2 and exactly 2k sites have t=1.
The counts at a=0,1,2 are 71−2r,24,2. Over this common exterior the exact moments are
```
sum t=2(35-r),          sum h=10r-4m,
sum h(h-1)=2r(r-7)-14m-s2,
sum ah=4r,              sum th=4r-4m,              sum at=40.
```
For the second height moment, all vertices together supply 2r(r-1)-2m ordered common-neighbor incidences on U. The two shores already supply sum_{U} d(d-1) and sum_{V}(4+d)(3+d); the roots are blind. For sum ah count from each root to U in two walks via A²=12I−A+2J. For sum th, in each directed source each negative member of U has no positive neighbor and precisely two negative neighbors. Internal shore neighbors account for 2m of its combined incidences, the rest hit common negatives in the exterior. Finally each true positive root sees exactly ten negatives in each directed source. These identities also hold if independence of the eligible four neighbor sets is not tested.

## One consecutive-integer inequality

Write u=h-2a. The following physical integer inequality avoids any floating-point optimization:
```
 (u-2)(u-3)+t(4u-2)-4*1[t=1]
       = (u+2t-2)(u+2t-3) >= 0 .
```
Indeed 1[t=1]=t(2−t) for these three possible multiplicities. On summing the left side with the displayed moments one obtains
```
8k <= 2r²-62r+530-14m-s2 .
```
For example the coefficient of each a-class from 4a²+10a+6 is 6,20,42. At r=13,14,15,16,17 the bounds even after dropping all internal-edge penalties are respectively k<=31/4,27/4,25/4,25/4,27/4. Hence r=14,...,17 cannot have a second instance. At r13 the only possibility is a secondary Fano switch k=7 (and m=0).

## Why even the Fano secondary is impossible

The parallel secondary edges b1 to b2 and b1+delta to b2+delta have the same oriented Fano line and positive pair P. By [the actual same-positive midpoint, exchange seven](2026-12-20-conway-337-common-pair-midpoint/README.md), the very same oriented Hoffman endpoint gives two physical 121 fields f=b1+1_C and f+delta=b1+delta+1_C. Both are signed units with five positives, sixteen negatives, and positive entries at p,q. Because delta vanishes on both root stars, f and f+delta agree on N[p] union N[q].

Each positive root of a 121 has at least six negative neighbors, by its eigen-equation. Two root neighborhoods share at most two vertices, so >=10 of the sixteen negative sites are fixed. The two original positives are also fixed, leaving <=3 possibly new positives in f+delta. Across U, each +1 delta change must either remove a negative of f (<=6 movable negatives) or create a positive of f+delta (<=3). Thus r<=9, contradicting r=13. The same argument rules out the Fano-parallel configuration for any r>=10. This proves uniqueness without assigning a separate inventory to the same secondary edge.

## Physical stock

Let k0(delta) count exterior vertices completely blind to both shores. A true unmarked switch line of the specified radius contributes at most as many physical pairs as there are nonadjacent two-subsets of its blind sites, at most binom(k0,2). In particular radius thirteen uses an actual signed-unit 026 switch (not every point on the unrestricted norm-26 shell). On a face without genuine 026, these pairs are impossible. A uniform refinement at r13 is k0<=15 if m=0 and <=8 if m=1; m>=2 is impossible for any such source. Thus there are at most 105 or 28 pairs per **unoriented** usable 026 line in those two cases (so <=105 N026/2 if N026 counts orientations). This gives an all-i bound, including i=0, without counting nonnative charge-one cost45.

For completeness derive the blind count for any usable line. The double midpoint w of [3dec5e69](https://github.com/mxym/math/commit/3dec5e69d7f0cdfd880ca20d0338efe9f2ed4745) has charge r−8, cost 2r²−29r+112−14m. Its positive mass is at most (r−10)²−7m by comparison with its signed sum. Let H0 be all blind sites, g the number of nonroot blind zeros of b, and d the number of incidences between P and the other H0 sites. On blind nonroots w=b+1+a, so g+d is their positive mass and does not exceed that global allowance. The integer vector y=b+1_{U union H0}-d_p-d_q has coordinate sum r+k0−11, both root entries -1, and squared norm 31−r−k0+2(g+d) by direct scalar products (each of the two station columns has dot 13+3 minus its blind-neighbor count with b+1_{U union H0}). Consequently k0<=19−r+g+d. At r13 this gives k0<=15−7m and positive mass already forces m<=1. Higher radii can retain the actual blind count and the vertex-pair (not rooted-quartet) charge. This is a supply for double pairs, not an upper bound on all short edges or a rank exclusion.
