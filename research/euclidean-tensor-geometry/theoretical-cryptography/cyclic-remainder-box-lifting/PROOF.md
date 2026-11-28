# When every coefficient box projects integrally

A polynomial observation can admit many representations. This paper asks a different question: when does *real* feasibility already decide whether there is an integral representation, for every placement of the coefficient bounds? For one cyclic polynomial observation this infinite family of questions has a quadratic-length certificate. It includes arbitrary erasures (bounds that force a coefficient to be zero), not just equal-width alphabets.

## 1. Statement

Let \(Q\in\mathbb Z[X]\) be a nonzero primitive polynomial. For length \(n\) write \(P_n(Q):\mathbb Q^n\to\mathbb Q[X]/(Q)\) for the coefficient observation taking the remainder of \(\sum_{j=0}^{n-1}a_jX^j\) in the power basis. Use the same matrix over \(\mathbb R\), and write \(\Lambda_n=P_n(Q)\mathbb Z^n\). For a box \(B=\prod_{j=0}^{n-1}[\ell_j,u_j]\) with integer endpoints, the **box lifting property** is
\[
   P_n(Q)(B\cap\mathbb Z^n)=P_n(Q)B\cap\Lambda_n .
   \tag{1}
\]
In particular, the ambient lattice in this test comes from all \(n\) coordinate directions, even if some coordinates in the box are fixed. Primitivity and Gauss's lemma identify equality of observations of integers with congruence modulo \(Q\mathbb Z[X]\).

Remove the initial power of \(X\), writing \(Q=X^kQ_0\) with \(Q_0(0)\ne0\). If \(Q_0=\pm1\) then (1) holds for all boxes at every length. Otherwise let \(d=\deg Q_0\) and \(N_d=d(d+1)/2+1\).

**Theorem.** The following are equivalent:

1. \(Q\) has (1) at every length for all integer-endpoint boxes.
2. For \(Q_0\) and length \(N_d\), (1) holds for all boxes \(\prod_j[0,h_j]\) with \(h_j\in\{0,1\}\).
3. The leading coefficient of \(Q_0\) has absolute value one, and the \(d\times N_d\) integer remainder matrix \(P_{N_d}(Q_0)\) is totally unimodular (all square minors are \(0,1,-1\)).

When these hold, the nonzero cyclic orbit of \(Q_0\) has a signed period \(s\le d(d+1)/2\), that is, \(Q_0\) divides \(X^s-\varepsilon\) for \(\varepsilon\in\{1,-1\}\). The condition can be decided deterministically in time polynomial in the dense binary encoding of \(Q\). If it fails, a polynomial-time procedure returns a length at most \(k+N_d\), a zero-one width mask, and a point of the lattice and continuous image that has no digit lift. If it holds, rational linear programming finds an integral lift whenever the right side of (1) contains the proposed point (with the coefficient bounds given explicitly).

The signed period bound is of the right order: there are accepted polynomials of unbounded degree with smallest signed period \(\Theta(d^2)\). This concerns the period on accepted instances; it is **not** a lower bound on the shortest way to recognize or refute the property.

## 2. Reduction to one finite matrix

The \(X^k\) factor splits off observed coordinates. For \(n>k\), write a polynomial as its first \(k\) coefficients plus \(X^k\) times the remaining tail. Two observations agree exactly when the first coefficients agree and the tails have equal residue modulo \(Q_0\). This is a linear isomorphism of the observation spaces, carrying the image lattice to the product of the integer coordinates and the tail image lattice. An integer box is a product in these coordinates. Thus at length \(n>k\) its lifting question is equivalent to the tail lifting question for the actually fixed first coordinates, and (1) for all boxes is equivalent to the unshifted assertion. For \(n\le k\) the observation is injective. This also handles \(Q_0=\pm1\).

We now use \(Q_0\) alone. For \(n\ge d\), \(P_n\) has full row rank and begins with the \(d\) standard unit columns. If \(a=|\operatorname{lc}(Q_0)|>1\), the first new vector \(v_d=X^d\bmod Q_0\) is nonintegral. Otherwise the leading coefficient \(a\) would divide every coefficient of \(Q_0\), contradicting primitivity. The point \(v_d-\lfloor v_d\rfloor\), with floor in each coordinate, lies in \(\Lambda_{d+1}\) and in \([0,1]^d\), but not in \(\mathbb Z^d\). Allow only the first \(d\) inputs to vary in \([0,1]\), fixing all others at zero. This is a failure of (1), at \(d+1\) and at \(N_d\) by the same mask with extra zeros. It works irrespective of the sign of the leading coefficient.

