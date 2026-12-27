# Two common native positive edges cannot double-charge a clean square in the fourth branch

Zhang, Yongxian

A genuine 125 means an integral signed-unit charge-one field of norm 25 on a hypothetical SRG(99,14,1,2). Call it tight if it uses exactly two signed square keys with positive diagonal and two negative gates, at least one of them clean (it has no negative neighbor). A positive 2K2 consists of two nonintersecting native positive edges with no other edge on their four vertices. We prove:

1. **All ranks:** a tight f and any distinct genuine 125 g sharing its positive 2K2 cannot have disjoint private wing packets unless g is non-tight. In that exception the genuine difference 022 has exactly two internal edges on each shore, and the graph core and g satisfy the explicit equalities below. In particular no two tight sources on the same positive 2K2 have difference of squared length 22. No common signed key or absent marker is assumed here.
2. Without genuine 018 or 230, every fixed physical positive 2K2 has at most **two** distinct tight 125 fields. Two force a genuine 016 difference and a genuine 228 output. Thus if 228 is also absent the cap is **one**. The two fields, when possible, share no clean signed key. In fact at a common key, absence of 018 suffices for the no-two-common-edges conclusion (230 can be present).
3. For a physical signed key Q and its two positive vertices, mark a pair of its distinct tight sources once per shared native positive edge at those vertices. Without 018 each pair receives **at most one** such mark: separate positive-edge stars cannot charge the same physical source pair twice at Q. For a fixed oriented true 020 and Q, two common native edges are impossible at any rank, even without any marker exclusion.

### The 308 source boards and the all-rank distance-22 obstruction

Use the [published complete tight-board theorem](https://github.com/mxym/math/commit/a1d999945f4bd822344d43b48acd5a5604e5e785) and the [physical 2K2 geometry](https://github.com/mxym/math/commit/9b0462e7581820ace4af6793f62310bcecb054bd). The elementary part of that geometry applies at every rank. Write S for the four matched positives, X for the ten sites with two S-neighbors, L for the 32 sites outside S with one S-neighbor, and Z for the remaining 53. Every field f on S has three extra positives O_f in Z and an eight-site private negative packet T_f in L; all X are negative. Each wing L_s has eight vertices and f selects two in each. Two distinct such fields have disjoint O sets, by the five-positive uniqueness theorem for a shared positive 2K2 plus a further common positive. Put e=e(X), b_f=e(O_f,X). Each o in O_f obeys d_L(o)=8−2d_X(o), and has 6−d_X(o) neighbors in T_f, since it is an isolated positive. Also b_f=5+e−e(T_f)≤min(6,5+e), as in the earlier physical proof.

For **tight** f the stronger b_f=4 and e(T_f)=1+e hold. The two clean positive diagonals partition S, with both gates clean on each. The dependency-free checker regenerates the 371 tight boards, restricts to the 308 with two positive edges, and directly computes these invariants from their 25-site adjacency matrices. Counts by (e, sorted d_X on O_f) are (0,022):46, (0,112):64, (1,022):76, (1,112):94, (2,022):12, (2,112):16. No switch between source and axis norms is involved.

Let u=|T_f∩T_g|. The signed-unit difference has norm 22−2u, while the signed-unit W=(3I−A)1_S−f−g has charge two, norm 22+2u. In the u=0 case W is the negative indicator of the 22-set I=(L outside (T_f∪T_g)) ∪ O_f ∪ O_g. Its support is independent, directly from (A+4I)W=−4·1. In particular o in O_f has no neighbors among unused wings, so **all** its d_L(o)−d_(T_f)(o)=2−d_X(o) other wing neighbors lie in T_g. Consequently e(O_f,T_g)=6−b_f, exactly, even if g is not tight. The positive shore of f−g is O_f∪T_g, and its induced edge count is
```
e022 = e(T_g)+6−b_f = 11+e−b_f−b_g .
```
A true neutral signed-unit 022 (eleven sites on each shore) has at most two edges on each shore. Indeed let E be their common internal edge count, R the sum of squared internal degrees over both shores, and h the common number of neighbors in each shore at an exterior vertex. The neutral eigen-equation says an internal degree d entails d+4 opposite neighbors. The pair identity of the graph gives Σh=110−4E and Σh(h−1)=88−14E−R on the 77 exterior vertices. Hence
```
0≤Σ(h−1)(h−2)=22−6E−R≤22−10E .
```
If f is tight then b_f=4 forces b_g≥5+e, hence e≤1, b_g=5+e, e(T_g)=0 and e022=2. In particular g cannot itself be tight. Also, by the old separated-triple inequality 16+2e≤Σ b_f, three pairwise u=0 fields on a 2K2 cannot include even a single tight source (the other two each contribute at most min(6,5+e)).

### Actual inventory and no duplicate marks

In the old 2K2 comparison, u≤4 by the minimum neutral norm, u=1 would produce a globally impossible genuine 224, u=2 yields genuine 018 and u=4 genuine 230. Thus when 018 and 230 are absent two distinct tight fields on S must have u=3: their difference is genuine 016 and W genuine 228. Three tight fields on S would give two different 016 axes with product (16+16−16)/2=8 after orienting away from one field, contrary to the [all-rank 016 angle-eight exclusion](../2026-12-25-all-rank-no-matched-cube-triple/). This proves the stated graph-wide capacity on S. If both fields are tight at a common key, genuine 016 and Fano differences are independently forbidden by the [common-key 016](https://github.com/mxym/math/commit/17d9655534add7f00e7b24200d2fb79ddb455484) and [common-key Fano](https://github.com/mxym/math/commit/a1d999945f4bd822344d43b48acd5a5604e5e785) theorems. Hence with only 018 absent no pair on the same physical key can share two positive edges. And for a fixed genuine 020 difference, two native edges would require u=1, already impossible at any rank. These statements concern tight true sources, not all 125 fields or the entire graph-existence question.

Reproduce: `node verify.js` (Node standard library only).