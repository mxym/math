# All nonunit neutral 030s, and reconstruction from an unmarked independent 13-set

Zhang, Yongxian

On any SRG(99,14,1,2), write G030 for the signed raw neutral norm-30 population, A for genuine positive-charge-one norm-25 fields, E for their total positive edges, and D for physical unoriented 016s. Then the **unoriented signed-unit neutral 030 population** is exactly
```
G030/2 − 7A + E − 32D.
```
More importantly, for a neutral 030 with just one double oriented +2 and all 13 positive points independent, **the unmarked independent set determines the entire field, including which point is doubled.** Each genuine 125 Y with no positive edge (the A0 population) supplies at least 4−j(Y)+2h(Y) ≥ 1 distinct such physical 13-sets, where h is its number of negative three-site paths and j its total positive-capped negative edges. The injections are simultaneous over all sources. No rank, nativity, or palette absence is used. This gives a physical supply requirement, not an upper bound small enough to exclude a branch.

## Exact decomposition of the nonunit shell

Let d_i=(3I−A_graph)e_i, of norm 23 and product 7v_i+2c with an integral field v of charge c. A neutral 030 has no absolute triple: subtracting the station in its sign would give a charge-one field up to sign with cost at most 11. Charge one has sum −11; cost 11 would mean eleven negative singles only, violating the charged equation at a negative site (the neighbor sum must equal +2). Orient a nonunit neutral v so v_p=2. Then Y=d_p−v is raw positive-charge 125 with Y_p=1. This change of variables is reversible.

If Y is signed-unit, its positive graph is a matching. Then v has its sole +2 at p; aside from p, its only possible double is −2 at the positive mate of p, if any. Indeed v_i=−[i~p]−Y_i away from p. Hence the unique-double population is exactly 7A−2E unoriented, and opposite adjacent doubles contribute E more: the two orientations of each such line give the two positive-pivot records, with inverse as above.

By the [complete nongenuine 125 classification](../2026-12-27-016-angular-conservation/), all remaining Y have the form d_x+F with F an oriented physical 016, F_x=−1. Its positive singles p are precisely the four +1 sites of F not adjacent to x. Consequently v=d_p−d_x−F has opposite doubles at the nonadjacent p,x, with no others: another +2 would require a negative F site adjacent to x on its own independent shore, and a negative double another positive F site adjacent to p on its own shore. Both doubled coordinates recover p,x and then F; sign reversal interchanges them and reverses F. Thus there are 2·8·4/2=32 such unoriented axes per physical 016. The three types are disjoint, and orienting any neutral double positive exhausts all nonunits.

## How every A0 pays into the independent 13-set inventory

