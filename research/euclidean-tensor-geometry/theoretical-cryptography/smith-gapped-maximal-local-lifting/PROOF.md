# Smith-gapped lifting through a monogenic maximal local order

Let \(R\) be a PID with fraction field \(K\). Let \(f(T)\in R[T]\) be a monic polynomial of degree \(m\ge1\), irreducible and separable over \(K\), and put \(E=R[T]/(f)\). Let \(N\in M_n(R)\) satisfy \(N^2=0\), let \(r=\operatorname{rank}_K N\), \(s=n-2r\), and write \(d_1\mid\cdots\mid d_r\) for the nonzero Smith factors. When \(r>0\), set \(q=d_r/d_1\); when \(r=0\), set \(q=1\). Divisors and their ratios can be chosen up to units throughout.

Say that the **gap places are maximal** if, for every prime \(\pi\mid q\), the completed algebra
\[
  E_\pi = \widehat R_\pi[T]/(f)
      = \prod_{\alpha} O_{\pi,\alpha}
\]
is a product of DVRs. Here \(\widehat R_\pi\) is the completion of \(R_{(\pi)}\), and the factors are finite over it. Write \(e_\alpha\) and \(f_\alpha\) for their ramification and residue degrees over \(\widehat R_\pi\), respectively, suppressing the place in the notation. This condition holds if \(f\bmod\pi\) is squarefree at every gap place. It can also hold at ramified places when the monogenic order is locally integrally closed. It imposes no maximality condition at primes dividing all \(d_i\) to the same order, or at additional primes in the discriminant.

**Theorem.** Under that hypothesis, \(f(B)=N\) has a solution in \(M_n(R)\) if and only if the following two conditions hold.

1. \(m\mid r\) and \(m\mid s\). Set \(\ell=r/m\).
2. For every \(\pi\mid q\), the sorted multiset of exponents
   \[
     \left\{v_\pi(d_i/d_1):1\le i\le r\right\}
   \]
   can be composed from the following blocks, using exactly \(\ell\) blocks of each factor type \(\alpha\). A block of type \(\alpha\) is specified by an integer \(a\ge0\), written \(a=e_\alpha h+b\) with \(0\le b<e_\alpha\); it contributes \(f_\alpha(e_\alpha-b)\) copies of \(h\) and \(f_\alpha b\) copies of \(h+1\).

In particular, in the unramified case \(e_\alpha=1\), one must assign \(f_\alpha\) identical exponents to each of the \(\ell\) copies of a factor of residue degree \(f_\alpha\), so that the desired total number at every exponent is attained. This is an exact packing criterion on degree sizes, not an approximation and not a condition merely on the sums of the exponents. The criterion is global on \(R\) even though the packs are chosen independently at the different primes. No class-group triviality for \(E\) is needed.

**Complexity boundary over \(\mathbb Z\).** For fixed \(m\), explicit entries of \(N\), and given prime support of \(q\), the unramified criterion is decidable in deterministic polynomial bit time, even without full finite-field factorizations of \(f\); the analogous conclusion in the locally maximal ramified case applies if the local type lists \((e_\alpha,f_\alpha)\) are given. When \(m\) varies, existence is NP-complete already on the following restricted explicit input class: \(n=2m\), \(N=\begin{pmatrix}0&D\\0&0\end{pmatrix}\) with \(D\) diagonal, and a supplied prime \(p\) of size \(O(m)\) such that all \(d_i\) are powers of \(p\), \(d_1=1\), \(f\) is 2-Eisenstein, and \(f\bmod p\) is squarefree. Polynomial input length in this assertion uses binary matrix entries. It does not say that the dense problem is strongly NP-hard under unary encoding.


There is also an exact **typed** local-global theorem: for an arbitrary polynomial \(f\), a fixed rational conjugacy class of preimages of a square-zero \(N\) has an integral representative if and only if it has integral representatives at all completed places in that same local class. Without the class condition this fails over \(\mathbb Z\) for every irreducible degree \(m\ge3\), even with an unramified gap. See §5.

