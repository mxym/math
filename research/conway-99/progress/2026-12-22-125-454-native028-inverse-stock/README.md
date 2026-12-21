# Charging repeated two-edge 125 images to genuine 028 lines

Zhang, Yongxian

In the terminal rank-38 setting let m be the number of actual charge-one unit 125 fields with two positive edges; let W be the number of distinct images w=−1−D_P+2a in the [companion four-preimage theorem](../2026-12-22-125-two-edge-454-four/README.md). They are a subset of the **whole-graph, nonnative** 454 histogram with two positives, three negative doubles, and forty negative singles. Let k_w be the multiplicity of w, I the number of directed true native 028 fields, R_u the sum of positive-shore edge counts over precisely those directed unit fields, and N_e the number of **unoriented** such lines with e positive-shore edges (the two shores have equal e). Thus 2∑N_e=I and 2∑eN_e=R_u.

We prove the following bound on the number of unordered inverse pairs:

    C := ∑_w binom(k_w,2) ≤ 13N_2 + 6N_3 + 8N_4 + 4N_5 ≤ 12I − 2R_u.
Consequently W≥m−C and 3W≥2m−C; either right-hand side uses the **upper** bound for C, not an asserted value of C. Together with W≥m/4 from the companion result these price distinct observed outputs. They do not upper-bound the 454 histogram itself or yet exclude a graph. All shape and counting arguments below apply for any genuine source of the stated form. It is the terminal residue framework that identifies their neutral differences as members of the indicated native inventory.

## 1. A signed physical octad for a fixed 028

From the four-preimage proof, two different hits of the same w give physical four-sets X,Y; they are induced 2K2 each, anticomplete, and X∪Y is a binary octad (any outside vertex sees zero or two). Their oriented difference is f=(D_X−D_Y)/2=a_X−a_Y, true native 028. Orient each actual 028 line arbitrarily and choose X on its positive side. This charges a given unordered inverse pair exactly once. Partition the 91 remaining sites as H (one touch on each), E_X (two X only), E_Y (two Y only), O (zero); the sizes are 32,10,10,39. The shores of f are X∪E_Y and Y∪E_X, and both unions are anticomplete across their displayed two pieces. The edge counts on the two shores of any genuine neutral field agree by summing its −4 eigen-equation on each shore.

A true 028 shore has at most five edges, without any missing-shell assumption. If its 14 positives have e edges, v=1+D_(f+)−3f has charge five and norm 141−14e≥55. At e=6 it would have defect 57−55=2 yet at least two positive coordinates: every isolated positive of f is +1 for v, and 14 vertices with six edges have at least two isolated vertices. Larger e already violates the floor.

Different octads for a fixed oriented f cannot reuse a positive marked edge A. Indeed, if X=A∪B write g=D_A−f. Its positive set is exactly A∪Y∪{cap(B)}: on E_X the value 1−d_A is positive only at the single double-B contact, on H it is −d_A, on O it vanishes and on E_Y it is negative. The positive graph is 3K2 and its isolated B-cap, which misses the six other octad points by binary equality. The two positive edges other than A recover Y. Then D_B=2f−D_A+D_Y determines B uniquely from its positive entries. Thus f supports at most floor(e/2) signed octads. This rederives the one-edge uniqueness independently, without assuming there are already exactly four shore edges.

## 2. Thirteen global slots per octad

For a fixed X,Y, the X-side source always has the form a_X=1_X+1_S−1_(E_X)−1_K, with S⊂O a three-set and K⊂H an eight-set; these last two conclusions are proved in the companion four-preimage theorem. Each s∈S misses X and is an old isolated positive. Writing h=|N(s)∩H|, the four X roots give eight two-step witnesses, so h+2d_(E_X)(s)=8, while the negative neighbor count gives d_K(s)+d_(E_X)(s)=6. Hence d_K(s)=2+h/2≤h, in particular h≥4.

Suppose two inverse pairs with this octad use a common s. Their K-sets must meet in at least 2(2+h/2)−h=4 points among its H-neighbors. The two X-side fields differ only on S△S′ and K△K′, so their unit neutral difference then has norm at most 2((3−1)+(8−4))=12. A nonzero neutral unit field with r points on each shore requires at least four opposite neighbors per support point, giving 6r≤2 binom(r,2), hence r≥7. The two fields therefore coincide, and f recovers both endpoints. Distinct pairs on this octad use **disjoint** three-sets in O, a capacity of 13. No assumption that the sources have the same original residue is needed.

## 3. The edge-sensitive capacity

Put u=e−2=e(E_X)=e(E_Y). For x∈E_X, under a_X it is negative and sees two marked X positives. The station equation gives

    d_S(x) = d_(E_X)(x) + d_K(x).
The total d_S against E_X per source is ∑_{s∈S}(6−d_K(s))≤6 by h(s)≥4, since d_K(s)≥4 for each s. If u=3, the six internal E_X incidences already exhaust that capacity: all d_K(s)=4, h(s)=4, d_(E_X)(s)=2, and K is anticomplete to E_X. In particular each s sees exactly two nonisolated points of E_X. The same holds with X,Y interchanged.

For use in both high-edge cases set B to the p nonisolated points of E_X. Every e0∈E_X has six neighbors in O and d_(E_Y)(e0)=2+d_(E_X)(e0). For completeness, with Q=X∪Y, the double-touch layer E_X∪H∪E_Y has degree six inside itself: summing the length-two walk equation at e0 over Q gives 14=2+2d_double(e0). Summing over X gives 6=2+2d_(E_X)(e0)+d_H(e0), which proves both formulas. Thus B emits 2p edges to X and 2p+2u edges to E_Y. Write L(n,t) for the least ∑binom(d_i,2) over n bins totaling t (balanced allocation).

The p(p−1)−u common-neighbor witnesses for pairs in B must already pay at least L(4,2p) from X, L(10,2p+2u) from E_Y, and ∑_{x∈B}binom(d_B(x),2)≥2u−p from B itself. These three stores are disjoint from the O sites used by the source triples.

* u=0: the capacity is at most 13 per octad.
* u=1: choose an internal-edge endpoint in E_X. Every source must furnish a distinct S-neighbor there; it has only six O-neighbors. Capacity at most 6. More generally an endpoint of internal degree two anywhere in E_X or E_Y would already cap the number at 3.
* u=2: each source gives at least four S-to-B incidences on its three sites, hence at least one B-pair witness in O. If p=4, its remaining budget is at most 12−2−4−2=4; if p=3 (a P3), at most 6−2−2−0−1=1. Capacity at most 4 per octad, or 1 if there is such a P3 on either shore.
* u=3: each source gives three B-pair witnesses in its own O-triple. For p=6 the budget is 30−3−12−8=7, bounding the source count by 2. For p=5 only 20−3−8−6−1=2 remain; for p≤4 it is smaller. Thus no source is possible unless E_X and E_Y are both matchings of size three: the entire two f-shores are then both 5K2 plus isolates. Even in that case the capacity per octad is at most 2.

Multiplying by the floor(e/2) octads per line gives the six upper weights (0,0,13,6,8,4). They lie below 4+4(5−e). This gives the displayed inventory formula. Available coarse flag ceilings for the whole 454 triple-double histogram are not yet tight enough to turn it into a bound on G337; a high-edge inventory by itself is not a claim that a particular 028 line is actually used.

Optional: in any individual extension the octad/028 may be used only where the 125 sources are genuine members. Do not sum extension-wise collision upper bounds as though these were distinct original collisions.

