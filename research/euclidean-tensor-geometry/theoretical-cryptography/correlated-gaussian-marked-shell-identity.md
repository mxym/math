# Arithmetic specialization and a finite shell certificate for correlated lattice-Gaussian forward laws

The previous algebraic-nome identity theorem dealt with independent one-dimensional Gaussian factors. A fully correlated rational quadratic form is different: it need not split into one-dimensional factors and has no general sign-multiset signature. Nevertheless exact equality at one algebraic base can still be reduced to a finite condition. The condition is an explicit bound on a **marked shell series**, obtained from the congruence level of one common lattice. It applies to arbitrary ranks and rational affine centers and needs no numerical evaluation of theta values.

## 1. Statement

Let \(G\) be a given finite abelian group. For \(i=1,2\) the input consists of a rational positive definite quadratic form \(Q_i\) on \(\mathbb R^{d_i}\), a given \(c_i\in\mathbb Q^{d_i}\), an additive map \(A_i:\mathbb Z^{d_i}\to G\), and \(b_i\in G\). The known forward law is that of \(Y_i=A_i x_i+b_i\), where
\[
            \Pr[x_i=x]\ \propto\ z^{Q_i(x+c_i)},\qquad
            x\in\mathbb Z^{d_i},\quad 0<z<1.
\tag{1}
\]
Both laws use the same base \(z\). All inputs describe the law; no samples or inference are involved. The theorem includes correlated canonical Gaussian coefficient laws from specified rational forms in a chosen lattice basis.

Choose a positive integer \(D\) clearing the denominators of the coefficients of all \(Q_i(x)\) and \(Q_i(x+c_i)\), and put \(E_i(x)=D Q_i(x+c_i)\in\mathbb Z_{\ge0}\). Write \(B_i\) for the symmetric integer matrix with even diagonal such that \(D Q_i(x)=x^{\mathsf T} B_i x/2\). Choose \(M\) divisible by the exponent of \(G\) and by all coordinate denominators of the \(c_i\). Set \(r=d_1+d_2\) rounded up to the next even integer if needed, \(k=r/2\), and let
\[
 \mathcal B=M^2(B_1\oplus B_2)
       \quad\text{with a final block }(2)\text{ if }d_1+d_2\text{ is odd}.
\]
Take \(N=2\det\mathcal B\) and \(J=\lfloor kN^3/12\rfloor\). Ranks \(d_i\ge1\) are understood; deterministic laws can be represented in rank one with the zero map. Define integer formal series
\[
 T_{i,y}(w)=\sum_{A_i x+b_i=y} w^{E_i(x)},\qquad
 T_i(w)=\sum_{x\in\mathbb Z^{d_i}}w^{E_i(x)}.
\tag{2}
\]
Each coefficient is finite by positive definiteness.

**Theorem.**
1. At a common algebraic \(z\in(0,1)\), equality of the two laws is equivalent to equality at **every** real base in \((0,1)\).
2. The latter equality is equivalent to requiring, for each label \(y\in G\),
\[
       [w^j]\bigl(T_{1,y}T_2-T_{2,y}T_1\bigr)=0
                         \qquad(0\le j\le J).
\tag{3}
\]
Thus the theorem gives a finite, entirely integer decision procedure using only the supplied forms and maps. It does not require looping over all labels of \(G\): retain only the labels that actually occur in the truncated marked shell arrays. There is **no** polynomial bit-time guarantee for the cutoff or coefficient enumeration.
3. If the laws are not functionally equal, the set of real bases where they agree consists of at most \(2 k N^3\) transcendental values.

More generally, for finitely many such specified laws with a common base, an arbitrary polynomial relation with algebraic coefficients in selected point probabilities and Fourier values holds at one algebraic \(z\in(0,1)\) if and only if it holds as a function of \(z\). In particular, each point mass at an algebraic base is either transcendental or a rational constant across all bases, equal to its frequency among the minimum-energy integer points. For a centered input \(c_i=0\) with more than one possible output, every positive point mass is in the transcendental case. (Unattained labels still have zero mass.)

## 2. The cross difference is one coset theta form