## 1. Lattices from a square-zero target

Let \(U\) be the saturation of \(\operatorname{im}N\) and \(W=\ker N\). These are nested direct summands of \(R^n\). Take Smith bases of the injection \(R^n/W\to U\), extend within \(W\), and lift the other basis. This is the square-zero Smith similarity form: in spaces of ranks \(r,s,r\), \(N\) has just the block \(D\) in its top-right position. This normal form is classical. Any candidate \(B\) commutes with \(N=f(B)\), has upper block triangular shape, and its first and last diagonal blocks \(X,Z\) satisfy \(XD=DZ\). Preservation of the saturated image follows by multiplying a vector by a nonzero scalar to enter the ordinary image; preservation of the kernel follows from commutation. Let \(Y\) be the middle diagonal block. Necessarily \(f(X)=f(Y)=f(Z)=0\). Over \(K\), the actions on the first and middle blocks are modules over the field \(K[T]/(f)\); hence \(m\mid r,s\).

It is useful to write \(D_0=D/d_1\) when \(r>0\). Then \(XD_0=D_0Z\). In particular a solution gives an \(E\)-module lattice \(L_0\) of \(R\)-rank \(r\) with generic rank \(\ell\) over \(E\otimes_R K\), and a stable sublattice \(L_1=D_0R^r\). Their relative Smith exponents are those of \(D_0\). Conversely, starting with such a pair and bases can give \(X,Z\) with \(XD=DZ\); a remaining lifting question is whether the top-right block of \(f(B)\) can be exactly \(D\).

## 2. The integral top-right lift

Here \(f\) need only be monic and the base ring commutative, without a separability assumption. For a block triangular matrix with two diagonal blocks and off-diagonal block \(C\), the off-diagonal block of \(f(B)\) is the divided-difference operator
\[
 {\cal D}_f(X,Z)(C)
    =\sum_{k\ge1}f_k\sum_{i=0}^{k-1}X^i C Z^{k-1-i},
       \qquad f(T)=\sum_k f_kT^k.                                             \tag{1}
\]
This identity follows simply by counting the unique crossing between the two blocks in each product.

Use \(X\) given by multiplication by \(t\) on the free \(R\)-module \(E=R[T]/(f)\), and let \(U_0:E\to E\) be \(w\mapsto\lambda(w)\,1\), where \(\lambda\) is the coefficient of \(t^{m-1}\) in the unique monomial representative of degree less than \(m\). Then
\[
 {\cal D}_f(X,X)(U_0)=I.                                                      \tag{2}
\]
Indeed let \(\Xi\) be the polynomial divided difference \((f(x)-f(y))/(x-y)\) in \(E\otimes_R E\), \(x=t\otimes1,\ y=1\otimes t\). It is well-defined as a polynomial, not division in the quotient. Because \((x-y)\Xi=0\), one has \((1\otimes w)\Xi=(w\otimes1)\Xi\) for every \(w\in E\). Applying \(1\otimes\lambda\) gives the left side of (2) at \(w\). At \(w=1\), the coefficient of \(y^{m-1}\) in \(\Xi\) is \(1\) from the monic leading term, with none of the terms requiring reduction in \(y\). Thus the output is \(w\). This is the classical Bezoutian/Casimir identity in this coefficient pairing, recorded here explicitly for arbitrary commutative bases.

On the direct sum \(E^\ell\) the same identity is obtained by the direct sum of \(U_0\)'s, and it is unchanged by a simultaneous change of basis in \(X,U_0\). If \(X\) is of this type and \(XD=DZ\), take \(C=U_0 D\) in the chosen basis. For every term \(X^i C Z^{k-1-i}\), substitute \(D Z^j=X^j D\). Equation (2) shows
\[
 {\cal D}_f(X,Z)(C)=D.                                                       \tag{3}
\]
In particular no division by a derivative, different, or discriminant occurs in (3). The middle \(Y\) of rank \(s\) is constructed as a direct sum of \(s/m\) standard companions, with zero off-diagonal maps involving that middle block. Thus finding a suitable \(L_1\subset E^\ell=L_0\), with \(X\) always on a free ambient \(E\)-module, is sufficient for the desired matrix equation.

