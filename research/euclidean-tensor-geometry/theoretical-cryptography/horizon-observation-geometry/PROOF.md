# Right-language geometry of finite-horizon arithmetic observations

## 1. The model and results

Fix a nonsingular integer matrix \(A\in\mathbb Z^{d\times d}\) with every complex eigenvalue outside the closed unit disk, and a full row rank integer matrix \(L\in\mathbb Z^{r\times d}\), \(1\le r\le d\). A word over a nonempty finite \(D\subset\mathbb Z^d\) acts on a carry by updating \(x\mapsto Ax+a\) on digit \(a\). Start at zero and accept if the final carry is in \(\ker L\). Write \(y(w)\) for the carry of a word starting from zero.

For \(p,n\ge0\), let \(S_D(p,n)\) be the number of distinct Boolean vectors of decisions on all suffixes of length at most \(n\) as the prefix ranges over words of length at most \(p\). Let \(S_D^+(p,n)\) use only suffix lengths \(1,\dots,n\). Adding the empty suffix gives
\[
 S_D^+(p,n)\le S_D(p,n)\le 2 S_D^+(p,n).
\]
Thus the logarithm measures the number of bits needed to encode a prefix's complete right-language behaviour on the specified horizon, not the number of possible carries.

Call an alphabet **rich** if it contains all integer digits in one fixed ball of sufficiently large radius, depending only on \(A,L\). For each \(n\ge1\) the items below give upper bounds for every fixed digit alphabet, and a matching type of lower bound or exact statement for every rich one. Constants throughout are fixed-data constants.

1. **Exact affine-flat description.** Form the finite family \(\mathcal C_n\) of distinct affine sets
\[
 F_w=\{x\in\mathbb R^d: LA^{|w|}x=-L y(w)\},
            \qquad |w|\le n .
\]
Count the distinct intersections of subfamilies of \(\mathcal C_n\) which contain an integer point, including the ambient space as the empty intersection. This number equals \(S_D(p,n)\) for rich \(D\) and all \(p\ge C_D(n+1)\). It is an upper bound for every \(D\) and every \(p\). The count remains exact if the family and comparisons both omit the empty suffix. Rational flats with no integer point do not enter the formula.
2. **Joint geometric volume.** Put \(R_j=LA^j\), and use normalized block rows \(U_j=(R_jR_j^\top)^{-1/2}R_j\) so \(U_jU_j^\top=I_r\). For a nonempty \(I\subset\{1,\ldots,n\}\) with \(|I|\le d\), stack the \(U_j\) to obtain \(U_I\); set
\[
 E_I=\operatorname{im}U_I,\quad \Lambda_I=U_I\mathbb Z^d,\quad
 K_I=E_I\cap\prod_{j\in I} B_r,\quad
 V_I=\frac{\operatorname{vol}_{E_I}(K_I)}{\det_{E_I}\Lambda_I},
\]
where \(B_r\) is the Euclidean unit ball. These are actual complete lattices in the image subspaces despite the square roots in the row normalization. Then for every \(D\)
\[
 S_D(p,n)\ll_D 1+\sum_{I,\ 1\le |I|\le d} V_I
          \ll_D \Bigl(1+\sum_{j=1}^n H_j\Bigr)^d,
 \qquad
 H_j=\frac{\sqrt{\det(R_jR_j^\top)}}{\gcd |\text{all }r\times r\text{ minors of }R_j|}.
 \tag{1}
\]
For rich \(D\) and \(p\ge C_D(n+1)\),
\[
 S_D(p,n)\gg_{A,L,d} \max_{I,\ 1\le |I|\le d}V_I .
 \tag{2}
\]
In particular the exact number of distinct **nonzero** residual rows when only suffixes of one prescribed length \(j\ge1\) are allowed is \(\Theta(H_j)\) for rich \(D\) and \(p\ge C_D(j+1)\). A nonzero residual row here means at least one suffix accepts. The single-length invariant \(H_j\) is the Euclidean length of the primitive Plücker vector of the rational row space of \(R_j\).
3. **Memory-growth trichotomy.** There are effectively computable \(\Gamma\ge1\) and an integer \(\delta\ge0\) with
\[
                       H_j\asymp \Gamma^j(1+j)^\delta .
 \tag{3}
\]
If \((\Gamma,\delta)=(1,0)\), the right languages even with arbitrary suffix lengths have bounded number for every \(D\), hence the language is regular. If \(\Gamma=1\) and \(\delta>0\), the counts in the stated linear prefix/suffix window grow at least as \(n^\delta\) for rich \(D\), and at most polynomially for every \(D\). If \(\Gamma>1\), they grow exponentially in \(n\) for rich \(D\), and have at most exponential growth for every \(D\). Thus for rich digits the bits for bounded-horizon right behaviour are respectively \(O(1)\), \(\Theta(\log n)\), or \(\Theta(n)\). This does not assign an exact polynomial degree or an exact exponential rate for the full profile of all suffix lengths, nor a streaming algorithm with those memory bounds across a varying split.

