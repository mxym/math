# Stationary-law repair of almost-idempotent Markov matrices

## 1. Statements

For a finite row-stochastic matrix \(P\) on \(S\), write
\(\delta=\|P^2-P\|_{\infty\to\infty}\); this matrix operator norm is the largest row \(\ell^1\)-norm. Let \(\pi\) be any strictly positive stationary probability of \(P\). For \(1\le p<\infty\) put
\[
 \|D\|_{p,\pi}=\Big(\sum_{i\in S}\pi_i\|D_{i,\cdot}\|_1^p\Big)^{1/p},
 \qquad \|D\|_{\infty,\pi}=\|D\|_{\infty\to\infty}.
\]
For a partition \(\mathcal G\) of \(S\), the stochastic conditional expectation \(\Pi^\pi_{\mathcal G}\) has as row \(i\) the probability \(\pi\) conditioned on the part containing \(i\). It is an idempotent, stationary for the *same* \(\pi\), and reversible for that law.

**Theorem.** There are absolute \(c,C>0\) such that if \(\delta\le c\), there is a partition \(\mathcal G\) with
\[
              \|P-\Pi^\pi_{\mathcal G}\|_{1,\pi}\le C\delta .
                                                               \tag{1}
\]
This holds even when \(P\) is not reversible. The number of parts can be taken equal to the total algebraic multiplicity of the eigenvalues of \(P\) in \(\{z:|z-1|<1/2\}\). In particular for each \(1\le p<\infty\) the distance is at most \(2^{1-1/p}(C\delta)^{1/p}\), with the *same partition* for all \(p\).

For each finite \(p\) the exponent \(1/p\) is best possible, even for real symmetric stochastic matrices and uniform \(\pi\). For \(p=\infty\), the worst-case distance to a stochastic idempotent stationary for the same \(\pi\) tends to \(2\), the largest possible distance, as the maximum allowed defect tends to zero through positive values. This last statement still holds for symmetric stochastic matrices with uniform \(\pi\). An unconstrained positive idempotent which changes the stationary law can be far closer in the row supremum metric; that is a different problem.

The only structural theorem used in §2 is Kitaev, arXiv:2405.02434v2, Theorem 2.3 on ordinary finite-dimensional approximate \(C^*\)-algebras. We apply it directly in the diagonal algebra, not via a completely bounded factorization or any numerical validation protocol. Section 3 is an elementary standalone transfer for given stochastic factors. No efficiency claim for producing the factors from \(P\) is made. The sharp examples and dimension assertions are finite-state, with full support of \(\pi\).

## 2. A direct classical passage to positive retracts

We show that for all sufficiently small \(\delta\) one has stochastic matrices \(A\) of size \(|S|\times k\) and \(M\) of size \(k\times |S|\) such that
\[
 \|P-AM\|_{\infty\to\infty}+\|MA-I_k\|_{\infty\to\infty}=O(\delta),
                                                               \tag{2}
\]
with an absolute constant. In this section all norms are sup norms on vectors and the induced norms on linear maps. We work over the complexification when discussing an involution; a real matrix has the same operator norm over complex vectors as over real vectors, since each row norm is its sum of absolute values.

Let \(E\) be the idempotent obtained from \(P\) by the convergent central-binomial functional calculus
\[
 E=\tfrac12\left[I+(2P-I)(I+4(P^2-P))^{-1/2}\right].
\]
For \(0\le\delta\le1/64\), \(a:=\|E-P\|\le6\delta\), by the usual series bound \(\tfrac32[(1-4\delta)^{-1/2}-1]\). The map \(E\) is real, \(E1=1\), and commutes with \(P\), by the power series formula. Set \(\mathcal A=E\mathbb C^S\) with complex conjugation, its inherited sup norm, and product \(x\star y=E(xy)\), with \(xy\) denoting pointwise multiplication. The product is exactly commutative, has exact unit 1, and obeys the involution relation. Each \(x\in\mathcal A\) satisfies \(\|Px-x\|\le a\|x\|\).

Here is an elementary verification of the other axioms of Kitaev's Definition 2.1, with error \(O(\delta)\) independent of the dimension. We may use vectors \(x,y,z\in\mathcal A\) of norm at most 1. The product norm bound is \(1+a\). For \(\|x\|=1\), at a coordinate where \(|x_i|=1\), positivity and Jensen give \(P(|x|^2)_i\ge |(Px)_i|^2\ge(1-a)^2\), hence \(\|x^*\star x\|\ge(1-a)^2-a\ge1-3a\).