## 3. The local profile and its global realization

Fix a gap place \(\pi\) and first assume a solution exists. Complete the pair \(L_1\subset L_0\). By the product decomposition for \(E_\pi\), it splits into stable pairs over its DVR factors. Each end lattice over \(O_{\pi,\alpha}\) is finite free of rank \(\ell\): it is finitely generated and torsion-free over that DVR, and the \(K[T]/(f)\)-rank is \(\ell\) before extension of scalars, so the same rank holds at every fraction-field factor after extension. Use the DVR Smith form of the inclusion in each factor. In a factor of ramification \(e\) and residue degree \(f_{\rm res}\), with uniformizer \(\varpi\), a diagonal elementary divisor of exponent \(a\) gives the quotient \(O/(\varpi^a)\). The multiplicity of base-valuation exponents at least \(j\ge1\) in this quotient is the dimension over \(R/(\pi)\) of
\[
 \pi^{j-1}\big(O/(\varpi^a)\big) \big/ \pi^j\big(O/(\varpi^a)\big).
\]
Since \((\pi)=(\varpi^e)\), this dimension is
\[
   f_{\rm res}\max(0,\min(e,\ a-e(j-1))).
\]
This follows from filtering the successive ideals by powers of \(\varpi\), each successive quotient having residue dimension \(f_{\rm res}\). Taking differences, and including zeros up to rank \(ef_{\rm res}\), gives exactly the two adjacent levels stated in the theorem. Direct sums give the full packing condition.

Next assume the packing condition. Start with the global ambient lattice \(L_0=E^\ell\). For every gap place take the displayed product of complete DVRs, and for each factor choose the formal diagonal sublattice with the assigned elementary divisors \(\varpi_\alpha^{a}\). It has the desired completed base-relative Smith exponents. Let \(g=v_\pi(q)\). Each exponent \(a\) in a pack must satisfy \(a\le e_\alpha g\); otherwise the corresponding block has a nonzero multiplicity above \(g\). Hence each such sublattice contains \(\pi^g\) times its ambient module. Its image modulo \(\pi^g\) consequently defines an \(E/(\pi^g)\)-submodule of \(L_0/\pi^g L_0\). This uses only reduction of the completion: \(R/\pi^g\cong \widehat R_\pi/\pi^g\), and tensoring the finite free \(E\)-algebra commutes with that reduction.

Combine those images by CRT inside \(L_0/qL_0\) and pull back to \(L_0\). The resulting stable \(L_1\) contains \(qL_0\), and its completion at each gap place is precisely the prescribed sublattice (because that sublattice was also the full preimage of its reduction). At a non-gap place it equals the full completed ambient lattice, since \(q\) is a unit there. It is a full-rank free \(R\)-module; it need not be globally free over \(E\). Relative \(R\)-Smith form gives \(D_0\): the sorted exponent lists have just been recovered at every prime, and unique factorization gives the invariant factors up to units, which can be absorbed in the basis. In these bases multiplication by \(t\) gives \(XD_0=D_0Z\), hence \(XD=DZ\), with \(X\) conjugate over \(R\) to the standard free ambient action. Apply (3), add the middle block, and conjugate back to the input. If \(q\) is a unit the construction simply takes \(L_1=L_0\); if \(r=0\) only the middle block is needed.

