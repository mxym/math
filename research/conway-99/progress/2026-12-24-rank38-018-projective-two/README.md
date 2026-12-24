# Two projective kernels bound the actual 018 and 121 populations

Zhang, Yongxian

At rank 38 suppose there is no true 016, no true 026 and no true 337. The raw 026 shelf need not be empty. Then the number N of genuine **unoriented** 018 lines and the one-charge 121 population g satisfy

    3275 ≤ N ≤ 6944,       498 ≤ g ≤ 2772.

Equivalently 6550≤G018≤13888, and every such graph must pay at least 3984 directed *nonunit* raw 026 fields, since G026=8g on this face. This does not exclude that whole face or the entire graph.

**The two actual kernels.** Use the same rank-38 six-dimensional F7 nondegenerate residue sphere and signed-angle normalization as the [published 221-coordinate cone](https://github.com/mxym/math/commit/5b2381267e141566ba75dc7b767c586e09a17808). Orient each 018 arbitrarily. Its finite residue v has norm 4, represented in the sum-of-six-squares model by X=(2,0,0,0,0,0) up to isometry. For two signed fields x,y the finite dot equals their integral dot modulo 7. Write their ordered finite relation in the order

    equality, antipodes, nonparallel dot 0,1,2,3,4,5,6.

Nonparallel pairs with prescribed finite dot are isometric: the map taking the two named vectors to another pair with the same Gram is an isometry of the spanned subspaces and extends by Witt's lemma (including degenerate spans). The two symmetric finite kernels have coefficients

    E = [1,1,0,0,1/48,-1/48,-1/48,1/48,0],
    O(c) = [1,-1,0,c/50,0,-1/50,1/50,0,-c/50].

E is even in either entry. O is odd and we use c=−140/99. On the finite sphere the exact kernel matrices for E and O(√2) satisfy K²=λK with λ positive, as verified across all nine pair relations by the accompanying enumerator. Conjugation gives the same property for O(−√2). Therefore E is positive semidefinite and so are both extreme odd kernels. As |140/99|<√2, the stated rational O is their convex combination. This supplies a short wholly rational test for the prices without rounding an eigenvalue in an unsafe direction.

**Application to the physical lines.** The Gram kernel for the real −4 space is (x·y)/18 on genuine fields; its diagonal is one. Consequently both physical matrices E(v_x,v_y) and O(v_x,v_y)(x·y)/18 are PSD, by restriction and the Schur product theorem. Summing all entries of either gives a nonnegative scalar; both sums are independent of the orientation. In the existing coordinates a_j counts unordered absolute-j pairs, orienting their product +j to evaluate the kernel. At j=3,4,10 the known native half-pair variable specifies the exceptional parallel/antiparallel class; the other a_j use dot j mod 7. The diagonal is N. Two old direct feature tests use the same normalization and remain in the proof. These **two new global rows**, not a huge collection of local candidate graphs, give the displayed gain.

**Scope and audit.** Start with the original 221-column generator (Git blob 2b5cb49495c2a15f477f313c1927becf56534f7c; relative path ../2026-12-24-rank38-global-small-shelf-prices/verify.py). The original two SHA-checked data inputs are unchanged. Set B=0 and D=0, not raw026=0. Every raw026 here is one of the exact 8g signed nonunit transfers, hence L26−4g=0; the real upper price for their 018 decompositions is 216g. The 016 angle-ten edges, mixed 016/018 angles and actual boxes with a 016 side vanish. The full raw G121≤2772 applies throughout. The precise rational certificates for minimum −N, N and g use the actual stated variables and nonnegative rows with equality prices of either sign. No new numerical fit or unverified floating status enters. Run

    python -I verify.py /directory/containing/atlas.json.gz-and-unres.json.gz /path/to/original/verify.py prices.json

The exact three lower bounds for (−N,N,g), respectively, are printed by the verifier. No assumption that 020,022,024, Fano, or any native 028 is absent is required.