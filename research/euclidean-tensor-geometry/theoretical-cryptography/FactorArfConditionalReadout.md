# Derandomizing signed conditional-stabilizer readout via the Arf invariant

We isolate a two-cubic family with **bounded-error signed acceptance**, not only a deterministic complete output. A register $z$ ranges uniformly over binary words, a second register $y$ is in the real quadratic phase state $2^{-n/2}(-1)^{q_z(y)}$ conditional on $z$, and a fixed real Hermitian Clifford $B$ is applied as the measured observable on $y$. Assume the joint polynomial $q_z(y)$ has Boolean degree at most three and is quadratic in $y$. If **each conditional state** is an eigenvector of $B$, then the eigenvalue sign as a Boolean function of $z$ has degree at most five. The averaged signed expectation is thus approximable to any inverse-polynomial additive error in deterministic polynomial time. The conditional eigenstate hypothesis itself is decidable in deterministic polynomial time.

This is not a claim that the final averaged output is deterministic; different conditional branches may have different signs. It is not a full two-cubic bounded-error simulation or a solution of P versus BQP. The useful algebraic ingredient is a bounded-degree Arf invariant for affine parametrized polar forms whose inverses are also affine, even when their rank is unrestricted.

## 1. The model and the uniform promise test

Write
$
 q_z(y)=q_z(0)+\ell(z)\cdot y+\sum_{i<j}M_{ij}(z)y_i y_j
$
over $\mathbb F_2$. The $\ell_i$ have degree at most two in $z$; the alternating polar matrix $M(z)$ is affine in $z$. Let $\psi_z(y)=2^{-n/2}(-1)^{q_z(y)}$. In a joint uniform superposition,
$
    \left\langle I\otimes B\right\rangle
       =\mathbb E_z \langle\psi_z,B\psi_z\rangle .
$
The preparation is Hadamards plus one cubic Boolean phase. This describes a physical two-cubic Pauli readout whenever $B$ is the Clifford backward image of that Pauli through the second cubic and appropriate Cliffords. In particular $B=H^{\otimes n}$ has this realization: a one-qubit $H$ is a Clifford conjugate of $T^\dagger X T$, up to a sign, and products of these use one simultaneous phase layer. Clifford conjugation identifies a nontrivial output Pauli parity with a single output bit. The theorem below also covers any real Hermitian Clifford $B$ as an abstract observable.

Each conditional state is stabilizer. Its signed stabilizer at displacement $u$ is
$
    (-1)^{q_z(u)+q_z(0)} X^u Z^{M(z)u}.
$
Indeed the quadratic difference under $u$ gives exactly that phase and linear character. It suffices to check preservation of the signed generator set in its generated group under $B$. As an operator on Pauli labels, the symplectic action is fixed and linear. The image labels of the generators, say $(u'_j(z),v'_j(z))$, thus have affine entries in $z$, and label membership is $v'_j(z)=M(z)u'_j(z)$, a degree-at-most-two identity.

