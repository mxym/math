# Native-difference supports in two and three dimensions: 28 and 30 sites

Zhang, Yongxian

In every SRG(99,14,1,2), two or three independent real −4 fields whose span contains some native difference d_i−d_j must occupy at least 28 or 30 sites, respectively. In particular the 26 actual sites of the native difference and **any one additional site** carry no other independent −4 mode. This fills the low-dimensional end of [the all-rank station-difference table](https://github.com/mxym/math/commit/0b8776526dbc2dcd99cb02db0c7647b98f14d489). No modular or symmetry hypothesis is used.

## Two dimensions: purely real, no enumeration

Put ε=A_ij. The 26 base sites consist of i,j and two arms P,Q of twelve exclusive neighbors each. Each arm induces a matching. Each p∈P has at most 2−ε neighbors in Q: they are common neighbors with j, and when ε=1 the anchor i already counts. Thus the adjacency T induced by P∪Q has maximum degree at most three; spectrum in [−3,3]. Set M=4I+T, a positive definite matrix.

Allow exactly one further site y, padding smaller supports if needed. It sees either both or neither anchor, put a∈{0,1} accordingly. Its incidence b to the 24 arm sites has at most four ones: if a=0 use at most two common neighbors with each anchor, and if a=1 each anchor's matched link supplies at most one arm neighbor. Suppose some further real field f exists; subtract a multiple of d_i−d_j to make f_i=f_j=c. Let f_y=u and let x be f on the arms. The eigenrows at the two anchors and the zero sum of f give (6+2ε)c=(1−2a)u. The arm equations are Mx=−c1−ub. If u=0 then c=x=0. Otherwise scale u=1, so |c|≤1/6. The row at y now requires

    4+2ac = bᵀM⁻¹b+c bᵀM⁻¹1.

For −3≤λ≤3 the scalar inequality 1/(4+λ)≤(4−λ)/7 gives M⁻¹⪯(4I−T)/7. Nonnegativity of b and T yields bᵀM⁻¹b≤16/7 and 1ᵀM⁻¹1≤96/7. Cauchy–Schwarz bounds the whole right side by 16/7+sqrt(1536)/42<23/7. The left is ≥11/3. Contradiction.

## Three dimensions: last 29-site moment row is genuinely impossible

Use the exact published double-anchor two-shore/compressed-walk count without changing it, at n=29, k=3. It has 3,733 coarse (e,M) rows, 8,361 center/triangle prefixes, 18,415 joint four-cycle moment rows, 3,321 after the remaining-site wedge, and just one after compatible vertex walks. That row forces the nonadjacent anchors to each have degree 12 in the 29-site set: both common neighbors are outside. There are e=70 edges, M=864 sum of squared degrees, 61 four-cycles, and exactly ten triangles. The three extra sites induce exactly two edges and each has four edges into the arms (none touches a common neighbor of the anchors). These conditions were not yet sufficient in the moment relaxation.

In the 26-site base the arm degrees are four at twenty sites and two at four sites. Indeed in each arm exactly ten are paired within it, see two points across and the one anchor; the two matched to the two external common neighbors instead see only one across and their anchor. Each arm degree therefore starts at d≤4, gains z≤3, and (d+z)²−d²≤11z. The 12 edges from the extra sites add at most 132 to this degree-square total. Their own induced graph is the three-point path and their final degrees are 5,6,5. The anchors retain degree 12. Hence

    M ≤ 2·12² + 20·4² + 4·2² + 132 + 5² + 6² + 5² = 842 < 864.

This eliminates the complete 29-site domain. With the cited table, the lower bound is now 2k+24 for every k=1,…,10 (for k=1 the actual 26 sites give equality). Replay the three-dimensional part with `python3 -I -B verify.py` (standard library).
Independent cold replay PASS: sole 29-site relaxed row M=864, true physical core M≤842, contradiction. The two-dimensional resolvent proof was independently checked.
