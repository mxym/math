# Any 26 original-native Hoffman sets span at least 20 real dimensions

Zhang, Yongxian

We work at station rank 38, with no marker restrictions. We improve the [27-label real rank bound](../2026-12-31-native-span-24-27-31/) to **any 26 selected labels**, without assuming these are the full family.

### A small length obstruction

There is no binary linear code of length 25, dimension six and minimum weight at least twelve. Here is a direct proof.

Write g(k,d)=Σ_{i=0}^{k−1} ceil(d/2^i) for the binary Griesmer length bound. Its elementary proof projects off a minimum-weight word: two lifts of any nonzero image have weights summing to twice the image weight plus the minimum weight, so the new minimum is at least half the old, rounded up. The kernel consists just of zero and the chosen word.

The generator would have no zero column since g(6,12)=25. There are also no repeated columns: setting their common bit to zero and deleting both positions would give a dimension-five code of length 23, whereas g(5,12)=24. For any weight w<24 project off that word. Again the kernel has dimension one since two nonzero words supported there and differing by the chosen word would have weights summing to w<24. Thus
~~~
 25−w ≥ g(5,12−floor(w/2)).
~~~
This leaves only weights 12 and 16 below 24. Over all 63 nonzero words the first two weight sums are 32·25=800 and 16·25·26=10,400: each coordinate is balanced and distinct nonzero column pairs are independent. For e=w−12 the sums of e and e² are 44 and 272. Hence Σ e(e−4)=96. The allowed e are 0,4,12,13, contributing respectively 0,0,96,117. There is exactly one word of weight 24, and none of weight 25. But the single coordinate outside that word must be used. A word using it and its translate by the 24-word have weights summing to 26; each weight is 12 or 16. Impossible.

### Consequences for a low-rank selection

Assume the 26 selected labels have centered real rank at most 19. A binary six-word is impossible by the [projection bound at 24 labels containing it](../2026-12-31-native-six-excludes-eight/). Reducing 9χ−2 modulo two gives binary kernel dimension at least seven. The only nonzero weight below twelve still allowed is eight. There are at most two eight-words, exactly as in the [three-octad dimension argument](../2026-12-31-native-span-24-27-31/): three force a connected bipartite union on 18 or 19 labels, leaving at most two classes in residual dimension at most one, hence at most 19+4=23 labels.

If a single coordinate meets all eight-words (including the case of none), shorten at that coordinate: impose zero there and delete it. The result has dimension at least six, length 25 and minimum weight at least twelve. This contradicts the obstruction above. Thus there must be two **disjoint** octads. The [disjoint-pair theorem](../2026-12-31-native-disjoint-exhaust-16/) and [no-mixture theorem](../2026-12-31-native-octads-no-mixture/) force both to be complete bipartite.

### A three-dimensional residual bound

Use the projection calculation of the disjoint-pair theorem. The sixteen core labels are independent and the scaled centered Gram is 18I−J/2+(9/2)ssᵀ for their coherent signs s. The remaining labels have only four possible product rows, according as their singleton signatures choose one hand on each octad. Two classes have squared projection norm 92/5, so each contains at most one label: the residual squared norm is 22−92/5, but the mutual residual product of distinct labels in that class would be at most 4−92/5, below its negative.

Each of the other two classes has projection norm squared four; the product of the two projections is −16/5. Within a class the residuals have squared norm 18 and products 0 or −9, so their Gram after division by nine is 2I−A for a simple graph. They live in dimension at most three.

A class with at least four labels contains four whose residual Gram is singular. On four vertices a simple graph with 2I−A positive semidefinite and singular must contain a triangle or a four-cycle. Indeed a forest has largest eigenvalue at most √3 on four vertices (the only trees on four vertices are the path and the star). The vectors on a triangle sum to zero since every pair gives −9. In the absence of triangles the four-cycle has no chord and its four vectors likewise sum to zero. But a label of the opposite class would have residual product either −9/5 or 36/5 with each vector of this zero sum. Three or four such numbers cannot sum to zero. Consequently if both classes occur each has at most three members.

If only one class occurs it has at most four members. In each connected component the largest eigenvalue is simple, so each singular component of 2I−A has nullity one and at least three vertices. Thus a class of size n has rank at least n−floor(n/3), larger than three for n≥5. The two classes together therefore have at most six members in all cases. Adding the two singleton classes gives at most 16+2+6=24 labels, a contradiction.

Run `python3 -IB verify.py` for the finite distance, moment and projection arithmetic. This is a lower bound on centered real rank, not an exclusion of station rank 38.