Write \(w=z^{1/D}\), and use \(w=e^{2\pi i\tau}\) with \(\tau\) on the positive imaginary axis. Let \(Q= DQ_1\oplus DQ_2\), and if padding was needed, give the extra coordinate energy \(t^2\). The auxiliary positive definite even lattice is
\(\Lambda=M\mathbb Z^{d_1+d_2}\), with an extra \(\mathbb Z\) coordinate of bilinear norm \(2\) in the padded case. Thus \(\mathcal B\) is its integral even Gram matrix. Every point of
\[
        (c_1,c_2)+\mathbb Z^{d_1+d_2},
\]
with any integer auxiliary coordinate if used, lies in the integral dual \(\Lambda^\vee\): the multiplication by \(M\) clears the center denominators in pairing with the lattice. Both this affine set and the forward labels are constant in membership or value, respectively, under translation by \(\Lambda\). The exponent \(Q\) is integral on the affine set by the choice of \(D\). For any \(y\) attach the coefficient \(1_{A_1 x_1+b_1=y}-1_{A_2 x_2+b_2=y}\), evaluating the fixed target label only in this supplied mathematical specification. The theta sum with that weight is
\[
                   F_y(\tau)=
 \begin{cases}
 T_{1,y}(w)T_2(w)-T_{2,y}(w)T_1(w), & r=d_1+d_2,\\
 \bigl(\sum_{t\in\mathbb Z}w^{t^2}\bigr)
      \bigl(T_{1,y}(w)T_2(w)-T_{2,y}(w)T_1(w)\bigr), & r=d_1+d_2+1.
 \end{cases}
\tag{4}
\]
In the padded case the new factor has constant coefficient 1 and is strictly positive for \(w\in(0,1)\). It changes neither the order of vanishing in the shell series nor the equality problem.

We use the classical weight-\(r/2\) transformation law of the vector of coset theta series of a positive definite even lattice, indexed by \(\Lambda^\vee/\Lambda\). For clarity, under translation \(T:\tau\mapsto\tau+1\) the weight-adjusted action is diagonal with the roots of unity determined by the coset quadratic values; under inversion \(S:\tau\mapsto-1/\tau\), Poisson summation gives the finite Fourier matrix of the discriminant pairing times an eighth root of unity. In particular all transformation coefficients are algebraic. The weight-adjusted action is the Weil representation (or its inverse pairing convention, which has the same kernel). For an even-rank lattice and any multiple of its level it is trivial on the corresponding principal congruence subgroup; see [Strömberg, *Weil representations associated with finite quadratic modules*, Lemma 5.5](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/stromberg.pdf). The level divides \(N\): in the lattice basis the dual points have coordinates \(\mathcal B^{-1}v\), \(v\in\mathbb Z^r\), and \(N\mathcal B^{-1}=2\operatorname{adj}(\mathcal B)\) is integral even, so all dual quadratic values multiplied by \(N\) are integers.

Since (4) is a linear combination of entries of this one theta vector, \(F_y\) is a weight-\(k\) form invariant under the weight-\(k\) slash action of \(\Gamma(N)\). For every \(\gamma\in\mathrm{SL}_2(\mathbb Z)\), the translated \(F_y|_k\gamma\) is again a linear combination with algebraic coefficients of those same coset series. It is holomorphic on the upper half-plane and has only nonnegative powers of \(w^{1/N}\) at infinity. This use of the whole discriminant vector is why merely treating the conditional shell series as a scalar theta series would not suffice.

## 3. A modular norm controls equality, exceptional points, and the cutoff

For a fixed label \(y\), take \(I=[\mathrm{SL}_2(\mathbb Z):\Gamma(N)]\). Let \(\Delta\) be the usual discriminant form of weight 12 with expansion \(w+O(w^2)\) and no zero in the upper half-plane. Set
\[
                 \mathcal N_y(\tau)=
             \prod_{\gamma\in\Gamma(N)\backslash\mathrm{SL}_2(\mathbb Z)}
                \frac{(F_y|_k\gamma)(\tau)^{12}}{\Delta(\tau)^k}.
\tag{5}
\]
This expression is independent of the choice of left-coset representatives. It is invariant under precomposition by the full modular group, since the factors are the translates of the weight-zero quotient \(F_y^{12}/\Delta^k\). It is holomorphic on the upper half-plane, and has a Laurent expansion at infinity with algebraic coefficients and pole order at most \(kI\). Invariance under \(\tau\mapsto\tau+1\) gives ordinary integral exponents in that expansion. As in the [rank-one specialization argument](algebraic-nome-gaussian-forward-identity.md), subtract the principal part with powers of \(j=w^{-1}+744+\cdots\); the holomorphic remainder on the compact modular curve is constant. Thus \(\mathcal N_y=P_y(j)\) for a polynomial over \(\overline{\mathbb Q}\) of degree at most \(kI\). It is nonzero if \(F_y\not\equiv0\).

