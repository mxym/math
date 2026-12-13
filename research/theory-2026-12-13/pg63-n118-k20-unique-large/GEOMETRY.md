# Two large members: projection and matching bounds

Author: Zhang, Yongxian.

Work in a cap of size 118 in PG(6,3). A cut is a projective 4-space, a solid is a projective 3-space, a large member is a hyperplane containing at least 44 points of the cap. In this note K is a cut of size 20. We assume two large members through K. The following earlier results from mxym/math are used only in the indicated scopes.

* A hyperplane of size at least 45 has no nine-point solid (0a927c2e57feb82efcb97355acb1e749f6379f56). A size-44 hyperplane containing K has no nine-point solid (580ddca3c73c111dea0050728bf9a57a287bcc8c). Thus every large member of **this pencil** is internally free of nine-point solids. We do not require this property in arbitrary size-44 hyperplanes or any smaller ones.
* Apply the local argument of PROOF.md at 4cbb48847547dbf5d7c2c840453d5fde27be8f08, §§1–4: the chart transfers on K need only the large members through K to be internally free of nine-point solids. The contradiction for four uses the four signed parents; that for three uses only the three such parents and the remaining bank, which is not classified. Hence exactly two members are large. In particular we have a single chart (Delta or Gamma) on K and the labels of each of those two banks belong to signed translates of the **same** 36-set A in that chart. This uses the intact-cut transfers at add49445486c2b428dcb3683525174fd72d747e7, not any larger-cap quotas.
* In V = F₃⁵ choose projective directions kⱼ for the 20 points and labels Aᵢ for the 36-set. The pair D={kⱼ}, A is extracted from the Hill set as in the earlier papers: use the ten supports 123,124,245,345,135,146,156,236,256,346 with arbitrary nonzero entries and full supports with an even count of ones. Normalize projective representatives to first nonzero component 1. Use normal 000001 or 000111 respectively. In the kernel drop the first pivot coordinate of the normal and normalize to obtain D. Elsewhere first normalize to normal evaluation 1, then drop that coordinate to obtain A. Labels in V are lexicographic, first trit most significant.

Take two transverse basis vectors e,f on the two large rays. If a bank in coordinates e₀ has labels contained in u+σA (σ=±1), scale its representatives by σ and use e=σ(e₀+u); similarly on f. Thus the banks are A minus the rows R along e and A minus the columns S along f. Let b=|R|+|S|. Let C,Z be the remaining label sets along e+f,e−f, respectively. Then

    |C|, |Z| ≤ 23,     |C| + |Z| = 26+b,     |C|, |Z| ≥ 3+b.

In particular b≤20. The difference-ray check at 755c829993ed4fc792414babeb6aa0f1f904a45c actually rules out |Z|=23: its two necessary tests use same-bank differences and zero triples, and a row-column cover of the ordered differences of size at most 20 in total. It requires neither a 10/10 split nor any C restrictions. Thus b≤19. Also 0∉Z by the 36 disjoint diagonal constraints. In either C or Z no two distinct labels differ along D and no three distinct labels sum to zero.

## The projection bound

Write Ω={±kⱼ}, X=Z minus Ω (including the possible extra Gamma centers), Y=C minus (−A). Project from (0,e−f) by (v,s,t) ↦ (v,s+t). The center is not selected. In PG(5,3) the 56 Hill points have multiplicities

    (Aᵢ,1): 2−λᵢ     with λᵢ=[i∈R]+[i∈S]−[−Aᵢ∈C],
    (kⱼ,0): 2−δⱼ     with δⱼ=1−|Z∩{±kⱼ}|.

All deficits are nonnegative since the fibers are lines. The other points are the images of X,Y, counted with multiplicity: an x projects to (x,0), and a y to (−y,1). Thus

    |X|+|Y| = 6+Σλ+Σδ,       |Y| = |C|−b+Σλ ≥ 3+Σλ.

Every quotient line lifts to a projective plane, containing at most four points of a ternary cap. Indeed a five-cap in that plane would use all four lines through each cap point as secants, forcing every exterior point to partition five points into pairs. So if y∈Y and y=Aᵢ+Aⱼ (i≠j), then λᵢ+λⱼ≥1; if y+Aᵢ=±kⱼ, then λᵢ+δⱼ≥1. For distinct y the first kind of edge cannot repeat; a repeat in the second kind would force the two y to differ along D. Each y gives ten disjoint secants, which can also be checked directly.

Given a prefix of Y, add all such edges on 56 vertices, directed **both ways** from a row copy to a column copy. For any matching of size M, summing these inequalities gives M≤2(Σλ+Σδ); on just the 36 affine vertices a matching of size m gives m≤2Σλ. The latter matching also gives m≤b, because each y=Aᵢ+Aⱼ requires deletion of row i or column j. This is true on the same directed bipartite board, not after identifying row i with column i. Thus under the extra hypothesis |X|≤6 the entire final Y must obey, at every prefix,

    m≤19,     |Y| ≥ max(3+ceil(m/2), ceil(M/2)),     |Y|≤23.

In particular M≤46. This argument puts no restrictions on |X| in deriving the two deficit identities; the last numerical bound uses |X|≤6 and is **not** applied to the complementary search.

## Traversal

We order labels by decreasing representation count and then lexicographically. For every affine permutation v↦Lv+t used by the search, the programs verify bijectivity, affineness, and preservation of A and the projective directions D. Its induced action is y↦Ly+2t, x↦Lx, since one can add the same t to each transverse bank. Swapping the two leading banks also gives x↦−x. The transformations are invertible and preserve the hypotheses. No claim that they generate the entire symmetry group is needed.

Choose a lexicographically least image of a purported solution under the group they generate. Its first two and first three sorted labels cannot be beaten by any transformed pair or triple from that solution. Pair ranks test direct images; the triple table records earlier preimages (inverses are allowed). Some tests on later triples can be omitted without affecting soundness. At each prefix the remaining list is filtered for incompatibilities with that prefix and for necessary matching bounds after adjoining a single new label, and only later labels are carried to the next depth. A suffix too short to attain the current lower bound cannot supply a solution. In particular the partial scan stopping when the number retained plus those still untested is insufficient is safe. Graph updates toggle only edges with unique labels in each admissible prefix. Every matching used in a bound is checked edge-by-edge on the current graph, including overflow steps. Matching maximality is unnecessary. Encountering a prefix not refuted at the current minimum required size is an explicit OPEN, not a proof of feasibility.
