# Eleven positive pins support at most three genuine 026 fields, at every rank and with every palette

Zhang, Yongxian

Suppose four distinct genuine neutral signed-unit fields of cost 26, oriented as written, are positive on eleven vertices Q. The [four-source theorem](https://github.com/mxym/math/commit/17c1372ed784791ae2007c3000cd93e55678d15c) shows that Q is independent, that no two of the four fields have opposite signs at a station, and that the private positive pairs E_i=P_i∖Q are mutually disjoint. Write N_i for the thirteen negatives of field y_i, and r_ij=26−y_i·y_j for the half-squared distance. The only possible arrays, in lexicographic pair order, are
```
8 9  9  9  9 10
8 9  9  9 11  8
8 9  9 10 10  8
8 9 10 10  9  8 .
```
The same theorem supplies an actual independent 22-set H disjoint from Q, with
```
−1_H=1+(3I−A)1_Q−Σ_i y_i .
```
Every point off H sees four points in H. Put t(x)=|Γ(x)∩Q| and a_i=|E_i∩H|. At each private positive, the displayed identity gives t(x)=1_H(x). Each source has an incident r=8 or 9 edge: the associated ordinary 016 or genuine 018 has independent shores, so the two private positives in E_i are nonadjacent. Since Q too is independent, the number of edges inside P_i is precisely a_i, and neutrality implies the same edge count in N_i. Taking the inner product with y_i gives
```
|N_i∩H|=a_i+ρ_i−27,        ρ_i=Σ_{j≠i} r_ij .
```
Here (3I−A)y_i=7y_i and |Q|=11.

**One ordinary difference.** Fix r_ij=8 and put f=y_i−y_j, W=N_i∩N_j (seven sites), E=E_i∪E_j, and b=the number of edges from E_i to E_j. On either shore of f there are eight points, four opposite-shore neighbors at each point and no same-shore edges. Outside its support the numbers of neighbors on each shore agree; call this common height h. There are exactly eight height-two sites and no higher ones. Every support site sees exactly two of these eight, and for each height-two site its two positive neighbors have exactly one common negative neighbor inside the support. These are facts of the [signed 016 geometry](../2026-12-24-016-eight-high-one-edge-physical.md).

On the support of f, (y_i+y_j)/2 is 1/2 at E and −1/2 elsewhere; outside it is 1_Q−1_W. Its minus-four eigen-equation gives for every support point x
```
d_Q(x)−d_W(x)=4−d_E(x)−4[x∈E],       Σ_Q h−Σ_W h=16 .
```
The second equality sums the first over sixteen support sites and divides by two. On E_j this gives Σ_(E_j)d_W=a_j+b. In N_i∖W the six sites form one independent subset of the negative shore of f (the other two negative-shore stations are E_j). Thus
```
a_i=e(W)+Σ_W h−(a_j+b),        Σ_W h=a_i+a_j+b−e(W).
```
In particular e(W)≤min(a_i,a_j).

Let k be the number of height-two sites in Q. If k=8, every private positive sees at least two Q-points, contrary to t≤1. If k=7, each of the four private positives must be adjacent to the one omitted height-two site and has t=1, so all four belong to H and form its full footprint on the ordinary support. But its two positive neighbors together see seven of the eight negative-shore points (each sees four and they have precisely one in common). Its two distinct negative neighbors cannot both avoid these seven; the footprint is not independent. Thus k≤6. Now
```
16+Σ_W h=Σ_Q h ≤11+k≤17,         max(a_i,a_j)+b≤1 .
```

Put t_H=|H∩supp f|. Counting from the positive shore of f to H, subtracting the four neighbors of each negative support point in H, gives Σ_(H∖supp f) h=32−4t_H. The sets Q and H∖supp f are disjoint, together have 33−t_H sites, and can use only the same eight height-two exceptions to the height-one bound. Hence 16+Σ_W h+32−4t_H≤33−t_H+8, or 3t_H≥7+Σ_W h. In particular t_H≥3. Meanwhile
```
t_H=2(a_i+a_j)+ρ_i+ρ_j−54−2|W∩H|.
```
The first array has ρ_i+ρ_j=52 on its ordinary edge, an immediate contradiction to a_i,a_j≤1. Each remaining array has two disjoint ordinary edges 01 and 23; both have ρ_i+ρ_j=54. Hence for each such pair a_i=a_j=1, b=0, W∩H is empty, Σ_W h=1, and e(W)=1. The unique edge inside W is the only edge in each of N_i,N_j.

**A common-negative budget.** In each W exactly one site z has height one and the other six have height zero. At each private positive x the midpoint equation, with b=0, gives d_W(x)=d_Q(x)=1_H(x). Hence z sees the one H-private positive of each of the two sources, and the six other sites see none of their private positives. Write m(x)=|{i:x∈N_i}| on W. The 22-set identity here gives t(x)=1+m(x), since W misses H and no field is positive there. In each of the two 026s the vertex x is negative, so it sees 4+d_(N_i)(x) positive neighbors. Equivalently,
```
 t(x)+[x=z]=4+[x is an endpoint of the unique W edge].
```
If z is isolated in W then precisely two W-points have m=4, four have m=3, and z has m=2. If z is an endpoint then precisely one W-point has m=4 and six have m=3. The number n of m=4 vertices is the size of the common intersection of *all four* negative shores and is therefore the same in both W_01 and W_23. In each W, n is 1 or 2 and exactly 8−2n vertices have m=3.

There are four cross intersections |N_i∩N_j| with i∈{0,1}, j∈{2,3}. An all-four point contributes four. The 8−2n triple points from either ordinary pair contribute two apiece, and the two groups of triple points are disjoint. The total must be at least 4n+4(8−2n)=32−4n≥24. But each cross intersection has size 15−r_ij (the common positives are exactly Q; no sign opposition). The four cross distances sum to 54−16=38, yielding the exact total 4·15−38=22. This contradiction excludes all fourfold hosts.

Consequently in **every rank and palette**, the multiplicity caps at 0,1,2,3,4 edges of Q are 3,2,2,1,1. The [eleven-pin deletion ledger](https://github.com/mxym/math/commit/0a3471175f49747a46943fdaf467eabe4cae6115) therefore gives its formerly no-018-only packing bound **52T+37E/3−3W_total/2** in all palettes, including the rank-38 entrance containing both 018 and 026. Here T counts unoriented true 026 axes, E is their total one-shore edge count and W_total counts induced path components on both shores. This theorem does not decide existence of the graph.

Run `python3 -IBu verify.py`. The checker verifies the four source arrays, all allowed discrete local profiles of an ordinary edge, the height-two footprint obstruction, the two exact triple inventories and the contradiction. No graph solver or floating-point computations are used.
