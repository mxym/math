# On the seven-family face the two physical 036 inventories do not intersect

Zhang, Yongxian

Let D be the number of true unoriented 016 lines and let P be the sum of binom(m_g,2) over their designated 032 images, with m_g the number of actual parents of g. On the rank-38 seven-family face, the twenty [green 036 lines per 016](https://github.com/mxym/math/commit/56e2de3f7d914fa33ff2618896f8f0e50a29b1a0) and the [036 lines of common 032 parents](https://github.com/mxym/math/commit/f687988a00f9759e645cbae65b32e472bd38586f) are **disjoint physical inventories**. In particular, writing U for the true unoriented signed-unit 036 count,

    U >= 20D + ceil(P/4).

The same price applies within a source residue bin (output residue is minus twice the coherently oriented source residue). On this face the generated 032 graph is a forest of maximum degree three; if T is the number of its nonempty components and N3 the number of its degree-three vertices, P=D−T+N3 and there are D+T designated 032 vertices. Consequently L032+4U >= 82D+N3. The proofs make no assertion that this one price closes the seven-family face or rank 38.

**Set-up.** Assume a signed 036 a has both origins. Orient the green source b and the other sources f,h consistently, so

    a = D0 v − 2b = f+h−g,       D0=3I−A.

Here v takes signs +1,+1,−1,−1 on four independent roots of the green core b and is zero elsewhere. On b's 16-site support, a equals b on the four roots, is zero on four hats (two common neighbors of the positive roots, of negative b sign, and the reverse), and equals −b on the remaining eight. Green b has product −4 with a. The two parents f,h share the designated 032 g. Each agrees with a at every common support site, has product 10 with a, and only shares two sites with the other parent: one positive and one negative, both selected in g. These statements are in the cited parent-pair and [two-parent footprint](https://github.com/mxym/math/commit/524ff9eb401d09047d6a16c640b4b41c0a1e8749) theorems. In particular b is neither f nor h. The same source residue and [absolute-angle-five exclusion](https://github.com/mxym/math/commit/c02386c65cdcf0f55eaad5355dbf1e7095578513) give f·b=h·b=f·h=2.

Among three source pairs, at most one has an opposite-sign coincidence, and that pair has just one such site, by the [one-defect theorem](https://github.com/mxym/math/commit/f72d6fc91b54133873b7d2bd588352c0a70ab405). The pair f,h is always clean. Rename these two so b,f is clean also. The proof below only requires these defect conditions on the three sources and the absence of actual signed-unit 018; it does not treat an arbitrary native norm-18 shell as empty.

**Two actual common roots.** Because D0 acts as 7 on neutral fields, taking f and h against the first formula gives f·v=h·v=2. Thus each uses exactly two of the green roots, with the same signs as b there: no parent opposes a. The clean source f meets b at exactly two sites (f·b=2). These must be precisely those roots.

Let x be f restricted to its eight selected roots at g, so D0 x=g+3f and x agrees with f where nonzero. Since b·g=b·(f+h−a)=8, we have b·x=(8+3·2)/7=2. Both f/b roots are therefore selected in g. At each a=f=g, and a=f+h−g implies h=f there too. These are the only two intersections of f,h, one positive p and one negative n. In particular p,n are among the independent green roots, and all three fields take the same respective signs there.

**Remove the two common roots.** Put s=b+f+h and w=s−D0(e_p−e_n). The real neutral field w belongs to the same field system. We have s²=3·16+6·2=60, D0(e_p−e_n)²=42 since p,n are nonadjacent, and s·D0(e_p−e_n)=7(3−(−3))=42. Thus w²=18. At p and n the new values are zero. At every other site y the correction to s(y) is +1 for seeing p and −1 for seeing n, with both effects canceling when it sees both. Since all three true fields contain p positively and n negatively and each of their same-sign shores is independent, a site adjacent to p has no positive source entry and one adjacent to n has no negative source entry. Therefore there is no new double at any site with |s(y)|≤1.

The only possible site off p,n with |s|>1 is an *additional agreement* of b,h: the pair b,f was clean, and f,h agree only at p,n. If b,h are defective, their product two and exactly one opposite-sign coincidence permit exactly one additional agreement. It is not a green root (h uses exactly p,n there), and is not among the eight sites with a=−b (h never opposes a on its support). It is a hat. A negative hat is adjacent to p and not n, as it sees both positive green roots and belongs to the independent negative b shore; the positive case is reversed. Thus the correction reduces the double there to a single. The opposite-sign coincidence, if there is one, causes no double. This proves that w is an actual **signed-unit 018**, contrary to the face hypothesis.

The inventory statement now follows from global injectivity of the twenty-per-source green family and at most four unordered parent pairs per other 036 on this face; it does not count different decompositions of one physical 036 as different lines. More generally, at any rank, a common receipt with the indicated three-source defect budget forces a true 018 by the same argument. Run `python3 -B verify.py` for an independent finite scalar and signed-core check (no dependencies).
