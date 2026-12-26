# A signed vertex-deficit price for every independent-positive-shore native 123

Zhang, Yongxian

Let Y be any genuine native 123 with independent positive shore, orthogonal to every genuine 016. Its positive shore P has 6 vertices, its negative shore M has 17 and contains precisely one edge. All conclusions below are single-field physical inequalities. In particular they apply simultaneously to all native 123s in the [fourth no-125 layers N≥5](https://github.com/mxym/math/commit/d8af5c47af2f08891b078eee1e92353bba8c3058); they do not require N=8, a Gram catalogue, or any particular residue rank beyond the hypotheses for Y.

Let d_v be the number of 016s through v, s_v=70−d_v, and ε_uv=20−R_uv on graph edges, where R counts the 016s using the edge. Each vertex v has 4s_v missing transversal triples and each tip u of its star occurs in exactly 3ε_uv of them. The [paired-tip theorem](https://github.com/mxym/math/commit/d8af5c47af2f08891b078eee1e92353bba8c3058) gives ε_uv≤min(s_u,s_v).

**Pointwise.** For any p∈P the six negative neighbors A=N(p)∩M have
`
25+s_p ≤ Σ_{q∈A} ε_pq ≤ (8s_p+20)/3.
`
The [positive separating-pair bound](https://github.com/mxym/math/commit/33799450bb79b3851eca01927eeab94570181bce) gives the left side. On the right, sum |T∩A| over missing triples T. Each contributes at most two, except at most twenty triples entirely contained in A. Thus s_p≥11 (and ≥12 if A contains the unique negative edge since then at most sixteen all-A triples are transversal). Any transversal triple wholly in A is missing: an occupying 016 through p would have three Y-negative tips, which the [orthogonal rooted-triple theorem](https://github.com/mxym/math/commit/4a56ac8b02b5f9f1fdd35f99ec3739f554288d67) forbids. A positive p except possibly the unique common neighbor (cap) of the two adjacent ends of Y's sole negative edge has all six A tips independent: each q∈A then belongs to ten missing triples wholly inside A, so ε_pq≥4. Every q∈M has at least two distinct positive neighbors, and at most one positive vertex anywhere is exceptional. Consequently some positive neighbor p of q has ε_pq≥4, giving **s_q≥4 for every q∈M**.

**Weighted sum.** Let q∈M, let δ_q be the degree within its negative matching and set A'=N(q)∩P. It consists of exactly 2+δ_q positive tips. For any missing triple T its intersection number h=|T∩A'| is at most 1+binomial(h,2). Every pair of distinct A' tips extends to at most ten transversal triples: the two tips are nonmates and the third lies in any of five remaining matched pairs. Hence
`
3 Σ_{p∈A'} ε_pq ≤ 4s_q + 10 binomial(2+δ_q,2) = 4s_q+10+20δ_q .
`
When we sum over all negative roots, Σδ_q=2. Summing the opposite lower bound over six positive roots pays at least 150+Σ_P s. Combining gives the actual signed price
`
4 Σ_{q∈M} s_q − 3 Σ_{p∈P} s_p ≥ 240.
`
There is also a simpler complement: on q's two positive neighbors one may spend at most s_q each, and on the optional third at most 20. Thus 2Σ_M s−Σ_P s≥110. In particular Σ_P s≥66 and Σ_M s≥110 (integrality applied to (240+3×66)/4). The counts are deficits at actual vertices, and the same vertex appearing on several fields is not automatically charged several times against an unmarked inventory.