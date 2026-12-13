# Two wide members cannot total 108 on a full 20-cut

Author: Zhang, Yongxian.

Let a 117-cap in PG(6,3) have two hyperplanes of widths h and h′ whose common four-space contains twenty selected points. Then **h+h′≤107**. No assumption on nine-point solids elsewhere is used. This assertion does not cover smaller intersections.

## Common chart and projection

Assume h+h′≥108. Each is at least 52 (the maximum local width is 56), hence is contained in a Hill 56-cap by [Barát, Edel, Hill and Storme, §2.2 and Theorem 3.8](https://combinatorialpress.com/article/jcmcc/Volume%20049/vol-049-paper%202.pdf#page=9). In particular each has internal solid bound eight. As in mxym/math 14a30cede291bdf2dcfcb09add56c846210115fe, the first Hill chart at this **intact** common twenty-set is Delta or Gamma. By the local intact commoncut lemma at add49445486c2b428dcb3683525174fd72d747e7 the second bank belongs to a signed translate of the same affine parent A. Absorb its translation and sign into the second transverse generator.

Write the four banks on e,f,e+f,e−f as A minus R, A minus S, C, Z, respectively, where A⊂V=F₃⁵ has size 36. Put b=|R|+|S|=112−h−h′≤4 and M=R∩S. Let Ω be the forty signed common directions, X=Z outside Ω and Y=C outside −A. The projection center (0,e−f) is external by overlap of the two leading banks. Projection (v,i,j)↦(v,i+j) gives

    |X|+|Y|=5+L≥15,

where L is the total shortfall from two points on the 56 reference fibers. Indeed an off-reference image exists and lies on ten secants of the Hill cap with disjoint endpoint pairs. Their lifted planes each contain at most four points, including at least one off-reference lift, so each pair of reference fibers loses at least one point. This is the same count as in §2 of 14a30ced, here with all twenty directions present.

## Small incidence counts

For x outside Ω and nonzero, let d(x) count ordered representations x=a−a′ from A. For y outside −A let p(y) count **unordered** representations y=a+a′; none is diagonal. The following are ordinary counts of pairs in a 36-set. Entries give value:multiplicity.

| Chart | d on 202 labels | p on 207 labels |
|---|---|---|
| Delta | 4:10, 5:52, 6:40, 7:80, 8:20 | 1:40, 2:20, 3:80, 4:40, 5:16, 6:10, 10:1 |
| Gamma | 0:2, 6:180, 9:20 | 2:135, 5:72 |

For a direct check use the standard chart construction of geometry.py in 14a30ced. These counts also follow from the single-label column histograms there, halving the ordered sum counts. No cap search is needed. With chart, add, sc, Counter, combinations and product as in that file:

    V = set(product(range(3), repeat=5))
    for j in (0,8):
        D,A = chart(j)
        O = set(D) | {sc(2,x) for x in D}
        d = Counter(add(a,c,-1) for a in A for c in A)
        p = Counter(add(a,c) for a,c in combinations(A,2))
        print(Counter(d[x] for x in V-O if any(x)))
        print(Counter(p[y] for y in V-{sc(2,a) for a in A}))

Each x∈X requires all matching edges a−a′=x to be hit by the missing rows R or columns S, so d(x)≤b. Each y∈Y needs both ordered edges for every unordered pair hit. Equivalently every pair touches M or has **both** its labels in R or **both** in S.

## Gamma

Here |X|≤2. If M is empty every y uses some pair from the two deletion sides, so |Y|≤6. If M has one point, at most one of a given y's disjoint pairs touches it. Some pair must lie on a single deletion side outside M, leaving at most one y. If M has two points u,v, both sides equal M. Each y needs two different pairs, one at each point. Then y−u and y−v belong to A; their difference is v−u, which is nonzero and outside Ω by the Hill cap property. Thus there are at most d(v−u)≤9 choices of y. Always |X|+|Y|<15.

## Delta

The chart at normal 000001 consists of twenty sparse labels supported on one edge of the five-cycle 14,43,32,25,51, with arbitrary nonzero entries on that edge, and sixteen full-support labels of product +1. This follows by normalizing the sixth Hill coordinate to one. Cycle rotations and even sign changes are transitive separately on these two sets. They preserve A and hence all pair incidences below.

For any x∈X one must have d(x)=b=4. Each deleted row and column must occur at a matching endpoint. If M is nonempty this puts a common label u at both a row and a column, forcing u and u±x all in A, impossible. If M is empty, there are 40 row incidences over the ten possible x, and likewise 40 column incidences. For each count, the incidences per sparse and full label satisfy 20a+16c=40, so (a,c)=(2,0). Hence |X|≤2 by fixing any deleted vertex (and X is empty if b<4).

The forty one-pair sums have 80 label incidences. Thus 20a+16c=80, and every label lies in at most five such pairs. The twenty two-pair sums also have 80 incidences, but **every label lies in at most four**: here (a,c)=(4,0), not (0,5). In fact 11000 has precisely two unordered pairs, both sparse, by cancelling opposite fifth entries along edges 15 and 25. These are the only ways: the nonadjacent vertices 1 and 2 have just that common neighbor, mixed supports leave at least three nonzero entries, and two full-support labels differ in evenly many positions, so their sum has odd support.

For M empty, |Y|≤6 as above. If M has one point, at most five single-pair sums can use that point. Any remaining sum requires a same-side pair avoiding M; at most one such pair is available. If M has two points, single-pair sums contribute at most ten labels, and every multiple-pair sum must have exactly two pairs, meeting the two distinct common points separately. Fixing one common point therefore bounds these sums by four. Thus in this last case |Y|≤14 and X is empty. Again the projection inequality is impossible.