Suppose then that \(a=1\). Replacing \(Q_0\) by \(-Q_0\) if necessary makes it monic, so all \(P_n\) have integer entries. For \(n\ge d\), \(\Lambda_n=\mathbb Z^d\). For such \(n\), full-dimensional column bases have determinant in \(\{1,-1\}\) if and only if \(P_n\) is totally unimodular. Indeed any nonzero square minor extends to a maximal minor of the same determinant up to sign by adjoining standard columns for the complementary rows. None of the standard columns used for this extension were already selected: a selected such column would have been zero on the original rows.

For the positive direction, let \(P_n\) be totally unimodular and \(y\in\Lambda_n\) with a real box lift. The fibre cut out by \(P_nx=y\) and the coordinate bounds is a nonempty bounded polyhedron. At a vertex the columns indexed by coordinates strictly between their bounds are linearly independent; a dependence would allow a short feasible step in both directions. All other coordinates are integer. After subtracting their contribution, extend the free columns to a basis. The basis inverse is integral by the determinant condition, so the remaining coordinates are integer. For \(n<d\) the vectors are independent standard columns and no vertex argument is needed.

For the converse, if a full basis \(D\) has \(|\det D|>1\), take a standard unit vector \(e_i\notin D\mathbb Z^d\). It exists because \(D\mathbb Z^d\) is proper in \(\mathbb Z^d\). Put \(t=D^{-1}e_i-\lfloor D^{-1}e_i\rfloor\). Then \(t\in[0,1)^d\) is not integral, while \(y=Dt\in\mathbb Z^d\). Allow exactly the \(D\)-columns' coordinates to vary in \([0,1]\) and fix every other coordinate at zero. The unique possible real lift on those columns is \(t\), so there is no integral lift. This proves both that the mask test is sufficient at fixed \(n\) and that a violating basis gives explicit bounds and target, not merely a nonintegral vertex in a fibre that could still contain other integer points. The fixed-matrix integrality mechanism is classical.

## 3. A quadratic check suffices for the whole sequence

For the monic polynomial under consideration, write \(v_j=X^j\bmod Q_0\) and let \(C\) be the companion action of multiplication by \(X\). Thus \(v_j=C^j v_0\), \(C\) is invertible because \(Q_0(0)\ne0\), and \(v_0,\ldots,v_{d-1}\) are a basis. All \(v_j\) are nonzero.

Use Heller's theorem: a rank-\(d\) totally unimodular configuration has at most \(d(d+1)/2\) nonzero columns, counting just one from each pair of parallel directions. To apply the stated form of Heller's bound, take the distinct nonzero columns together with their negatives. This still has the property that any column in the span of independent columns has coordinates in \(\{0,1,-1\}\): extend to a basis and use Cramer's rule. Heller's Theorem (4.2) bounds this signed set by \(d(d+1)\). In a nonzero totally unimodular configuration parallel columns are equal up to sign.

If \(P_{N_d}\) is totally unimodular, two of its columns satisfy \(v_j=\varepsilon v_i\) for \(i<j\) and \(\varepsilon\in\{1,-1\}\). Multiplication by \(C^{-i}\) gives \(C^{j-i}v_0=\varepsilon v_0\). Since the first \(d\) orbit vectors are a basis, commutation with \(C\) gives \(C^{j-i}=\varepsilon I\), equivalently \(Q_0\mid X^{j-i}-\varepsilon\). Every later column is a signed copy of one of the columns indexed by \(0,\ldots,j-i-1\). Repeating columns with either sign preserves total unimodularity: any minor using two columns of the same direction has determinant zero, and otherwise its determinant agrees up to sign with a minor of the original matrix. Hence every matrix \(P_n\) is totally unimodular. Section 2 now proves (1) at all lengths. This is the part of the argument that turns an infinite sequence of integrality conditions into one polynomial-size test.

For the algorithm, the \(N_d\) columns are obtained by repeatedly multiplying by a companion matrix, so their bit lengths are polynomial in \(d\) and the coefficient bit lengths. If any entry is outside \(\{0,1,-1\}\) that entry is already a bad minor; otherwise use deterministic polynomial-time total-unimodularity recognition. Given only a recognition decision, delete rows and columns, while preserving a no answer, to find a submatrix minimal under deletion. It must itself be square with determinant outside \(\{0,1,-1\}\), since otherwise a bad square minor would be a proper non-totally-unimodular submatrix. This needs only polynomially many calls: a deletion refused earlier cannot become possible after other deletions, since submatrices of a totally unimodular matrix remain totally unimodular. Extend the bad minor by the standard columns as above and construct the integer hole using \(D^{-1}\). The nonmonic failure already gave a rational hole in its rational image lattice. To include the initial \(X^k\), put zeros in the first \(k\) coefficient bounds and multiply the tail observation by \(X^k\). All of the witness data have polynomial bit length by exact linear algebra or the explicit first new vector formula.