For an isolated positive p of a genuine 125, the positive support of v=d_p−Y consists of p and the twelve negatives of Y missing p: p sees exactly six negatives. These twelve miss p. They are independent precisely if p sees an endpoint of every negative edge. For A0 there are three negative edges, in isolated edges or whole three-site paths. For each path edge exactly one of the seven positives misses both ends: its endpoints have four and three positive neighbors with a common positive cap. For an isolated edge the two endpoints each see three positives; one positive misses both if the cap is zero, two if it is positive. Thus the total number of (positive, missed negative edge) incidences is
```
2h + 2(j−2h) + (3−j) = 3+j−2h .
```
At least 4−j+2h positives therefore cover all three edges. Here j≤3. These edge and cap properties are [proved for every true 125](https://github.com/mxym/math/commit/5776ab696ed958620e134879661f6183705f09d6). A field v with a unique double recovers p and Y; the remaining step is to forget even p and v.

## No unmarked independent 13-set can pay twice

Suppose the positive support is the independent set S of size 13. Write the 030 field as
```
v = 1_S + e_p − 1_N,    p∈S,  N outside S, |N|=14.
```
The sizes follow from its norm and charge. **Reconstruction** means that two such pairs (p,N) on the same S must agree. Put h(z)=|N_graph(z)∩S|. The double p has exactly eight neighbors in N and each of the twelve other positives has four; this uses Av=−4v and independence. Each z∈N satisfies h(z)=4+deg_N(z)−[z~p]. Summing incidences gives ∑_N h=56, ∑_N deg_N=8; in particular N spans exactly four edges. Over all 86 sites outside S there are 182 incidences and 156 pair witnesses, since any two S points are nonadjacent and have two common neighbors. The 13 sites of S themselves see none.

**Overlap lower bound.** Suppose there is a second pair (p′,N′), denote I=N∩N′, m=|I|, H=∑_I h, and let X denote the symmetric difference of the two negative sets in this paragraph. For either N or N′,
```
∑_N binom(h,2)=84 + (1/2)∑_N(h−4)².
```
Outside S∪N∪N′ there are 58+m sites with total h equal to 70+H; they consume at least 12+H−m pair witnesses by binom(h,2)≥h−1. Adding the two negative banks, subtracting the overlap and using the global total 156 gives
```
24 ≤ ∑_I [binom(h,2)−h+1−(h−4)²] − (1/2)∑_X(h−4)².
```
The exclusive squared-deviation sum is ≥∑_X(4−h)=2∑_I(h−4), since the total deviation on each 14-set is zero. Thus 24 ≤ ∑_I [(-h²+11h−22)/2] ≤ 4m. For integer h the summand attains four only at five and six. Therefore m≥6 and, if m=6, every common negative has h=5 or 6.

**The neutral difference.** Subtract the two displayed expressions for v. All S coordinates are 1 in both fields except for their doubled roots; both negative sets lie *outside* S. Thus the difference is signed-unit even if the doubled sites differ: they then contribute +1 and −1, never a double. For distinct fields write its shores A,B of size k, orienting so p∈A,p′∈B if p≠p′. If p=p′, k=14−m≤8; otherwise k=15−m≤9. Both shores have the same internal edge count e (compare the cross degrees). At a shore site the opposite-shore degree is four plus its same-shore degree. At an exterior site the two shore heights agree, denoted t. Counting pair witnesses on A gives the exact nonnegative budget
```
∑_exterior binom(t,2) = k(k−7)−9e−∑_{z∈A∪B} binom(deg_same(z),2).
```
Indeed the graph provides k(k−1)−e pair witnesses on all sites for pairs from A. Subtract the same-shore contribution on A and the binom(4+deg_same,2) contribution on B, using ∑_B deg_same=2e. Hence k≥7. For k=7,8 we have e=0 and exterior budget 0,8 respectively.

If p=p′, then A=N′ outside N, entirely negative in the second field. The sum of the h-values over A is at least 4k−t(p), by its degree formula on N′. But the same sum counts edges from A to S and is ≤13+k(k−7), since all S are exterior and t≤1+binom(t,2). The individual t(p) is at most 1 for k=7 and 4 for k=8 by the pair budget. For both k the lower bound strictly exceeds the upper bound.

If p≠p′ and k∈{7,8}, put T=A\\{p}=N′\\N. The two roots are physically nonadjacent because they belong to S; p′ sees exactly four members of T. Summing h over T gives at least 4(k−1)−4. Conversely this is the total from A to S, since p sees no member of S. It is ≤4+11+k(k−7): p contributes no same-shore adjacency into A, p′ contributes four, and the other eleven are exterior. The lower bounds 20,24 strictly exceed 15,23 respectively.

Finally k=9 implies distinct roots and m=6. Write s=deg_B(p′). The budget above implies e≤2, and if e=2 every same-shore degree is at most one, since the exterior budget and the sum of same-degree binomials must both be zero. In any case s≤1. The double p′ sees eight negatives of N′ in its own 030. Of these, precisely 4+s are in A\\{p}, since p′ does not see p and its cross degree is 4+s. It therefore sees at least three members of I. On each of the six members of I, h≥5, so deg_N′≥1+[z~p′]. These six vertices alone would use at least nine of the eight total internal degree incidences in N′, impossible. All difference sizes are now excluded, proving unmarked reconstruction.

**Further constraints on an A0 witness.** For its doubled p, the fourteen graph-neighbors are eight negatives and six zeros. If r is the number of matched pairs within the six zeros, the eight negatives have 1+r matched pairs. The other six negative singles are exactly the other six Y positives and independent. Hence its four negative edges partition as 1+r inside the eight, 3−r between the groups, and zero inside the six. Also every site outside the entire signed support missing all S has no negative neighbor, by the neutral equation. These are necessary physical constraints, not the assertion that an arbitrary independent 13-set is attainable.

Reproduce the finite arithmetic with `python -I verify.py`. All unbounded coverage steps and multiplicity arguments are given above.