At a real algebraic \(z\) the modular nome \(w=z^{1/D}\) is algebraic. The [Mahler–Manin theorem](https://link.springer.com/article/10.1007/s002220050044), or the implication of [Nesterenko's Theorem 1](https://www.mathnet.ru/links/14cb2e3131de83d7fbb9a1cd521d43f3/sm158_eng.pdf), makes \(j(\tau)\) transcendental there. If \(F_y(\tau)=0\), the factor at the identity coset in (5) shows \(P_y(j(\tau))=0\), so \(F_y\equiv0\). The original normalizers \(T_i(w)\) are strictly positive for real \(0<w<1\), so equality at that base forces all the \(F_y\)'s to vanish identically. This proves part 1. If \(F_y\not\equiv0\) for some \(y\), any real collision has \(j(\tau)\) among at most \(kI\) roots. The positive imaginary axis sees at most two preimages of each \(j\)-value (one in the standard fundamental domain, the other obtained by inversion). This proves the exceptional count.

For the finite cutoff, denote the smallest nonzero integral \(w\)-exponent of \(F_y\), if it exists, by \(u\). The contribution at the identity coset in (5) has order \(12u-k\), and every other contribution is of order at least \(-k\). Therefore \(\mathcal N_y\) has order at least \(12u-kI\). If \(u>kI/12\), a nonzero polynomial in \(j\) would have positive order at the cusp, which is impossible. We can use \(I\le N^3\) without factoring \(N\): the image modulo \(N\) has at most \(N^2\) choices of unimodular first column, and, for each first column, determinant 1 is one surjective linear constraint on the \(N^2\) second columns, with a fiber of size \(N\). Thus a nonzero \(F_y\) has a coefficient by \(J\). With (4) this proves (3) and the bound in part 3. To carry out the finite test, enumerate only \(x\) with \(E_i(x)\le J\), which is bounded effectively using positive definiteness and the supplied rational inverse form. Then multiply the arrays through degree \(J\), keeping only labels actually present. A small \(J\) is not assumed.

## 4. Polynomial relations and scope

The identical argument works for a polynomial in selected quotient probabilities and Fourier values from any finite list of such laws. First clear all denominator powers of the \(T_i(w)\): for each law choose the maximum number of its normalized factors used in a monomial, and multiply every term by the missing copies of its unmarked normalizer. The resulting numerator is a combination of coset theta series on the **same** product lattice for all terms, because each term now has the same number of factors of each lattice. Fourier phase weights are roots of unity, so the coefficients are algebraic. Make the total rank even by one further unary factor if needed. Apply (5) and the transcendental \(j\) property; the real denominators are positive. This proves the polynomial-relation assertion.

For the point-mass consequence, any algebraic value at an algebraic base forces the point mass function to be constant. Its limit at the small-nome end is the fraction of the finite minimum-energy set carrying that label, so the constant is rational. In the centered case, as \(z\downarrow0\) the unique energy minimum is the zero integer vector. The limiting law is the point mass at \(b_i\), whereas every label in \(b_i+\operatorname{im}(A_i)\) has strictly positive mass at every finite positive \(z\). If the image has at least two values, the point mass function at each attained label is nonconstant: at \(b_i\) it approaches 1, elsewhere it approaches 0. Apply the relation result to equality with any algebraic constant. The centered hypothesis matters: in rank one a rational half-integer center yields an exactly uniform parity law by reflection for all \(z\).

This builds on the fixed-base modular argument for independent unary columns, and uses ordinary vector-valued theta transformation and a modular norm, not a new theorem on transcendence or on isometry of lattices. Equation (3) is a marked, cross-normalized shell certificate. It is not a claim that the unmarked shell spectrum determines a lattice or that equivalent specifications have the same quadratic form; for example, any independent unmarked Gaussian component cancels in the normalized output. No claim of efficient general shell counting, arbitrary irrational forms or centers, unrelated bases, generation of samples, or a cryptographic procedure is made.
