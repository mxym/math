# Every nonzero least-eigenvalue field has connected support

Zhang, Yongxian

**Theorem.** In any strongly regular graph with parameters (99,14,1,2), the subgraph induced by the nonzero coordinates of every nonzero real adjacency eigenvector of eigenvalue −4 is connected. Equivalently, two nonzero real −4 eigenvectors cannot have disjoint, mutually anticomplete supports. There are no rank, integrality, norm, symmetry or short-marking assumptions.

Let A denote the adjacency matrix and J the all-ones matrix. The parameter identities give A²=12I−A+2J and the least adjacency eigenvalue −4. For a nonzero −4 field f put U=supp(f), u=|f| coordinatewise and M=sum u. The triangle inequality gives Au≥|Af|=4u coordinatewise. Define h_f to be Au on the complement of U and zero on U. Then

    ||h_f||² = uᵀ A²u − ||(Au)|_U||²
             ≤ 2M² − 4||u||² − uᵀAu < 2M².

If nonzero fields f,g had disjoint anticomplete supports U,V, let v=|g| and N=sum v. Since Av=0 on U and Au=0 on V, and uᵀv=uᵀAv=0, we would obtain

    h_fᵀ h_g = (Au)ᵀ(Av) = uᵀA²v = 2MN.

This contradicts Cauchy–Schwarz and the strict bounds ||h_f||<√2 M, ||h_g||<√2 N.

Finally, given a disconnected support, truncate its field to one nonempty support component, extending by zero. Its Rayleigh quotient is exactly −4 because there are no edges to any other support component. The matrix A+4I is positive semidefinite, so this truncation is again a −4 eigenvector on the entire graph. Two components would therefore give the impossible anticomplete pair. This proves the claimed connectedness. Mere disjointness of supports without the anticompleteness condition is not ruled out.

**Generality.** The same proof works in any strongly regular graph with μ>λ whose least eigenvalue is −s. Here A²=(k−μ)I+(λ−μ)A+μJ, and s²=k−μ+(μ−λ)s>k−μ. Thus for each nonzero field the corresponding exterior norm squared is strictly less than μM², whereas an anticomplete second field would give cross product μMN. This is a direct elementary generalization, not a priority claim.

In particular every difference of distinct same-seed independent-shore 020 fields is connected on its support, including the q=5 and q=6 cases (squared norms 30 and 28). The statement neither forbids those pairs nor resolves existence of the 99-vertex graph.

