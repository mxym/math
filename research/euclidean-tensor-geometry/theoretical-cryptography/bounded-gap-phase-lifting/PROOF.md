# A phase criterion for lifting on bounded-gap windows

## 1. Setting and exact classification

Let A be a nonzero finite-dimensional quotient of Q[X,X^{-1}], let x be the class of X, and put d=dim_Q A. Thus x is a unit and generates A as a Laurent algebra. Equivalently, A=Q[X]/(f) for a monic rational polynomial f with nonzero constant term. No integrality or squarefreeness of f is assumed. For a finite W⊂Z let

    P_W : R^W → A⊗_Q R,       P_W(a)=Σ_{u∈W} a_u x^u.
    K_W=ker P_W,              Λ_W=K_W∩Z^W.

The covering radius ρ(W) below is the sup-norm covering radius of Λ_W in K_W. The empty and singleton cases have radius zero. Fix an integer g≥1. A finite W is a g-window if every pair of successive elements of W differs by at most g. In particular, every length-g integer interval contained in its hull meets W. The converse also holds when the hull is nonempty.

Choose q divisible by the orders of all roots of unity among the distinct complex roots of f and of all root-of-unity ratios of two distinct such roots. The choice can be made without computing a splitting field: one may take lcm(1,…,2d^4). Indeed any such ratio has degree at most d²; a primitive m-th root has degree φ(m), with φ(m)^2/m≥1/2 by the prime-power product for the totient (only the factor for 2 to the first power can be below 1). Put

    T(a)=x^q a,      B=Q[x^q],      C=(x^q−1)A,
    V_S=Σ_{r∈S} x^r B     for S⊆{0,…,q−1}.

Inverses of x^q are in B, by its annihilating polynomial with nonzero constant term. In particular, these V_S are T-invariant and A=V_{all}. A nonempty phase set S is g-dense if its periodic extension to Z meets every g consecutive integers. Write gap_cyc(S) for the maximum successive gap of its periodic extension, including the wrap-around gap (q for a singleton).

**Theorem.** The following are equivalent.

1. The radii ρ(W) are bounded uniformly over all finite g-windows W.
2. C⊂V_S for each g-dense phase set S.
3. There is a constant D=D(A,g) such that for each finite g-window W there is an integer matrix M_W whose columns are in K_W and span K_W over R, with max_u Σ_j |(M_W)_{uj}|≤D.

The matrices in (3) can be constructed in polynomial bit time on explicit W for fixed A,g. In the positive case a rational point of an affine observation fibre and any integer anchor of that same fibre can be rounded within D/2 in sup norm, preserving the observation exactly. Equivalently, existence of an integer anchor and a feasible real point with inward margin D/2 implies exact bounded-box feasibility. This is not an algorithm for arbitrary boundary fibres.

It follows that the critical gap is computable in finite rational linear algebra:

    g_*(A)=min{gap_cyc(S): ∅≠S⊆Z/qZ, C⊄V_S},   min ∅=∞.

Uniform lifting holds exactly for g<g_*(A). The criterion itself is a terminating finite test on variable A,g, not a uniform polynomial-time bound in their encoding. The answer is independent of the choice of admissible q because it is characterized by (1).

## 2. A bounded local horizon

The eigenvalues of T are the distinct values λ^q, where the λ are the geometric roots of f. Two distinct such values have no root-of-unity ratio: any root-of-unity ratio between λ^q and μ^q makes λ/μ a root of unity, and the choice of q then makes both values equal. Repetitions of roots of f are permitted. Also, the only possible root-of-unity eigenvalue of T is 1.

Use the classical zero-multiplicity theorem of Wolfgang M. Schmidt (Acta Math. 182 (1999), pp. 243–244, Theorem and Corollary): a nonzero bi-infinite nondegenerate complex linear recurrence sequence of order at most d has at most Z_d zero terms, for a bound depending only on d. Here nondegenerate means no quotient between distinct characteristic roots is a root of unity; repeated roots are allowed. One can use, for instance, the integer tower Z_d=2^{2^{2^{100(d+1)^2}}}, larger than Schmidt's triple exponential bound. This is a bound on the number of zeros, not their locations.