For clarity, \(E_\pi\) has the stated product-of-DVR form whenever \(f\bmod\pi\) is squarefree: monic Hensel lifting separates the relatively prime factors in the complete base, and each resulting algebra is finite free with field residue and maximal ideal generated by \(\pi\). Every nonzero element is a \(\pi\)-power times a unit by separatedness for the \(\pi\)-adic topology; this gives a DVR. The residue degrees are the exact degrees of the irreducible factors modulo \(\pi\). This observation is not applied to nonmaximal ramified orders. For example \(f=T^2-8\) over \(\mathbb Z\) has nonmaximal completed order at 2; for \(D=\operatorname{diag}(1,4)\) the integral lift actually exists, as the matrices \(X=\begin{pmatrix}0&1\\8&0\end{pmatrix}\) and \(Z=D^{-1}XD\) are integral and (3) applies. The normalization of that order at 2 would give \(e=2,f_{\rm res}=1\), whose single block cannot have exponents \(0,2\). Substitution of normalization into the test for an arbitrary order is therefore not valid.

## 4. Fixed-degree decision and a variable-degree barrier

The integer algorithms here infer the Smith factors of \(N\) using standard exact polynomial-bit algorithms. They do not infer a supplied prime list by trial search or assert polynomial-time general integer factorization.

### 4.1. Fixed degree

Suppose that the prime support of \(q\) is supplied and these places are unramified by squarefree reduction. At a place \(p\), the counts \(m_j\) of irreducible factors of degree \(j\) in \(\bar f\) are computable without choosing those factors. For \(1\le t\le m\), put
\[
 h_t=\deg\gcd(\bar f,\,T^{p^t}-T).
\]
Because \(\bar f\) is squarefree, the elementary finite-field factorization of \(T^{p^t}-T\) gives \(h_t=\sum_{j\mid t}j m_j\), an invertible triangular recursion for these counts. Computing \(T^{p^t}\bmod\bar f\) by successive powering uses polynomial bit time in \(m,\log p\). For each base exponent bucket of desired size \(b_v\), choose nonnegative integers \(c_{v,j}\) with \(\sum_j j c_{v,j}=b_v\), and require \(\sum_v c_{v,j}=\ell m_j\). A dynamic program with cumulative item counts for the at most \(m\) sizes has at most \((r+1)^m\) states and at most \((r+1)^m\) candidate transitions per state and bucket. Thus for fixed \(m\) this is polynomial in the explicit input, and no full factorization of \(\bar f\) is needed for decision.

More generally, for given ramification and residue-degree types as in the theorem, traverse layers \(h=0,\ldots,v_p(q)\). At layer \(h\) choose, for each type \((e_\alpha,f_\alpha)\) and each remainder \(b=0,\ldots,e_\alpha-1\), how many of its as-yet unused blocks start with quotient \(h\) and remainder \(b\). They contribute the prescribed lower-level count at \(h\) plus a known carry count at \(h+1\). The state is the cumulative used number for each type, and the pending count from the previous layer. A fresh choice must make the current total \(b_h\) exact, and at the last layer the new pending count must be zero. Finish when every \(\ell\) copy of every type has been used. There are at most \(\sum_\alpha e_\alpha\le m\) choices of \((\alpha,b)\), and at most \(m\) type counts. All counts lie in \([0,r]\) and the number of layers is polynomial for binary explicit Smith factors. The deterministic running time is polynomial for fixed \(m\). This counts remaining cardinalities, not lattice ideal classes.

### 4.2. NP-completeness with one unramified gap prime

Membership on the restricted input class in the theorem follows from certifying a pack. The conditions on \(p,f,D\) are polynomial-time tests (trial primality is sufficient under \(p=O(m)\), and the power profiles and squarefree polynomial reduction are verified directly). The \(m_j\) of the previous paragraph and the single exponent profile are polynomial-bit computable even when \(m\) varies. A witness \(c_{v,j}\) verifies the packing condition. The complete criterion thus avoids assuming that every arbitrary integral matrix inverse has a short witness.