Sign checking is also a low-degree identity. In the ordered $X^uZ^v$ convention, the Clifford phase of its conjugation is a mod-four polynomial with even quadratic coefficients in the label bits: multiply the images of the individual $X_i,Z_i$ in order, keeping their individual phases and the pairwise signs from commuting a $Z$-part past an $X$-part. Substitution of affine binary labels leaves mod-four degree at most two (expand XOR modulo four). The original generator sign and the target sign $2(q_z(u'_j(z))+q_z(0))$ as mod-four exponents have degree at most three. Thus the necessary and sufficient signed identities are testable on $z$ of Hamming weight at most three by Möbius inversion. Equality of the whole signed stabilizer group is equivalent to equality of the ray, and Hermiticity of $B$ makes the resulting eigenvalue real $\pm1$.

A corollary of this test is a uniform conditional rigidity bound. If any one identity fails, it fails on a fraction at least $1/8$ of $z$'s: a nonzero multilinear polynomial of degree at most three over either $\mathbb F_2$ or $\mathbb Z/4$ has that support lower bound, by retaining a highest-degree nonzero monomial after fixing all other variables. On those failed branches two distinct stabilizer rays have squared overlap at most $1/2$. Thus unless every branch is an eigenstate, the mean of $|\langle\psi_z,B\psi_z\rangle|^2$ is at most $15/16$. This is a statement about hidden conditional branches, not about the square of their net average.

## 2. The row polar and its inverse are affine

Use a known affine-quadratic description of the real Clifford matrix $B$, e.g. its real stabilizer Choi vector. All nonzero entries have magnitude $2^{-b/2}$ and a Boolean quadratic relative sign on its joint affine support. Both the row-fiber and column-fiber direction spaces have dimension $b$ since row and column norms are one with the same entry magnitude.

Use the row with output $0$; write its support as $y_0+U t$, $t\in\mathbb F_2^b$. The rows with the same support include precisely the outputs $V s$, where $V$ is a basis of the column-fiber direction space and $s\in\mathbb F_2^b$. On the resulting rectangle the Clifford signs have a fixed bilinear cross form $s^{\mathsf T}K t$, in addition to separate quadratic row and column signs. The binary $b$-square matrix $K$ is invertible: otherwise a nonzero row displacement would give a constant sign ratio on the common support, contradicting orthogonality of its two rows.

Choose $R_z(t)=q_z(y_0+U t)+Q(t)$, where $Q(t)$ is the fixed sign phase of the Clifford row on this rectangle, leaving a fixed row-only quadratic sign $P(s)$ and the cross $s^{\mathsf T}K t$. Let $A(z)$ be the polar of $R_z$. It is affine in $z$, and the linear coefficients of $R_z$ in $t$ have degree at most two. When $B\psi_z=\sigma_z\psi_z$, the modulus of the data output at row zero forces
$
        \left|\sum_t (-1)^{R_z(t)}\right|=2^{b/2}.
$
The elementary rank formula for a Boolean quadratic Gauss sum gives $\mathrm{rank}(A(z))=b$. In particular $b$ is even on any nonempty promised family, and the row polar is invertible. The zero-size case is interpreted with an empty rank-zero form.

For row $V s$, completing the square in $R_z$ with the linear shift $K^{\mathsf T}s$ shows that its quadratic polar as a function of $s$, after the separate row sign, is $K A(z)^{-1}K^{\mathsf T}$. More explicitly, for a nondegenerate quadratic,
$
 \sum_t(-1)^{R_z(t)+\lambda\cdot t}
     =(-1)^{R_z(A(z)^{-1}\lambda)+R_z(0)}
          \sum_t(-1)^{R_z(t)}.
$
Relative to row zero, the output is the known sign $(-1)^{q_z(Vs)+q_z(0)}$. Comparing polars in $s$ therefore gives
$
       K A(z)^{-1}K^{\mathsf T}
           = {\rm polar}_s(q_z(Vs))+{\rm polar}(P).
$
Both terms on the right have affine entries in $z$; $K$ is fixed. Thus the inverse of the varying row polar is also affine in $z$. This is the restriction that keeps the signs from being arbitrary parametric Gauss sums.

The signed eigenvalue from the row zero is the sign of its Gauss sum, with a known phase convention and a further factor $(-1)^{q_z(0)}$. Removing the constant of $R_z$, it can be written as
$
     \sigma_z=(-1)^{\,\mathrm{Arf}(R_z-R_z(0))+
                       q_z(y_0)+q_z(0)+\kappa}
$
for a fixed $\kappa\in\{0,1\}$. Here Arf is the sign bit of the normalized quadratic Gauss sum, and all omitted $z$-dependence outside Arf has degree at most two because $y_0$ is fixed. Clifford global signs are retained when evaluating the actual row, not inferred from the projective tableau.

## 3. A parametric Arf degree bound

Here is a general useful lemma. A nonsingular Boolean quadratic family $Q_z(t)$ with zero constant term has polar $A(z)$ with entry degrees at most $d$, binary inverse entry degrees at most $e$, and linear-coefficient degrees at most $\lambda$. Then
$
 \deg_z \mathrm{Arf}(Q_z)\ \leq\
       \max\{2d+2e,\ 2e+d+\lambda,\ e+2\lambda\}.
$
For the row family in Section 2 this gives five (use $d=e=1,\lambda=2$). The lemma is about polynomial degree after Boolean reduction of the parameters, not about bounding the form's dimension.

To prove it, choose integer **polynomial** lifts of each binary entry, using its ANF with coefficients lifted to $0,1$; do not first replace its values by their canonical $0,1$ representatives. Let $S(z)$ be the even-diagonal symmetric matrix lifting the polar off diagonal and with diagonal twice the lifted linear coefficients of $Q_z$. Then $Q_z(t)=t^{\mathsf T}S(z)t/2\bmod2$. If its size is $2m$, the standard determinant identity is
$
       \det S(z) \equiv (-1)^m(1+4\,\mathrm{Arf}(Q_z))\pmod8.
$
For a quick proof, choose an odd off-diagonal entry, split off its invertible $2\times2$ even-diagonal block over $\mathbb Z/8$, and clear the cross block by an invertible congruence. The Schur complement still has even diagonal (reduce the inverse of that $2\times2$ block modulo two). A congruence multiplies determinant by an odd square, which is one modulo eight, and changes $Q_z$ by an invertible binary basis change. In dimension two, with diagonal $2a,2b$ and odd cross entry $c$, the Gauss sign is $(-1)^{ab}$ and determinant $4ab-c^2\equiv-(1+4ab)\bmod8$. Orthogonal sums multiply Gauss signs and determinants, proving the identity. This identity is classical in the theory of even forms; the degree estimate below is the point here.

Let $N$ be the skew-symmetric integer matrix taking $S$'s upper-triangular off-diagonal entries and their negatives below the diagonal. Then $S=N+2L$, with $L$ strictly lower triangular off diagonal, entries of degree at most $d$ there and diagonal entries of degree at most $\lambda$. Since $N\bmod2=A$ is nonsingular, $\det N$ is an odd Pfaffian square and hence one modulo eight. Consequently
$
       \det S \equiv 1+2\,{\rm tr}(U_0)+4 e_2(U_0)\pmod8,\qquad
       U_0=N^{-1}L,
$
where $e_2$ is the sum of all two-by-two principal minors. Only $U_0\bmod4$ is needed in the trace and $U_0\bmod2$ in $e_2$.

To control their degrees, lift the binary inverse to the integer polynomial matrix $B_0$ of degree at most $e$. In the multilinear integer representation on the Boolean parameter cube, $N B_0-I=2E$ has every coefficient even: all its evaluations are even, so apply integer Möbius inversion. Therefore $E$ has degree at most $d+e$ and
$
        N^{-1}\equiv B_0(I-2E)\pmod4.
$
The diagonal of $N^{-1}$ is zero, since the inverse of the integer skew matrix is skew over $\mathbb Q$, with odd denominators. Thus the trace of $N^{-1} L$ depends only on the off-diagonal part $L_o$ of $L$. The terms ${\rm tr}(B_0 L_o)$ and $-2\,{\rm tr}(B_0 E L_o)$ have degree at most $d+e$ and $2d+2e$, respectively.

For $e_2$ modulo two, decompose $U_0=A^{-1}L_o+A^{-1}\operatorname{diag}(\ell)$. The pure off-diagonal part has degree at most $2d+2e$, the mixed part at most $2e+d+\lambda$. The pure diagonal-derived part contributes
$
      \sum_{i<j} (A^{-1}_{ij})^2\ell_i\ell_j
           =\sum_{i<j} A^{-1}_{ij}\ell_i\ell_j ,
$
since $A^{-1}$ is alternating over $\mathbb F_2$ and Boolean squares reduce to themselves. Its degree is at most $e+2\lambda$. Combining these facts controls the determinant polynomial modulo eight with the stated maximum. Subtract the known constant $(-1)^m$ and divide the remaining coefficients by four, legitimate by the displayed determinant identity and Möbius inversion. This proves the lemma over $\mathbb F_2$.

## 4. The deterministic additive estimator and a nonquadratic example

Sections 2 and 3 show that $\sigma_z=(-1)^{s(z)}$ with $\deg s\leq5$. Its value at any supplied $z$ is efficiently evaluable by ordinary quadratic Gaussian elimination on the known row. Enumerate a [Viola low-degree generator](https://www.khoury.northeastern.edu/home/viola/papers/d.pdf) of seed length $O(\log n_{\rm input}+\log(1/\epsilon))$ for fixed degree five and small enough output bias error. Averaging the exact values at its generated words is deterministic polynomial time and approximates $\mathbb E_z\sigma_z$ to $\epsilon$. The same procedure works for inverse-polynomial accuracy. Thus on an ordinary two-case decision promise with that expectation separated by a known bounded-error gap (for uniformly supplied polynomial-size descriptions), the subclass is in deterministic polynomial time; the answer need not already be deterministic quantumly.

The sign need not be a quadratic in $z$. Take four $y$'s, let $M=I+{\bf1}{\bf1}^{\mathsf T}$ over $\mathbb F_2$, and use
$
 q_0(y)=\sum_{i<j}y_i y_j+y_1,\qquad
 q_z(y)=q_0(y)+a\, (y_1+y_2)+b\, (y_2+y_3),
 \quad a=z_1z_2,\ b=z_3z_4 .
$
Here $M^2=I$, $q_0(My)=q_0(y)$, and both added linear forms are fixed by $M$. With $B=H^{\otimes4}$ each is therefore an eigenstate. The base Arf is zero, and the Arf change is $q_0(M^{-1}[a(1,1,0,0)+b(0,1,1,0)])=b+ab$, explicitly of degree four in $z$. For uniform $z$ the signed mean is $5/8$, **not** an exact one-probability outcome. Separately, the parametric Arf lemma's degree-five bound for affine polar and inverse is attained among general quadratic families (without asserting that every such family is an eigenstate family for one Clifford): use the cross matrix $I+z_5 E_{12}$ between two two-bit halves, a linear term $z_1z_2$ on the second bit of the first half, and $z_3z_4$ on the first bit of the second half. Completing the square gives their product times $z_5$.

## Prior scope and replay

The determinant/Arf relation is classical, see e.g. [Browder's discussion of even forms](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/browdercom.pdf). The Clifford quadratic coefficient normal form is [Dehaene–De Moor](https://arxiv.org/abs/quant-ph/0304125). For $B=H^{\otimes n}$, the two eigensigns are the familiar [self-dual and anti-self-dual bent conditions](https://ii.uib.no/~larsed/sdbent.pdf); our claim is about the degree and deterministic averaging of the sign across a uniform parameter cube, not pointwise classification. [Zhang–Zhang](https://doi.org/10.1103/PRXQuantum.6.010337) treat exact and additive issues of shallow magic from a broader perspective. We rely on these facts and do not claim a new determinant invariant. The bridge here is from the conditional eigenstate property to a low-degree inverse polar, to a low-degree signed Gauss phase, and hence a deterministic average in a specific bounded-error regime.

Run `python3 verify_factor_arf_conditional_readout.py` in normal mode. The finite replay checks exact mod-eight even-form determinants, the inverse-affine parametric degree bounds, and conditional Clifford row signs on finite dense and partial Fourier examples, including the explicitly quartic and quintic examples.