Assume (2), and take any length-L integer interval J, where L is a multiple of q and L≥(q+g)(q Z_d+1). Suppose P⊂J meets every g consecutive integers in J. Its powers x^u span C in the sense that their span contains C. Indeed, if not, a rational linear functional ℓ on A vanishes on the span but not on C. For each residue r, the sequence k↦ℓ(x^r T^k(1)) for k∈Z is either identically zero, or a nondegenerate recurrence of order at most d. The minimal recurrence divides the minimal polynomial of T, by Cayley–Hamilton and invertibility. Let S be the residues where the sequence is identically zero. It is exactly the set where ℓ kills x^r B, since the nonnegative powers of x^q span B and the negative powers are in B. There are at most q Z_d zeros of u↦ℓ(x^u) outside S. The set S cannot be g-dense by (2); the empty set also misses every g-site block. Consequently, there is a g-site block disjoint from the periodic extension of S, and every chunk of length q+g contains a translate of such a block by a multiple of q. The first q Z_d+1 disjoint chunks in J have to supply distinct zeros of ℓ outside S, a contradiction.

For implementation the tower need not be materialized: enumerate successive positive multiples of q and check all masks P of that length which meet every g consecutive sites, requiring C⊂span{x^u:u∈P}. The preceding bound proves termination when (2) succeeds. Alternatively, the qualitative Skolem–Mahler–Lech theorem already proves termination via the finitely branching tree of bad prefix masks: an infinite admissible prefix branch provides one finite-dimensional span still missing C and hence a separating ℓ. The infinitely recurring phases of that mask are g-dense; each imposes infinitely many zeros in a nondegenerate recurrence, forcing it identically zero by Lech's theorem. Neither proof needs an effective bound on the last zero of an individual recurrence.

## 3. Building a basis of real relations with uniformly bounded row mass

Assume (2). Translate W to min W=0; this multiplies its map by a unit without changing the kernel. If its hull has length less than L, there are finitely many possible masks; for each, fix an integer-scaled rational kernel basis. For the other hulls split into full L-site blocks, merging a last remainder of fewer than L sites into the preceding block. Enumerate the blocks in order with starts n_j=jL (j starts at zero) and lengths in [L,2L−1]. The last may be longer. For each j let W_j be its observed sites and P_j its relative mask. Each P_j is from a finite table, and its powers span a space containing C by §2. Fix a rational right inverse R_P:C→Q^P to the relative observation map onto C, meaning P_P R_P(c)=c for c∈C. The observation image can be larger than C; only a section over C is needed. Also fix a rational basis for the local kernel of P_P, and fix a rational basis (c_i)_i of C.

An absolute value c∈C is lifted inside block j by R_{P_j}(x^{-n_j} c), denoted R_j(c); this makes sense because C is an ideal and is preserved by all powers of x. The argument below uses three groups of rational relations. Their coefficients all have a fixed common denominator, since each coefficient is a sum of entries from finitely many normalized sections and local bases. Clearing that one denominator makes every column an integer relation.

**Block moves.** Include every local kernel basis and for adjacent blocks the differences

    R_j(x^{n_j} c_i) − R_{j+1}(x^{n_j} c_i).

The normalized section inputs here are only c_i and x^{-L}c_i. Put U_j=P_{W_j}^{-1}(C) and U=⊕_j U_j over R. These moves span U∩K_W. Indeed, each U_j maps onto C with kernel the corresponding local kernel. Modulo those kernels the claim becomes the elementary fact that tuples of C-values whose sum is zero are spanned by adjacent opposite transfers of arbitrary C-values. The chosen scaled c_i span C separately at each adjacency. Each coordinate meets at most two adjacency blocks of moves and one fixed-size local basis.