For associativity put \(V_x=P(|x|^2)-|Px|^2\ge0\). Then
\[
 \|PV_x\|\le
       \|(P^2-P)|x|^2\|+\|P(|x|^2-|Px|^2)\|\le\delta+2a.
\]
For a probability row, the covariance bound
\(|P(xy)-(Px)(Py)|\le (V_x V_y)^{1/2}\) is pointwise Cauchy–Schwarz (it also holds for the product without a conjugate). Multiplying by \(z\) and applying \(P\) again gives norm at most \(\sqrt{\|PV_x\|\|PV_y\|}\). Also \(\|(Px)(Py)-xy\|\le2a\). Thus \(\|P[(P(xy)-xy)z]\|\le\delta+4a\). Replacing both occurrences of \(P\) in this expression by \(E\) changes it by \(O(a)\), by the product and operator norm bounds. Subtracting the corresponding estimate on the other pair gives \(\|(x\star y)\star z -x\star(y\star z)\|=O(\delta)\). The axioms thus hold with error \(O(\delta)\) and no matrix-amplification argument.

Theorem 2.3 of Kitaev gives a finite-dimensional \(C^*\)-algebra \(\mathcal B\) and an \(O(\delta)\)-isomorphism \(v:\mathcal B\to\mathcal A\), in his Definition 2.2. This is a bijective complex linear map preserving the involution exactly, with multiplicativity error \(O(\delta)\), unit error \(O(\delta)\), and norm distortion between \(1-O(\delta)\) and \(1+O(\delta)\). Since \(\star\) is commutative, \(\mathcal B\) must be commutative for sufficiently small \(\delta\): if it had a simple matrix summand of size at least two, choose a pair of norm-one matrices in that summand whose commutator has norm 2. Their image commutator under \(\star\) is zero, so approximate multiplicativity would give image norm \(O(\delta)\) for the original commutator, contradicting the norm lower bound. Thus \(\mathcal B\cong\mathbb C^k\) as a \(C^*\)-algebra, for \(k=\dim\mathcal A\).

With that identification put \(w=v^{-1}E:\mathbb C^S\to\mathbb C^k\). Both \(v\) and \(w\) restrict to real matrices on the real self-adjoint subspaces. We have \(vw=E,\ wv=I_k\), norm at most \(1+O(\delta)\) for both, and \(\|v1-1\|,\|w1-1\|=O(\delta)\); for \(w\) use \(E1=1\) and the norm of \(v^{-1}\). A real row of sum \(s\) with \(|s-1|\le q\) and norm at most \(1+q\) has negative mass at most \(q\). For \(q<1\), replacing that row by the normalized positive part changes it in \(\ell^1\) by at most \(3q\): its positive mass is \(s\) plus its negative mass. Applying this rowwise to \(v\) and \(w\) gives stochastic matrices \(A,M\), respectively, within \(O(\delta)\). The exact relations for \(v,w\) and \(\|P-E\|\le6\delta\) now give (2). In particular all norm changes and factor sizes have been specified without an application of the noncommutative diagonal construction.

Because \(E\) commutes with \(P\), \(P\) splits over the image and kernel of \(E\). On the image, \(\|P-I\|\le a\); on the kernel, \(\|P\|\le a\), with the inherited sup norms. If \(a<1/2\) these two blocks lie in disjoint spectral disks about 1 and 0, respectively. Thus \(k\) is the stated algebraic multiplicity.

## 3. Hardening by stationarity, without a square-root loss

The following quantitative step does not require §2 or reversibility. Suppose \(P,A,M\) are stochastic, \(\pi P=\pi\), and put
\[
 u=\|P-AM\|_{\infty\to\infty},\qquad v_0=\|MA-I_k\|_{\infty\to\infty}<1.
\]
Choose \(g(i)\) attaining \(\max_j A_{ij}\) with a fixed tie convention, and \(G_j=\{i:g(i)=j\}\). The \(j\)-th row of \(MA\) is a probability, so
\[
             \sum_i M_{ji}(1-A_{ij})=1-(MA)_{jj}\le v_0/2 .
                                                               \tag{3}
\]
For \(i\notin G_j\), \(A_{ij}\le1/2\), including ties. Hence \(M_j(G_j^c)\le v_0\) and each \(G_j\) is nonempty. Form \(N_j\) by conditioning \(M_j\) on \(G_j\), so \(\|N-M\|_{\infty\to\infty}\le2v_0\). Let \(B\) be the deterministic encoder with row \(i\) the point mass at \(g(i)\).

The crucial average error of \(B\) is controlled by stationarity. With \(f(i)=1-\max_j A_{ij}\in[0,1]\), (3) gives \(\mathbb E_{\pi AM} f\le v_0/2\) by taking the mixture over the intermediate row index. Since \(\|\pi AM-\pi\|_1\le u\), the mass-one expectation difference is at most \(u/2\). Thus
\[
            \|A-B\|_{1,\pi}=2\mathbb E_\pi f\le u+v_0.
\]
It follows that \(\|P-BN\|_{1,\pi}\le 2u+3v_0\): compare \(P\) to \(AM\), then \(BM\), then \(BN\); multiplication on the right by a stochastic matrix contracts row \(\ell^1\). The idempotent \(BN\) has range distributions \(N_j\), supported on their respective parts. It need not preserve \(\pi\).