The distinction between an arbitrary fixed alphabet and an alphabet with enough digits is essential. For example, \(D=\{0\}\) always has a single prefix state. The result is for an integral expanding matrix, not arbitrary switches or one arbitrary alphabet's regularity.

## 2. A precise positioning lemma

Fix one integer representative of every coset of \(\mathbb Z^d/A\mathbb Z^d\), a finite set since \(A\) is nonsingular. Starting with any \(y\in\mathbb Z^d\), running the backward step \(y'\!=A^{-1}(y-a)\) with the representative \(a\) of its coset stays integral. For any real \(M>0\), whenever \(\|A^{-j}y\|_2\le M\) and \(j\ge1\), run \(j-1\) such steps. The last residual \(z\) satisfies
\[
 \|z\|_2\le \|A\|_2 M
       + \max_{\text{representatives }a}\|a\|_2
           \sum_{k=1}^{\infty}\|A^{-k}\|_2.
\]
The series is finite by expansion, even with Jordan blocks. Include a fixed ball of integer digits covering all such residuals and all the representatives. Then every such \(y\) has a representation of **exactly** \(j\) digits (take \(z\) as the first digit, then reverse the chosen representatives). For this same alphabet, every integer vector of norm \(\exp(O(n+1))\) is reachable in \(O(n+1)\) digits: take \(j\) a sufficiently large constant times \(n+1\) to force \(\|A^{-j}y\|\le M\). Leading zeros can pad a prefix without changing its carry. All constants can be increased once; no class-specific digits are needed as \(n\) varies.

In the other direction, for an arbitrary fixed \(D\) and any suffix \(w\) of length \(j\ge1\),
\[
 \|A^{-j}y(w)\|_2
   \le\max_{a\in D}\|a\|_2\cdot \sum_{k=1}^{\infty}\|A^{-k}\|_2=: B_D.
 \tag{4}
\]
We will use a constant-radius converse for the observation. If \(v\in R_j\mathbb Z^d\) and
\(\|(R_jR_j^\top)^{-1/2}v\|_2\le M_0\), take the real solution \(t\) of
\(R_jt=-v\) in \((\ker R_j)^\perp\), with \(\|t\|\le M_0\). Thus \(y_0=A^jt\) solves \(Ly_0=-v\). There exists an integer solution since \(v\in R_j\mathbb Z^d\subset L\mathbb Z^d\). The integer solutions are a translate of the fixed full lattice \(\mathbb Z^d\cap\ker L\) in \(\ker L\); one is within its covering radius of \(y_0\). This solution \(y\) has
\(\|A^{-j}y\|\le M_0+\|A^{-j}\|_2\operatorname{covrad}(\mathbb Z^d\cap\ker L)\).
Choose the alphabet in the first paragraph large enough for this bound (including all \(j\ge1\)). There is then a suffix of length \(j\) with \(Ly(w)=-v\), uniformly in the output value and \(j\). Later \(M_0\) will be a fixed dimension bound.

## 3. All feasible flats, not just all feasible carries

For \(x\in\mathbb Z^d\), its signature is equivalent to the family of affine sets \(F_w\) that contain it. The intersection \(F(x)\) of all those sets contains \(x\); the same family is exactly the collection of all \(F_w\) containing \(F(x)\). Thus the signature is determined by that flat, and different such flats give different signatures. Words with the same affine set merely repeat decision coordinates; this does not affect the count.

Conversely, let \(F\) be any intersection of these affine sets with an integer point. Its intersection with \(\mathbb Z^d\) is a coset of the full kernel lattice in that rational flat. Every \(F_w\) not containing \(F\) meets \(F\) along a proper rational affine subset or not at all. No finite union of such subsets covers its lattice coset. We need an integer point outside all of them with bit length \(O_D(n+1)\), simultaneously for every one of the finitely many flats.

All rows and constants defining a suffix affine set have absolute value at most \(\exp(O_D(n+1))\), by the fixed recurrence. The defining equations for \(F\) can be cut down to \(s\le d\) independent scalar equations, with the implied constants forced by consistency. Choose their invertible \(s\times s\) pivot minor. Setting free coordinates to zero gives a real rational solution with norm \(\exp(O_D(n+1))\) by Cramer's rule. For each free coordinate, choosing it to be the pivot determinant and each other free coordinate zero gives an integer homogeneous kernel vector with the same bound, again by the adjugate formula. These vectors span the real direction and generate a full sublattice there. Start from any integer point of \(F\) and subtract integer combinations of these vectors to reach within their parallelepiped diameter of the short real solution. We now have one short integer solution and a short integer spanning grid for the direction. This also handles rank \(0\), and the rank-\(d\) singleton needs no grid.

There are at most \(\sum_{j=0}^n |D|^j\) sets, at most exponential in \(n+1\). On the affine grid from the short solution with free coefficients from \(\{0,\ldots,M\}\), \(M\) the number of sets, any proper intersection can be excluded by avoiding a nonzero affine linear form on the coefficient space. The product of at most \(M\) such forms is nonzero and cannot vanish on the whole grid. To see this, induct on the number of variables using the one-variable bound on polynomial roots; each variable degree is at most \(M\). Thus some grid point has exactly the sets containing \(F\) in its signature. Its norm is still at most \(\exp(O_D(n+1))\). By §2 this point has a prefix of length \(\le C_D(n+1)\) for rich \(D\). This proves equality, and the proof with the empty suffix omitted is identical.

## 4. Simultaneous productive lengths and normalized covolume

For \(I\) as in the theorem, write \(s=\dim E_I\). The lattice assertion holds because \(U_I\) is an invertible blockwise real rescaling of the integer matrix with rows \(R_j\), \(j\in I\). Choose \(s\) independent columns of \(U_I\); each belongs to \(K_I\), since the \(U_j\) have operator norm one. Their integer span is a sublattice of \(\Lambda_I\) with covering radius at most \(d^{3/2}/2\) in the Euclidean norm of \(E_I\): round coefficients in the basis parallelepiped and use that each column has norm at most \(\sqrt{|I|}\). Consequently the Euclidean Voronoi cell of \(\Lambda_I\) sits inside \(bK_I\) for \(b=d^{3/2}/2\), because the Euclidean unit ball of \(E_I\) lies in \(K_I\). Tiling with these cells proves, for every constant \(R\ge0\),
\[
 \#(\Lambda_I\cap R K_I)\le (R+b)^s V_I,\qquad
 \#(\Lambda_I\cap (R+b)K_I)\ge R^s V_I .
 \tag{5}
\]
These comparisons do not require a lower bound on the angle between rows.

For the upper bound take a signature for nonempty suffixes. For each active length \(j\) (one which has an accepting suffix from this carry), its block value \(R_jx\) is among finitely many possible constants. Take a subset \(I\) of its active lengths whose row spaces span the sum of all active row spaces, adding a length only if it increases the rank. It has at most \(d\) members. Record this \(I\) and the normalized outputs \(U_I x\). Two states with the same record have the same \(R_jx\) on every length active for either state, since the active row spaces for both are in this common span. Each suffix's decision therefore agrees; the record determines the signature. For each recorded length, (4) gives \(\|U_jx\|\le B_D\). So there are \(O_D(V_I)\) possible outputs per \(I\) by (5), plus one all-reject signature. This proves the first upper bound for \(S_D^+\); the empty suffix costs at most a factor two.

For the lower bound fix any \(I\) and every \(v\in\Lambda_I\cap (1+b)K_I\). It has a short integer preimage. Indeed, \(v=U_Ix\) for some integer \(x\), and this is an integral affine system in the stacked coordinates \(R_jx\). Its prescribed entries have size \(\exp(O(n+1))\) since \(\|v_j\|\le 1+b\) and the reverse block scales have norm \(\|R_j\|\). Solving a set of independent rows and reducing modulo short homogeneous pivot vectors as in §3 gives an integer preimage of norm \(\exp(O(n+1))\). It is therefore reachable by a prefix of the bounded length. With \(M_0=1+b\) in §2, **every** block value \(R_jx\) for \(j\in I\) is realized by an accepting suffix of length exactly \(j\) at this point. Two distinct tuples disagree at at least one block; at that length the same suffix cannot accept both of them. By (5) at least \(V_I\) distinct signatures are witnessed. For a single length, each nonzero residual row is specified by its output value and two different productive values give distinct rows. Thus the same reasoning bounds it above and below by constants times \(V_{\{j\}}\).

For a single block the image space is \(\mathbb R^r\), and the determinant of the lattice \(R_j\mathbb Z^d\) is the positive gcd of its maximal minors (by Smith normal form). The determinant ratio after normalization gives \(V_{\{j\}}=\operatorname{vol}(B_r)H_j\); Cauchy–Binet gives \(H_j\) as the primitive Plücker norm. For general \(I\), a tuple in \(\Lambda_I\cap (1+b)K_I\) belongs blockwise to the analogous single-block lattice and ball. By (5) for single blocks this gives \(V_I\ll_d\prod_{j\in I}H_j\), proving the other inequality in (1).

One can display the two geometric effects in \(V_I\) explicitly. Let \(P_I\) be the orthogonal projection onto \((\ker U_I)^\perp\). The kernel is rational, and the determinant of \(P_I\mathbb Z^d\) in that complement is \(1/\det(\mathbb Z^d\cap\ker U_I)\). This follows by extending a primitive integral kernel basis to a basis of \(\mathbb Z^d\): the volume of the resulting unimodular parallelepiped factors into kernel volume and its projected transverse volume. Then
\[
 V_I\asymp_d
 \frac{\det(\mathbb Z^d\cap\ker U_I)}
      {\sqrt{\det{}^{+}(U_I U_I^\top)}} ,
 \tag{6}
\]
where the empty-basis lattice has determinant one and \(\det{}^+\) multiplies only the positive eigenvalues. In fact \(U_I\) restricted to the transverse space has that volume dilation; also \(B_{E_I}\subset K_I\subset\sqrt d B_{E_I}\). Thus both arithmetic kernel covolume and a small angle between different normalized output rows may matter. Formula (6) bounds actual distinguishable rows through (2), rather than only a real dimension or output range.

## 5. An all-place growth formula for the single-length profile

Write \(\omega\) for the wedge of the rows of \(L\), and let \(B=\bigwedge^r A^\top\) in the standard integral wedge coordinates (using columns for the transposed rows). Set \(\omega_j=B^j\omega\). The primitive norm satisfies
\[
 H_j=\|\omega_j\|_2\prod_{p\text{ prime}}\|\omega_j\|_p ,
 \tag{7}
\]
where the non-Archimedean norm is the maximum absolute value of the coordinates and \(|p|_p=p^{-1}\). In (7) the product is exactly the reciprocal of their positive integer gcd. Only finitely many primes vary: if \(p\nmid\det B\), \(B\) and \(B^{-1}\) preserve the integral \(p\)-adic box, hence \(\|\omega_j\|_p\) is constant. Include the fixed primes dividing the initial gcd as well if necessary.

At each relevant place split \(B\) over a finite local extension. Call an eigenvalue active when the projection of \(\omega\) to its generalized eigenspace is nonzero, and let \(\rho_v\) be the largest local absolute value among active eigenvalues. The projections are fixed and their norms are equivalent to the norm of the sum; comparisons in a local splitting field extend the original rational absolute value. On an active block write \(B=\lambda I+N\) with \(N\) nilpotent. At infinity the binomial formula gives
\(\|B^j\omega_\lambda\|\asymp |\lambda|^j(1+j)^{s_\lambda}\) for \(s_\lambda=\max\{k:N^k\omega_\lambda\ne0\}\), because the leading coefficient is nonzero in this fixed vector polynomial. At a finite place the powers of \(I+\lambda^{-1}N\) and their inverses are uniformly bounded for all integer exponents: all binomial coefficients for positive and negative integer exponents are integers, and there are finitely many fixed nilpotent terms. Thus the same norm there is \(\asymp|\lambda|_p^j\). Taking maxima over the fixed direct sums and multiplying (7) proves (3) with
\[
 \Gamma=\rho_\infty\prod_{p\mid\det B}\rho_p,\qquad
 \delta=\max_{\lambda\ {\rm active},\,|\lambda|=\rho_\infty}s_\lambda.
\]
These values are effectively computable by exact arithmetic with algebraic numbers, using the finitely many primes dividing \(\det B\) and local valuations. No bit-polynomial bound is asserted for this step. The inequality \(H_j\ge1\) for every \(j\) implies \(\Gamma\ge1\).

If (3) is bounded, the vectors \(\omega_j\) have finitely many primitive representatives, hence the row spaces \(E_j=(\ker R_j)^\perp\) take finitely many values. Every nonempty suffix that is active from \(x\) must have \(\|P_{E_j}x\|=\|U_jx\|\le B_D\) by (4). For a rational fixed \(E_j\) the projected integral lattice is a discrete full lattice in \(E_j\). Only finitely many of its points have that bound. The signature on all suffixes is consequently determined by finitely many capped projections (one for each \(E_j\)), plus the empty acceptance bit. This proves regularity without tracking an unbounded carry. Otherwise (1)–(3) show the polynomial/exponential alternatives with the stated richness and bounds.

## 6. Examples and scope

* \(A=\operatorname{diag}(2,-2)\), \(L=(1,1)\): the two projective lines repeat and \(H_j=\sqrt2\).
* \(A=\begin{pmatrix}2&1\\0&2\end{pmatrix}\), \(L=(1,0)\): the row is proportional to \((2,j)\), so \(H_j\asymp 1+j\), giving logarithmic bits. For consecutive \(I=\{j,j+1\}\), the sine of the angle is \(\asymp (1+j)^{-2}\), joint rank is two, and \(V_I\asymp (1+j)^2\). Thus a multi-length test can have more residuals than the largest single slice; the angular denominator in (6) is real.
* \(A=\operatorname{diag}(2,3)\), \(L=(1,1)\): \(H_j=\sqrt{2^{2j}+3^{2j}}\). Equal Archimedean expansion rates need not remove the exponential alternative: take \(A=\begin{pmatrix}3&-4\\4&3\end{pmatrix}\), \(L=(1,0)\). The two entries of \(R_j\) are, up to signs, the real and imaginary parts of \((3+4i)^j\). Their squared norm is \(25^j\), and the only possible common prime is 5. Reducing \(i\) to \(2\bmod5\) sends \(3+4i\) to \(1\), so the coefficients cannot both be divisible by 5. Hence \(H_j=5^j\) despite an isotropic real expansion.

All counts concern exact finite-word zero tests on an abstract integral recurrence. The richness threshold is fixed before varying the length budget. The lattice index and scalar height ideas are classical; the new claims are the integer-flat correspondence with linear-length reachable representatives, the joint normalized volume bounds, and their implication for the total horizon bit trichotomy.