**Same-phase moves.** For consecutive actual sites u<v of the same residue r of W, take e_v−e_u and subtract lifts of its observation, via the telescope

    x^v−x^u=Σ_{a=u,u+q,…,v−q} x^a(x^q−1).

Lift each summand in the block containing its starting site a, whether or not a∈W; its normalized section input is x^{a−n_j}(x^q−1), with 0≤a−n_j<2L. On a fixed residue the intervals of starting sites are disjoint between consecutive pairs, and the starts for distinct residues are distinct integers. Thus there are at most 2L summands across *all* such moves in any block, and any observed site is a raw endpoint at most twice. This bound does not require that an individual phase recur with bounded gaps.

**Phase-total moves.** On A/C, T acts as the identity. For each subset R of present residues choose an integer-scaled rational basis (b_r)_{r∈R} of

    Σ_{r∈R} b_r (x^r mod C)=0.

For each basis vector choose the first observed representative u_r of each phase and start with the raw vector Σ b_r e_{u_r}. Its observation is the sum of c^0=Σ b_r x^r∈C and the weighted telescopes from virtual sites r to u_r. Since 0=min W and u_r≡r mod q, these virtual starts never precede 0. Subtract the lift of c^0 in block zero and lift the telescopes just as above. There are at most q basis vectors, all b_r from a fixed table, and at most 2L starts per block per basis vector. The number and normalized values of all possible c^0 are fixed.

Every corrected vector is a relation. To see the span, a vector of K_W has zero phase-total observation in A/C. The uncorrected same-phase differences and the uncorrected phase-total vectors span the full preimage of zero phase-total observation: decompose a vector by its sums in each phase and its zero-sum part per phase. Each correction lies in U. Subtracting the same linear combination of corrected vectors therefore leaves an element of U∩K_W, spanned by the block moves. This proves the required real span. The clearing denominator and the row-mass estimates prove (3). In particular nothing claims these moves generate the full integral kernel. Long telescope columns are allowed; the bound is on row mass, not the length or ℓ₁ norm of every column.

For any a∈K_W write a=M_W t and replace t by coordinatewise nearest integers. The resulting lattice point differs from a by at most D/2 in sup norm. The same rounding after subtracting an integer anchor gives the affine assertion and (1).

## 4. A bad phase mask forces unbounded radius

Suppose a g-dense S fails the inclusion in (2). Work in the quotient vector space A/V_S with the induced invertible T. Some r∉S has v=x^r mod V_S with (T−I)v≠0: otherwise T−I kills each cyclic span x^rB in the quotient, so it kills all of A/V_S. In either of the following constructions, sparse rare sites have residue r. Add them to the entire S-phase backbone in an integer interval containing them. One may choose the interval to extend by at least (d+1)q on each side; backbone columns then span V_S, since in each residue they include d consecutive powers of T and T acts invertibly on its cyclic span. The actual gaps never exceed g because the backbone was g-dense and the endpoints can be taken to be its extreme sites in this interval (which bracket all rare sites).

Let p denote the primitive vector of a one-dimensional rational relation space among the rare columns projected to A/V_S. A real full relation with rare vector p/2 exists, since the projected observation of that vector is zero and the backbone spans V_S. Every integer full relation projects in the coefficient coordinates to an integer multiple of p, by primitivity. Hence the radius for this window is at least ||p||∞/2. We construct such vectors with unbounded norm.

* Suppose the cyclic space of v under T has an eigenvalue β≠1. This eigenvalue is not a root of unity by the choice of q. For each positive integer t let d_t be the degree of the monic minimal polynomial of T^t on the cyclic space generated by v under T^t, and use the rare sites r+q t j for 0≤j≤d_t. The first d_t vectors are independent and the unique relation is the primitive integer coefficient vector of the minimal polynomial, obtained by clearing denominators and content. The eigenvalue β^t persists because the projection of v to the β-generalized eigenspace is nonzero. For example the primary projection to eigenvalue β^t of T^t contains that component even if other eigenspaces also map to β^t. Thus the primitive relations have bounded degree ≤d but contain the pairwise distinct roots β^t as t varies. Their heights cannot be bounded: finitely many bounded-height polynomials of bounded degree have only finitely many roots.