For hardness reduce from strongly NP-complete 3-PARTITION. Its \(3b\) sizes \(a_i\) satisfy \(T/4<a_i<T/2\) and sum to \(bT\). We take a polynomially bounded subfamily of these numerical inputs giving the same NP-hardness, so \(m=bT\) is polynomial in the source length. Choose an odd prime \(p>\max(m,3)\) of size \(O(m)\) by trial primality and Bertrand's postulate; this is polynomial time in the source size. For every degree \(a_i\) construct a monic irreducible polynomial of that degree over \(\mathbb F_p\) deterministically by Shoup's algorithm, which is polynomial in the degree and \(p\). For repeated occurrences of the same degree \(d\), translate the variable by distinct \(v\in\mathbb F_p\) in one such polynomial; changing \(v\) changes the coefficient of \(T^{d-1}\) by \(dv\). This keeps irreducibility and gives distinct factors since \(0<d<p\), with enough residues for all occurrences. Multiply all the factors to give the squarefree monic \(\bar f\) of degree \(m\).

Lift \(\bar f\) to a monic integer \(f\) with every nonleading coefficient even and its constant term \(2\bmod4\), by coefficient-wise CRT modulo \(4p\), taking small nonnegative representatives. This makes \(f\) 2-Eisenstein and globally irreducible, without changing the mod-\(p\) factorization. Create \(m\) diagonal Smith factors by setting \(d_i=p^v\) for exactly \(T\) entries at each \(v=0,\ldots,b-1\), with \(r=m,s=0\). The matrix entries are explicit and have \(O(b\log p)\) bits each. The one-place test has \(\ell=1\), one item per given \(a_i\), and \(b\) buckets each demanding size \(T\). The allowed size range ensures every bucket contains exactly three items. Hence the matrix has an integral solution exactly when the 3-PARTITION instance is yes. (The trivial \(b=1\) input is already yes; if no gap prime appears, no problematic condition is suppressed.) This proves the claimed many-one reduction.

The hardness is combinatorial even though \(f\) is irreducible in characteristic zero, and its finite-field degree data are easily computable. The positive and negative statements concern the integral matrix preimage problem; they do not address general integer factorization, repeated irreducible factors over the fraction field, or arbitrary nonmaximal local orders.

## 5. The exact local-global boundary is rational type

The preceding classification gives a particularly explicit local condition at maximal gap places. There is a more general gluing statement independent of those hypotheses. It explains why arbitrary untyped local existence, when one need not select compatible local branches of the spectrum, is not enough.

**Typed gluing theorem.** Let \(R,K,N\) be as before, but allow any \(f\in R[T]\) and impose no separability, irreducibility, or maximality assumption. Take \(B_0\in M_n(K)\) with \(f(B_0)=N\). There is a solution in \(M_n(R)\) conjugate to \(B_0\) over \(K\) if and only if for every finite prime \(\pi\) of \(R\) there is \(B_\pi\in M_n(\widehat R_\pi)\), with \(f(B_\pi)=N\), conjugate to \(B_0\) over \(K_\pi=\operatorname{Frac}(\widehat R_\pi)\). The local equation here is in the original coordinates of \(N\); the conjugacy is not merely agreement of characteristic polynomials. If \(R\) is a field this statement is immediate.

The forward direction follows by extension of scalars. Conversely, for each \(\pi\) choose a conjugator \(G_\pi\) with \(B_0G_\pi=G_\pi B_\pi\). Taking \(f\) of the intertwined actions gives \(NG_\pi=G_\pi N\). Hence each lattice \(L_\pi=G_\pi\widehat R_\pi^n\) in \(K_\pi^n\) is stable under \(B_0\), and \(N\) on \(L_\pi\) is integrally conjugate to the original \(N\) on \(\widehat R_\pi^n\). At all but finitely many primes, \(B_0\) is already integral and we simply take \(L_\pi=\widehat R_\pi^n\), irrespective of the choices of other witnesses. Enlarge a finite set \(S\) to contain every exceptional place.

