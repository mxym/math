# A faithful seven-residue Gram and a bound on the norm-14 shell at rank 40

Zhang, Yongxian · 2026-12-20

Let G be a hypothetical SRG(99,14,1,2), and L the integral −4 eigenspace. A line means one antipodal pair of vectors of squared norm 14. This is a conditional restriction, not an exclusion of rank 40 or of the graph.

## Combinatorial input and unambiguous lifting

In the norm-14 Fano description the positive and negative shores of a root each have seven vertices, with opposite adjacency p·n=1 on the two nonzero F₂³ label sets. For distinct roots up to sign, each pair (number of ++ intersections, number of −− intersections) and its reversed-sign analogue can only be (0,0),(1,0),(0,1),(1,1),(2,2). This is the published pair-closure/three-point lemma. If their positive correlation is 3, the same-sign entries must be 2,2, and the opposite-sign total one: this is the only way to subtract two allowable totals in {0,1,2,4} to get 3. The shared ++ and −− vertices form a common four-cycle: the two common positive vertices force their two negative common neighbors in both roots. Orient on that cycle. Every support outside the cycle consists of eight vertices with one cycle neighbor (whose sign is uniquely specified by that neighbor), and one positive plus one negative extra with no cycle neighbors. Hence the unique opposite-sign overlap would be an equality of an extra positive with an extra negative. By the [reciprocal-extra lemma](../2026-12-20-norm14-no-five-per-square.md) it forces the second opposite equality, a contradiction. Reorienting excludes −3 as well. In particular for any distinct lines the true real pairing is precisely the lift λ of its mod-7 residue, where λ on 0,…,6 is (0,1,2,−4,4,−2,−1). Notice λ is odd and sgn λ(t)=χ(t) off zero, for χ the quadratic character.

## Color Gram

Assume the global r=rank(27I−9A+J mod 7) is 40. Use the known local form: the nondegenerate quotient of the reduction of the integral eigenlattice pairing is a four-dimensional minus space U over F₇ (nonsquare discriminant and Witt index one); the remaining part is radical. Thus a norm-14 root has zero or isotropic image in U. Different isotropic projective points are not perpendicular. There are 50 such points: in a hyperbolic pair plus an anisotropic binary norm plane, points with first hyperbolic coordinate 1 correspond to 49 choices in the plane; one point has first coordinate 0. Choose v on each point; v,2v,4v represent the three classes modulo ±. Orient every nonradical line to its representative, its color x. For the full 150 colors let K_xy=λ(B(x,y)); K is zero throughout every same-projective-point 3×3 block. For each occupied color x let m_x be its positive multiplicity; the roots in it are orthogonal. Across different colors the real cross Gram is CONSTANT, equal to K_xy. The means have Gram G=K_H+diag(14/m_x) on occupied H, so G is positive semidefinite. If c is the number of radical lines, these c orthogonal roots and the projections of their c unsigned support indicators span 2c dimensions perpendicular to all nonradical roots, by the [orthogonal-doubling lemma](../2026-12-20-norm14-orthogonal-doubling-22/) (the radical roots themselves are of course not perpendicular to themselves). Equivalently the *nonradical* roots lie in a space of dimension ≤44−2c. Each color and all radical roots form an orthogonal family, so m_x≤22−c. Set d=|H| and S=Σ(m_x−1). Within-color differences span exactly S dimensions orthogonal to all means, to the differences of other colors, and to those 2c dimensions. Thus S+rank G≤44−2c; the total number of lines is c+d+S.

## Two exact operators on 150 colors

Write C for the matrix of 50 diagonal all-one 3×3 blocks, J for the full all-one matrix and T=|K| entrywise. Then

    K² = 343 I + 686 C,      T² = 343 I − 98 C + 784 J.

