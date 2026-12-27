# A fivefold tip forces at least eight original collisions on sixteen sources and ten on seventeen

Zhang, Yongxian

In rank 38 without true 026 or 125, suppose m clean 016s through a physical graph edge also have a fivefold tip in the twelve-tip triple representation, as defined in the [fixed-edge theorem](https://github.com/mxym/math/commit/0363107955d9ab4b3e88c1ce638bfdd7a7d5d174). Such a tip is automatic at m=17, but **not** at m=16. There are at least eight equal original residue pairs for m=16, and at least ten for m=17. These counts concern physical source pairs, not an eigenvector coordinate called z. Equal-residue clean pairs share just this one graph edge, as in the [earlier eight-tax theorem](https://github.com/mxym/math/commit/f4effc84709f5fd491428f7763291b58f8d7b0a5).

Reuse that theorem's five basis sources with distinct triples {q,x_i,y_i}, the 225 exhaustive maximal residue groups, and the restored group sizes 7,8,9,10,14. All further triples avoid q; their only other possible labels are the mate of q and the ten disjoint private labels x_i,y_i. For a residue v write T(v) for the set of basis indices where the scalar product is four. Its extra triples avoid all private labels except those at T(v).

Take any subset B of residue types in one group whose pairwise products are all **not four**. This includes repeated sources of a single type (the norm is two). Their extra triples are mutually disjoint, so, if n_v counts occurrences *in addition to* the five anchors, necessarily
```
sum_(v in B) n_v <= floor((1+2 | union_(v in B) T(v)|)/3).
```
For all maximal groups of total size at most ten the verifier constructs all such subsets and enumerates all nonnegative integer multiplicities with sum n_v=m-5, minimizing sum_v C(n_v+b_v,2), where b_v is one for the five anchor types, zero otherwise. Branches are omitted only if an upper capacity is exceeded, if even the sum of remaining individual upper capacities is too small, or if the running nonnegative cost has already reached the best found. These are necessary inequalities only; minimizing them cannot overstate the mandatory physical cost.

| number of ambient residue types |7|8|9|10|
|---|---:|---:|---:|---:|
| min cost in these relaxations, m=16 |13|8|11|9|
| min cost in these relaxations, m=17 |15|10|13|11|

## The ten large groups

Each size-fourteen group has the same structure verified in the [earlier certificate](https://github.com/mxym/math/commit/f4effc84709f5fd491428f7763291b58f8d7b0a5): one central anchor s is non-four to every nonanchor, one exceptional nonanchor B is non-four to all other nonanchors, and the other eight nonanchor types are divided into four pairs, one pair for each noncentral anchor i, non-four to one another and i. All nonanchor triples avoid the two private central tips. Count by c, the total number of extra triples of central-anchor type or exceptional type B. These c triples are disjoint from each other and from all other nonanchor triples, and avoid the two original central tips. Thus 0<=c<=3. For c=1,2,3 the remaining nonanchor triples lie on only 6,3,0 eligible labels, giving at most 4,1,0 triples respectively (on six points each vertex occurs no more than twice). If m=17 this leaves at least 11,13,13 physical sources of just the four noncentral **anchor residues**. Balancing multiplicities in four buckets gives costs at least 10,15,15. At m=16 at least 10,12,12 such sources remain, costing at least 8,12,12.

If c=0 the single central anchor accounts for one source. The remaining sources divide into four classes, each consisting of a noncentral anchor residue and its two associated types. Triples inside a class are pairwise disjoint, so a class of size four partitions all twelve labels. In each full class the anchor triple avoids both central tips; the other triples must cover them separately as their pair is already in the central anchor. Both covering triples must be of the noncentral anchor's own residue (the other two types avoid both tips). Thus each full class spends at least C(3,2)=3 collisions. For m=16 there are at least three full classes, and for m=17 all four are full. This completes the tax proof. It makes no assertion about whether the numerical minima are attainable by a full graph.

Run `node verify.js` to regenerate the finite residues, maximal group list, and nonnegative integer prices from the two possible saturated bases.