To glue these lattices, choose \(d\ne0\) supported on \(S\) with sufficiently large exponents that
\[
               d\widehat R_\pi^n\ \subseteq\ L_\pi\
               \subseteq\ d^{-1}\widehat R_\pi^n
               \quad(\pi\in S).
\]
Existence follows by bounding both a basis matrix and its inverse over each DVR. The local lattices \(dL_\pi\) lie between \(d^2\) times the standard lattice and that lattice. Combine their images modulo the corresponding prime powers of \(d^2\) by CRT. The preimage \(M\subset R^n\) contains \(d^2R^n\), and \(L=d^{-1}M\subset K^n\) has the prescribed completions. More explicitly, a rational vector \(x\) belongs to \(L\) exactly when its image in \(K_\pi^n\) belongs to \(L_\pi\) at every prime \(\pi\): then \(dx\) is integral at all primes and satisfies the specified finite congruences. This uses that a fraction in a PID lies in \(R\) exactly when its valuations at all finite primes are nonnegative. Thus \(B_0\) preserves \(L\). The argument uses finitely many actual congruences and does not require the chosen local conjugators to have rational coordinates.

The full lattice \(L\) is free over \(R\). In any basis for \(L\), the matrix \(N_L\) representing the stable action of \(N\) satisfies \(N_L^2=0\). At every prime it has the same Smith valuations as \(N\), since there is a local conjugacy. The two matrices are then integrally similar: their fraction-field ranks coincide, their global Smith factors are fixed by those valuations, and their adapted square-zero similarity normal forms in §1 coincide. In the corresponding chosen basis for \(L\), \(B_0\) gives an integral matrix \(B\) with \(f(B)=N\). This basis change is defined over \(K\), as required. For outputs which are not square-zero the final implication from local conjugacy to integral conjugacy is not asserted.

**Untyped failure in every irreducible degree \(\boldsymbol{m\ge3}\).** Fix \(m\ge3\). Choose a monic irreducible \(g\in\mathbb F_3[T]\) of degree \(m-1\) and lift \(Tg(T)\) to an integer monic \(f\) that is 2-Eisenstein, by coefficient-wise CRT as in §4.2. Over \(\mathbb Q\), \(f\) is irreducible. Its reduction at \(3\) is squarefree with one simple linear factor and one irreducible factor of degree \(m-1\). Take \(r=m,s=0\), \(D=\operatorname{diag}(1,3,\ldots,3^{m-1})\) and square-zero \(N\) as in §1. The unique gap prime is \(3\), which is unramified for the order. The valuation levels there are all different and each bucket has size one. The block of size \(m-1>1\) cannot be placed, so there is no global integer solution.

Nevertheless a rational solution and solutions in every \(\mathbb Z_p\) exist. Over \(\mathbb Q\), and over \(\mathbb Z_p\) for \(p\ne3\), \(D\) is invertible, so use the companion \(X\), \(Z=D^{-1}XD\), and \(C=U_0D\) from (3). Over \(\mathbb Z_3\) lift the simple root \(0\bmod3\) to a root \(\lambda\) of \(f\) by Hensel's lemma; \(f'(\lambda)\) is a unit. The alternative branch
\[
                         B_3=\lambda I+f'(\lambda)^{-1}N
\]
satisfies \(f(B_3)=N\) exactly, because \(N^2=0\). This last solution uses just the linear local spectral branch. In contrast, every globally rational solution has one \(f^2\)-block, hence both local primary factors in its rational type at \(3\): the \(K[T]\)-module is annihilated by \(f^2\), and the rank of \(f(B)=N\) counts \(\deg f\) on each length-two primary block and zero on length-one blocks. Even without proving rational type uniqueness, the maximal-local necessity from §3 rules out a local integral lift with both factors that would have to be present by scalar extension of a rational solution. The typed gluing theorem therefore does not contradict this untyped counterexample.

For \(m=3\) one explicit choice is \(f=T^3+4T+6\), with \(Tg=T(T^2+1)\bmod3\), and \(D=(1,3,9)\). The previously proved degree-two criterion over \(\mathbb Z\) gives the untyped local-global principle for its square-zero outputs; a monic linear polynomial trivially lifts. Thus this failure for globally irreducible polynomials begins at degree three, even if all gap places are unramified.
