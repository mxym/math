# Exact bounded-quotient simulation over finite Witt rings

The preceding [Witt-phase extension](FactorWittFieldSimulation.md) kept the register alphabet and the quadratic core over a field. Here both can instead be the full finite unramified Witt ring
\[
                    R=W_\ell(K),\qquad K=\mathbb F_{p^a}
\]
for fixed prime \(p\) and fixed length \(\ell\), with \(a\) variable and a polynomial basis for \(K\) supplied. Use the primitive additive character \(\Psi(x)=\exp(2\pi i\,\Theta(x)/p^\ell)\), where \(\Theta\) is the Witt trace to \(\mathbb Z/p^\ell\mathbb Z\). A register has \(|R|=p^{a\ell}\) labels.

Allow invertible \(R\)-affine basis permutations, ordinary \(R\)-polynomial diagonal phases of fixed degree evaluated under \(\Psi\), and the normalized one-register Fourier with entries \(|R|^{-1/2}\Psi(xy)\) and its inverse. With the ordinary \(R\)-polynomial path decomposition
\[
       P(t)=Q(t)+G(Lt),\qquad \deg Q\le2,
\tag{1}
\]
where the number of active \(R\)-linear forms in \(L\) is bounded by a fixed constant, there is a deterministic exact polynomial-bit-time algorithm for a requested basis amplitude, terminal affine **whole-ring label** event, and normalized trace when (1) is supplied for the trace paths. Gate count, Fourier count, and size of the quadratic core need not be fixed. One may equivalently supply a row-span certificate generating the active forms by a bounded number of \(R\)-linear forms. The output is in \(\mathbb Q(\zeta_{p^\ell},\sqrt p)\). This result includes \(p=2\); no division by two as a ring unit will be assumed.

The method uses familiar ingredients of unramified local-ring algebra and Artin--Schreier--Witt counting. The issue addressed here is how to combine arbitrary many quadratic blocks and affine **torsion** constraints without producing a point-counting problem of growing dimension or degree. This is a restricted exact simulation theorem, not a general circuit simulation or a new zeta algorithm.

## 1. Ring path sums, constraints, and repeated parameters

The finite ring \(R\) is unramified with uniformizer \(p\), ideals \(p^jR\), and residue \(K\); see [the standard Witt construction](https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/Hazewinkel-Witt.pdf). All ring arithmetic for fixed \(p,\ell\) is polynomial time in \(a\) from the fixed Witt formulas. Valuation is the number of initial zero Witt coordinates; a divisible known constant can be divided by \(p^j\) using fixed shifts and inverse residue Frobenius. The latter is finite field exponentiation on a **known constant**. Units are inverted by residue inversion and lifting. If \(x=p^j x_0\ne0\) with \(x_0\) a unit, choose \(y\) so that \(\operatorname{Tr}_{K/\mathbb F_p}(\bar x_0\bar y)\ne0\). Then \(\Theta(xy)\) is nonzero modulo \(p^{j+1}\). Thus \(\Psi(xy)\) is a perfect additive pairing, proving Fourier unitarity and the ordinary character orthogonality used below. Orthogonality also holds on any quotient \(R/p^kR=W_k(K)\) with its primitive trace character \(\Psi_k\).

As in the field case, a Fourier updates a register by a fresh uniform label and introduces a bilinear signed phase; other gates preserve affine path labels. With \(h\) Fourier gates the common normalization is \(|R|^{-h/2}\), and the final label is \(R\)-affine in the path variables. To calculate a probability, pair paths and impose equality of their output labels in the desired affine event. The nonlinear part of the doubled path sum depends on at most twice the original number of active forms. For trace the input basis word is part of the path, the output is equated to it, and normalization includes the dimension of the work space. Formal (1) can be checked by collecting polynomial coefficients at fixed degree, or obtained by pulling every designated active gate form through the affine path maps.