Here is the short derivation. For independent isotropic vectors x,y and nonzero a,b, the two pairings B(x,z)=a,B(y,z)=b fix the hyperbolic-plane coordinates of z and leave a prescribed nonzero norm in the orthogonal anisotropic binary plane. It has exactly 8 vectors, by the norm on F₄₉ or a direct binary count. Terms with a or b zero contribute zero. Summing over six a, six b and dividing by 2 for antipodes gives the off-block values 0 and 8·14²/2=784, respectively. For x and y on one projective point, B(x,z)=a≠0 has 49 solutions: the hyperbolic partner coordinate is fixed, and for every anisotropic-plane vector the other coordinate is uniquely forced by isotropy. Thus diagonal entries are 49·(1²+2²+4²)=1029. Distinct members of the same three-color block differ by 2 or 4, which cyclically permutes the positive lifts 1,2,4 without changing sign. Their square entries are 49·(1·2+2·4+4·1)=686, including in T². This proves both identities.

On block constants K has zero diagonal blocks and off-diagonal signed block sums 7χ(B(v,w)). Hence, with P=C/3, the orthogonal projector onto its −49 eigenspace is E=(P−KP/49)/2: K²P=49²P and K kills no part of that space. More precisely the ±49 spaces are each of dimension 25 by trace zero. On block contrasts its square is 343 I, so the remaining eigenvalues are ±7√7 with equal multiplicities 50 (rational conjugacy). Thus λmax(G)≤63 and rank G ≥ 2 Σ(1/m_x)/9. In particular 1/m≥(3−m)/2 gives 8S+2d≤396−18c. For T each off-block has row sum 7 and same-block sum 0, so on constants T has eigenvalue 343 on the all-one and −7 on its orthogonal complement there. On contrasts T²=343 I. Writing a=7√7 therefore gives the operator bound T≽(343+a)J/150−a I.

The entries of E are 1/6 within a projective block and −χ(B(x,y))/42 between blocks. Taking the entrywise product with the positive semidefinite G gives the second necessary condition

    42(G ∘ E_H) = diag(98/m_x) − T_H ≽0.

Combine with the lower bound on T via the rank-one criterion for a positive diagonal minus a constant all-one matrix:

    Σ m_x/(98+a m_x) ≤ 150/(343+a).

This holds simultaneously with the dimension inequalities above. In particular all m≥1 implies k≤48; the replay safely uses the looser bound k≤75 from the inertia of the principal Gram of one representative per occupied color.

## Exact threshold at 74 lines

Two colors on the same projective point together contain at most 22−c lines: their roots are all orthogonal to each other and to the radical roots. For colors on different projective points their means have nonzero integer pairing; by Cauchy–Schwarz their multiplicities m,n satisfy mn≤196. Thus every pair of occupied colors satisfies at least one of m+n≤22−c and mn≤196.

We test whether there could be at least 74 lines. Write every multiplicity above one as e+1 and enumerate the integer partitions of S=Σe≤44, with each e≤21. The remaining colors have multiplicity one. For fixed c and partition, it suffices to use the smaller number of colors k=max(74−c−S, number of nonsingle colors, 1) first: adding singleton colors can only strengthen both necessary inequalities below, and changes neither S nor the pair constraints. If this minimum k passes, the replay also checks the threshold k+1. The precise integer-only gates are

    Σ 1/m_x ≤ (9/2)(44−2c−S),
    Σ 100m_x/(9800+1853m_x) ≤ 15000/36152.

The second uses 18.52<7√7<18.53, rounding the left down and the right up so that no feasible case can be lost. The first keeps the actual trace, not a linear relaxation. Use `python3 rank40_shell_check.py` (standard library). The only surviving profiles have c=0, k=38 and S=36; their three nonsingle multiplicities are (21,9,9), (19,10,10), (17,11,11), or (16,12,11).

For any of those four triples, write m₁≥m₂≥m₃. The largest color is on a different projective point from each of the other two, because m₁+m₂ and m₁+m₃ exceed 22. Its two pairings with their means have absolute value 1, since each product of multiplicities exceeds 49, excluding any absolute pairing at least 2 by Cauchy–Schwarz. The other two colors cannot be on the same projective point: for an outside color the three pairings along that point have distinct absolute values 1,2,4. Thus the last absolute pairing is 1 as well. The three-by-three Gram determinant is at most

    2744/(m₁m₂m₃) − 14(1/m₁ + 1/m₂ + 1/m₃) + 2.

Each of the four values is strictly negative, independently of signs. This rules out all the surviving profiles. Therefore at mod-seven rank 40 the shell contains at most **73 lines (146 signed vectors)**. This does not assert that any such shell is attained.