* Otherwise the cyclic space of v has only eigenvalue 1. Its unipotent order e is at least 2 because (T−I)v≠0. Use offsets k=0,1,…,e−1,t, with t≥e, and sites r+qk. The first e vectors are a basis and

      T^t v = Σ_{j=0}^{e−1} binom(t,j) (T−I)^j v.

  Expanding the powers T−I in that basis gives an integer relation with last coordinate 1 and the coefficient on T^{e−1}v having magnitude binom(t,e−1). It is primitive and its height is unbounded.

Both regimes contradict (1), completing the equivalence.

## 5. Computation and examples

The rational phase test uses columns x^{r+q k}, 0≤k<d, to span x^rB, and uses multiplication by x^q−1 for C. For fixed A and g, compile the finite tables and normalize every input window by subtracting its minimum. With m=|W| the normalized exponents are at most g(m−1), even when the minimum is huge in binary. Powers of the fixed rational matrix for multiplication by x therefore have numerator and denominator bit lengths O_A(g m): write the matrix as a fixed integer matrix divided by a fixed positive integer and bound powers of the integer matrix. Apply this also to the normalized target x^{-min W}y if *supplied in normalized coordinates*. We do not claim that converting a separately supplied absolute target into this encoding is polynomial in the bit length of a potentially huge offset.

There are O_{A,g}(m) resulting columns and the telescopes have O_{A,g}(m) terms in total across all moves: the same-phase starts are disjoint and each of the finitely many phase-total vectors uses at most q paths. The tables determine a computable row-mass bound D. Rational Gaussian elimination finds a coefficient vector t after subtracting an integer anchor; it has polynomial bit complexity by standard minor bounds. If only the normalized rational target is supplied, clear a common denominator of the normalized linear system and use integer Smith or Hermite normal form to test existence of and produce an integer anchor. Rational linear programming tests and finds real feasibility after insetting an input box. These are explicit polynomial bit algorithms for fixed A,g, in the full input size including coefficients, bounds and target. No existence claim is made when the inset is empty and only the outer real box is feasible.

* For g=1 the only g-dense set is all phases, giving interval lifting for every A. If f is a product of distinct cyclotomic polynomials, then x^q=1, C=0, and coverage extends even to arbitrary finite masks without a gap restriction: same-phase differences are already relations and only finitely many phase-total tables are needed.
* If f has no root-of-unity ratio between distinct roots, T with any admissible q has a single Jordan block at each of its distinct eigenvalues (x is cyclic, and the powering map has nonzero derivative). Its minimal polynomial still has degree d, so B=A, giving lifting for each fixed g. A nonintegral rational example is f=X−3/2; no assumption of integrality is hidden in the proof.
* For f=(X−2)(X+2), take q=2. Then C=A, while either parity spans a proper line. The critical gap is 2. With the even backbone and rare odd sites 1 and 1+2t, the projected primitive relation has coefficients (−4^t,1). Thus the lower bound grows exponentially even with maximum adjacent gap 2.
* For f=(X−1)^2(X+1)^2 and q=2, the even backbone misses part of the unipotent image C. Rare odd sites 1,3,1+2t give primitive coefficients (t−1,−t,1). This is a different mechanism: all eigenvalues of T are 1.
* For f=(X−1)^2(X+1) and q=2, B is proper in A and C has dimension 1. Yet C is contained in x^rB for both phases. Hence every fixed g works, despite the same geometric phases as in the preceding example. This distinguishes the moving subspace C from a demand that each recurrent phase span all of A, and distinguishes the criterion from one depending only on the reduced spectrum.