For a good \(Q\), one obtains a vertex of the bounded real fibre by exact rational linear programming, for example by sequentially minimizing each coordinate among minimizers of the previous coordinates. Each minimization chooses a face and the final unique point is a vertex; its integral coordinates follow from Section 2. Any required lattice test in length \(n<d\) is just the test for its initial independent power columns. In longer lengths the tail lattice is \(\mathbb Z^d\). The bit bound here includes the given \(n\), all interval endpoints, and the target. Nothing is assumed about an encoding of exponentially many coefficient bounds.

## 4. Long signed periods and a genuinely higher minor obstruction

**An accepted family with quadratic period.** Let \(a,b\ge2\) be coprime, and put
\[
   Q_{a,b}(X)=\frac{(X^a-1)(X^b-1)}{X-1},\qquad d=a+b-1.
\]
To see the corresponding configuration, let \(e_i,f_j\) be coordinate vectors in a real space on two disjoint vertex sets of sizes \(a,b\). Consider the directed incidence vectors \(w_t=e_{t\bmod a}-f_{t\bmod b}\). The Chinese remainder theorem shows that the first \(ab\) columns are all edges of \(K_{a,b}\). Their span is the entire coordinate-sum-zero subspace of dimension \(d\), since the graph is connected. Simultaneous cyclic shifts induce a linear operator on this subspace. The polynomial \(Q_{a,b}\) annihilates it, because it is the least common multiple of \(X^a-1\) and \(X^b-1\) and annihilates the two shifts separately. The annihilating polynomial of the cyclic vector has degree at least \(d\) because its orbit spans a \(d\)-dimensional space; hence it is \(Q_{a,b}\). This identifies \(v_t\) with \(w_t\), in the basis of the first \(d\) such vectors.

Deleting one vertex row identifies the sum-zero space and its integer lattice with the usual \(d\)-dimensional spaces. The directed incidence matrix with one row deleted is totally unimodular: any square submatrix with a column having at most one nonzero entry is handled by cofactor induction, and if every column has two then the sum of the rows is zero. The \(d\) initial incidence columns have determinant \(\pm1\) in this row-deleted basis. Using their inverse to pass to the power basis preserves the absolute values of all maximal minors. Since the power-basis matrix contains the identity, Section 2 shows it is totally unimodular. The least ordinary period is \(ab\) by the two residues; a change of sign is impossible because the orientation always goes from the first vertex part to the second. Taking \(b=a+1\) gives period \(ab=\Theta(d^2)\).

**A rejected squarefree cyclotomic divisor with small entries.** For
\[
    Q=(X-1)(X^2+X+1)(X^2+1)=X^5+X^3-X^2-1
\]
we have \(Q\mid X^{12}-1\). Every power-basis remainder column has entries in \(\{0,1,-1\}\), as verified over its twelve-column period. But
\[
    v_8=(1,-1,1,-1,1),\qquad v_9=(1,1,0,0,-1).
\]
Their first two rows make a minor of determinant 2. At length ten, allow just indices \(2,3,4,8,9\) to vary between zero and one, all others zero. The lattice point \(y=(1,0,1,0,0)\) is half the sum of \(v_2,v_3,v_8,v_9\), hence has a real lift. In any lift the first two observations force both coefficients at 8 and 9 to equal \(1/2\); there is no integral lift. Thus short periodicity and small entry height do not replace the minor test.

## 5. Scope

The theorem describes robust integral feasibility for **arbitrary** coordinate boxes (already masks suffice to refute it). With only a single uniform full alphabet the answer is different: for \(Q=X-2\), every length with alphabet \(\{0,1\}\) represents all integers of its continuous interval, by ordinary binary expansion, even though this \(Q\) fails the mask criterion. A rejected modulus is not a hardness result about integer membership, nor a barrier to a sufficient uniform interior margin. An accepted modulus can have large fibres: lifting is not uniqueness. These distinctions are why the equivalence is stated for global box lifting, not for every possible meaning of inversion.

More generally the same result applies, after a rational change of coordinates, to the box images of any rational cyclic linear orbit: the minimal annihilating polynomial of the cyclic vector identifies the orbit with this polynomial observation, and maps both the attainable set and its image lattice. The test is on the coefficients of the primitive integer representative of that polynomial. No assertion about arbitrary noncyclic observations is made.