Use Smith elimination over \(R\) whenever affine equations appear: pick a nonzero entry of least valuation as pivot, scale its unit part, and clear its row and column by multiples, which are computable because the pivot divides all current entries. Repeat on the remaining matrix. Each scalar congruence \(p^j x=c\) is either inconsistent or parametrized as \(x=x_0+p^{\ell-j}z\) with \(z\) ranging over \(R\). This may repeat a solution but always with the same known multiplicity in that coordinate, a power of \(q=|K|\). Keep those exact multiplicities and divide by them at the end. The same Smith procedure applied to \(L\) makes its forms depend on a bounded number of free coordinates \(u\); extra coordinates \(v\) occur only in the quadratic core. These reductions preserve ordinary degree. The polynomial is now
\[
       G_0(u)+Q_0(u)+Q_V(v)+\lambda(u)^\top v ,
\tag{2}
\]
where \(Q_V\) is homogeneous quadratic and \(\lambda(u)\) is affine. The variables may be taken to range over full copies of \(R\) with their explicit repeated-parameter factors.

## 2. Exact block splitting, including even characteristic

Use congruence basis changes in \(v\) only, independent of \(u\). At a stage with nonzero remaining \(Q_V\), let \(j\) be the minimum valuation of its **polynomial coefficients** (including diagonals, not just polar matrix entries).

* If \(p\) is odd, find a square coefficient of valuation \(j\). If only an off-diagonal coefficient has that valuation, replace one basis vector by the sum of its two incident basis vectors; the resulting square coefficient has valuation \(j\). Use that coordinate as a unary pivot. Its polar square coefficient divided by \(p^j\) is a unit, so clear all cross terms by translating that coordinate linearly in the unprocessed ones.
* If \(p=2\) and some mixed coefficient has valuation \(j\), use that pair. Their common factor is \(2^j\); after removing it, the off-diagonal polar entry is a unit and the two diagonal polar entries are even, so the two-by-two polar matrix is invertible. Solve this pair of equations for the linear shifts that clear every cross term between the pair and the remaining coordinates.
* Otherwise \(p=2\) and a square coefficient \(2^j c\), \(c\) a unit, attains the minimum. All of its mixed coefficients are divisible by \(2^{j+1}\), so each linear shift solves \(2^{j+1}c\,s=-d\) for the appropriate mixed coefficient \(d\). If \(j+1=\ell\), these mixed coefficients already vanish. This isolates a unary pivot, but does not make its polar form a unit.

Each transformation is invertible, being a basis exchange or a triangular coordinate addition. Shifts and divisions at this stage involve **only fixed coefficients of the quadratic form**. Iterating yields blocks of one or two variables with homogeneous quadratic part \(p^j U(v_{\rm block})\), plus zero quadratic directions. The affine coefficients \(\lambda(u)\) transform along with the coordinates and remain \(R\)-affine in \(u\). The arithmetic and all transformation records have polynomial size.

## 3. Treat the linear terms as congruences before dividing them

For a block with factor \(p^j\), translating by \(p^{\ell-j}\) times an arbitrary vector leaves its quadratic phase unchanged. Character orthogonality forces each linear coefficient \(\lambda_i(u)\) to lie in \(p^jR\), or the entire fiber sum is zero. Where this holds, the block reduces to a sum on
\[
                          R_j=R/p^{\ell-j}R
\]
with \(q^j\) identical lifts per variable, phase \(U(z)+\lambda_0(u)^\top z\) under \(\Psi_{\ell-j}\), and \(\lambda_0=\lambda/p^j\bmod p^{\ell-j}\).

If the polar matrix \(B\) of \(U\) is invertible over \(R_j\), choose \(t=B^{-1}\lambda_0\). Translation gives
\[
    \sum_z\Psi_{\ell-j}(U(z)+\lambda_0^\top z)
      =\Psi_{\ell-j}(-U(t))\sum_z\Psi_{\ell-j}(U(z)).
\tag{3}
\]
This uses \(U(z+t)=U(z)+U(t)+z^\top B t\) and is valid in characteristic two as well as the odd case. It covers all even paired and all odd unary blocks.