To impose the original stationary law, replace \(N_j\) by \(\pi\) conditioned on \(G_j\). This costs exactly
\[
 \|BN-\Pi^\pi_{\mathcal G}\|_{1,\pi}
      =\sum_j \|\pi(G_j)N_j-\pi|_{G_j}\|_1
      =\|\pi BN-\pi\|_1 \le 2u+3v_0.
                                                               \tag{4}
\]
The middle identity uses disjoint supports, and the last inequality uses \(\pi P=\pi\). We obtain the explicit transfer bound \(4u+6v_0\). Strict positivity of \(\pi\) ensures every nonempty part has positive mass. Equations (2)–(4) prove (1) with exactly \(k\) nonempty parts. Finally, \(\|P_i-\Pi^\pi_i\|_1\le2\) for each row, and \(x^p\le2^{p-1}x\) for \(0\le x\le2\), giving the claimed simultaneous \(p\)-bounds.

This averaging is not a uniform rowwise hardening. Uniform row repair to an arbitrary stochastic idempotent is known to incur a square-root loss in general; the average here avoids that loss because latent ambiguity is rare at stationarity.

## 4. A symmetric bridge: sharpness and a maximal supremum obstruction

We use the usual finite Markov fact that a stochastic idempotent preserving a strictly positive law \(\pi\) is precisely a partition expectation \(\Pi^\pi_{\mathcal G}\). For completeness every row of an idempotent is a stationary probability. A stationary probability of a finite chain is supported on the recurrent classes (the restriction of any initial distribution to the transient states tends to zero under iteration), and the strictly positive \(\pi\) excludes transient states. Each recurrent class is closed and irreducible, with a unique stationary probability, namely its normalized restriction of \(\pi\). Thus all the rows within each class agree with that distribution. This proves the stated characterization without assuming reversibility.

Let \(S\) consist of \(k\ge2\) disjoint sets \(A_j\) of equal size \(m\ge2\) and a single state \(o\). Put \(a=1/(km)\), let \(U_j\) be uniform on \(A_j\), and \(U=\frac1k\sum_jU_j\). Define a stochastic matrix by
\[
              P_i=(1-a)U_j+a\delta_o\quad(i\in A_j),
                 \qquad  P_o=U .
                                                               \tag{5}
\]
It is symmetric, since every transition between \(o\) and any other state has weight \(a\); thus its stationary law \(\pi\) is uniform. Its defect is exactly \(2a\), attained at \(o\) where \(P_o^2-P_o=a(\delta_o-U)\) (the notation means the \(o\)-th row of \(P^2-P\)). At \(i\in A_j\) the defect is
\((a^2-a)U_j+aU-a^2\delta_o\). Since \(a\le1-1/k\), its norm is \(2a(1-1/k)\le2a\).

For two probability rows \(x,y\), call \(\sum_\ell\min(x_\ell,y_\ell)\) their overlap. Their \(\ell^1\)-distance is twice one minus this overlap. Consider any stationary-law partition repair, and its part \(B\) containing \(o\). Let \(l\) be the number of distinct \(A_j\)'s met by \(B\). If \(l=0\), the overlap in row \(o\) is zero. If \(l\ge1\), the overlap in row \(o\) is at most \(l/k\), since its mass on those \(l\) original groups is \(l/k\). For each \(j\) met by \(B\) choose a row \(i\in A_j\cap B\); its overlap with \(U_B\) is at most \(|A_j\cap B|/|B|+a\), counting the possible mass at \(o\). For some \(j\) this is at most \(1/l+a\). Therefore the largest guaranteed overlap among *all* rows is bounded above by
\[
                  \max_{1\le l\le k}\min\{l/k,1/l+a\}
                 \le k^{-1/2}+a.                            \tag{6}
\]
For the last step, either \(l\le\sqrt{k}\) or \(l\ge\sqrt{k}\). Taking \(k\to\infty\) yields row-supremum distance at least \(2-o(1)\) while the defect \(2/(km)\to0\). Because distances are at most 2, this proves the maximal asymptotic obstruction.

For \(k=2\), the max in (6) before its last bound is at most \(1/2+a\). Thus some row has distance at least \(1-2a\), and its stationary mass is \(1/(2m+1)\). With \(\delta=1/m\), this gives for each finite \(p\) a lower bound \((1-1/m)(2m+1)^{-1/p}\) under every stationary-law partition repair. It establishes the optimal exponent in all the finite weighted row metrics. The \(p=\infty\) and finite \(p\) cases use the same bridge construction but different regimes of \(k,m\).

## 5. Exact scope and antecedents

The need for a linear stationary-law correction is distinct from the unconstrained square-root question. Kitaev's Theorem 2.3 is the essential earlier structural theorem used in §2. The public almost-idempotent stochastic-maps note already has a positive approximate retract in its §4 and a subsequent unconstrained square-root repair. The direct diagonal argument in §2 derives the retract from the ordinary approximate algebra result with elementary covariance and row clipping. Sections 3–4 are the weighted stationary-law transfer and sharp metric distinction. We do not claim the existence of a positive approximate retract as a new conclusion, solve a quantum analogue, or assume a result on trace-preserving rounding in the row supremum metric. See UPSTREAM.md for the explicit overlap.