For an even unary block with \(U(z)=c z^2\), \(c\) a unit, handle its residual length \(k=\ell-j\) directly. If \(k\ge2\), translating by \(2^{k-1}w\) leaves the quadratic phase unchanged, so \(\lambda_0\) must be even. Equivalently add \(\lambda\in 2^{j+1}R\) to the constraints. Then \(2c\,t=\lambda_0\) can be solved, and (3) applies; the chosen lift of the solution does not change \(\Psi_k(-U(t))\). If \(k=1\), ordinary field-trace linearization of \(cz^2\) requires \(\lambda_0=\bar c^{\,q/2}\) in \(K\); when satisfied the block sum is \(q\). This is another affine congruence on the original \(\lambda\) (after multiplying by \(2^j\) and using a constant lift). A zero quadratic direction simply requires \(\lambda=0\) in \(R\), giving \(|R|\) then.

Collect all of these necessary affine congruences on \(u\) and solve them **jointly over \(R\)** as in Section 1. On the resulting affine parametrization, each \(\lambda(u)\) known to take values in \(p^dR\) has every affine coefficient in that ideal: evaluate at the zero parameter and at each coordinate vector. Divide these **coefficients**, not the variable values, by \(p^d\) and use any constant lifts before reducing to the proper quotient. Thus \(t\) in (3) is \(R\)-affine in the new active coordinates, including the divisions needed in the even unary case. The phase corrections are ordinary quadratic polynomials on them, interpreted in \(R\) by multiplying each residual correction by its factor \(p^j\). This avoids inserting high-degree inverse Frobenius maps of **variable** Witt coordinates into the point-counting input. Accounting for all parameters ranging over a full ring requires only the constant multiplicities from Smith parametrization.

Every scalar \(\sum_z\Psi_{\ell-j}(U(z))\) in (3) has at most two ring variables. The [finite Artin--Schreier--Witt algorithm from the previous step](FactorWittFieldSimulation.md) computes it exactly: pass to the \(\ell-j\) field coordinates per ring variable and apply bounded-dimensional point counting. A zero scalar just gives zero on the entire surviving event. Remaining factors are powers of \(q\) or \(|R|\). Consequently the original sum is a known exact scalar times a character sum of \(G_0\) plus an ordinary quadratic polynomial on a bounded number of free ring coordinates.

## 4. Final fixed-dimensional sum and scope

For the remaining variables over \(R\), expand their fixed number \(\ell\) of Witt coordinates. An ordinary bounded-degree \(R\)-polynomial becomes a tuple of ordinary bounded-degree field polynomials: universal addition/multiplication are fixed, and for each fixed-degree monomial the weighted Witt degree is bounded independently of the number of terms (as in the [field/Witt closure argument](FactorWittFieldSimulation.md)). Use the constant-length equations \(F(w)-w=P_{\rm active}(u)-j\eta\) and the exact [Lauder--Wan](https://people.maths.ox.ac.uk/lauder/papers/LWZetaOct26MSRI.pdf) point count in fixed field dimension. Restoring the radical factors, parameter multiplicities and circuit Fourier powers is exact in the fixed output number field and uses polynomial bit length. This proves the uniform simulation claims, including the two-path probability and trace cases. For \(\ell=1\), the result reduces to the field quotient method.

The block splitting is elementary local arithmetic. The key difference from extending the field proof by formal substitution is the separation of even unary blocks from polar-unit pairs, and solving the active congruences **before** dividing affine coefficients. There is no unrestricted high-dimensional Witt polynomial point count, no generic sampling result, and no conclusion about unrestricted \(\mathsf P\) versus \(\mathsf{BQP}\).

## 5. Reproduction

Run normal Python 3 with the two predecessor checkers in the same directory:
~~~sh
python3 verify_witt_ring_quadratic_simulation.py
~~~
The exact checker constructs unramified truncated rings, tests the congruence changes, primitive characters, block Gaussian formulas including even unary valuation cases, and active-coefficient divisions. The normal replay checks 117 primitive-character rows, 324 whole quadratic fibers and 2,340 active-coefficient division evaluations in six small rings. It verifies the algebraic reduction, not the implementation speed of the published zeta algorithm.
