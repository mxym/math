# A signed Pauli-sampling boundary at cubic magic depth two

A two-layer cubic circuit has algebraically easy Pauli and Clifford trace data, but signed one-bit simulation is not obtained merely by sampling a Pauli expansion of the last observable. We give a precise sufficient variance condition and a family with exponentially large *optimal single-term importance-sampling variance*, even though the measured expectation is exactly $+1$ and the data state has no nontrivial Pauli stabilizers. The lower bound is for that estimator class only. It is not an oracle-free circuit lower bound or a solution of P versus BQP.

## 1. Accessible signed information and a restricted estimator

Consider $C_2D_2C_1D_1C_0$ with weighted cubic diagonal phases and a fixed Pauli parity at the output. At the comparison cut after $C_1$ its output expectation is ${\rm tr}(B\rho)$, where $B=D_2^\dagger C_2^\dagger P_{\rm out} C_2D_2$ is a Hermitian Clifford and $\rho$ is a cubic-dressed stabilizer state followed by Clifford conjugation. The signed responses $\chi_\rho(w)={\rm tr}(\rho W_w)$ at any Hermitian Weyl $W_w$ are exactly computable in polynomial time by the [quadratic Gauss procedure](./FactorCubicPauliFidelity.md).

With full classical inputs let $g(x)$ be this signed output expectation as a function of the physical computational word $x$. Each Walsh coefficient is individually computable exactly in polynomial time, by
$
 \widehat g(a)=2^{-n}{\rm tr}\bigl(B\,C_1D_1 C_0 Z^a C_0^\dagger D_1^\dagger C_1^\dagger\bigr).
$
This is just linearity and $\sum_x(-1)^{a\cdot x}|x\rangle\langle x|=Z^a$, but it matters that the factor following $B$ is also Clifford: a Pauli conjugated by a cubic phase is Clifford. The normalized trace is a phase-aware stabilizer overlap in the Choi convention. It supplies exact real Fourier coefficients of the signed output, not an efficient sum of all of them. Fixed ancillary inputs restrict the input function rather than automatically give the same coefficient algorithm on the data-only cube.

Expand $B=\sum_w b_w W_w$, $b_w=2^{-n}{\rm tr}(B W_w)$. Write $S$ for the symplectic matrix of $B$, $r=\mathrm{rank}(S-I)$. On its nonempty affine Pauli support $M$ the coefficients have absolute value $2^{-r/2}$; there are $2^r$ such labels. To check this, the normalized trace of $B W_w$ is zero or has that magnitude by tracing the conjugation superoperator over the fixed-label subspace, as in the [commutator note](./FactorCubicGlobalParity.md). The trace is nonzero exactly when the conjugation signs on the fixed labels are all positive. Multiplying by $W_w$ changes those signs by the corresponding symplectic character, so the conditions in $w$ are affine linear and exhibit $M$. Parseval gives its cardinality. Since $B$ is an involution, the symplectic image of $S-I$ is isotropic (use $(S-I)^2=0$ and symplectic adjoint $S^{-1}=S$), hence $r\leq n$.

Uniformly sample $w\in M$ and output $Y=2^r b_w\chi_\rho(w)$. This is an unbiased signed estimator with exact second moment
$
    {\mathbb E}Y^2=\sum_{w\in M}|\chi_\rho(w)|^2.
$
When a polynomial upper bound on this sum is supplied, a median of means gives a BPP-style additive estimate with polynomial bit time. No efficient certification of that variance hypothesis for arbitrary inputs is asserted. For example a uniform lower bound $r-O(\log n)$ on the derivative polar ranks at the nonzero contributing data responses suffices, with the appropriate comparison-frame affine supports.

For **any** single-term importance distribution $\pi$, with full support on the nonzero products $a_w=b_w\chi_\rho(w)$, the standard unbiased sample $Y=a_w/\pi(w)$ satisfies
$
      {\mathbb E}Y^2=\sum_w a_w^2/\pi(w)
           \ \geq\ \left(\sum_w |a_w|\right)^2 .
$
Equality is attained by $\pi(w)$ proportional to $|a_w|$; the lower bound therefore allows even ideal knowledge of the optimal distribution. This elementary importance-sampling penalty is the familiar quasiprobability phenomenon. The construction below shows that neither a decisive signed output nor the absence of exact stabilizer factors controls it in the two-cubic model.

## 2. An eight-qubit invariant cubic block with nontrivial cancellation

On controls $c=(c_1,c_2,c_3,c_4)$ and targets $t=(t_1,t_2,t_3,t_4)$, define the Boolean quadratics
$
 Q(c)=\bigl(
 c_2c_3,\ 
 c_1c_3+c_3c_4,\ 
 c_1c_4+c_2c_4,\ 
 c_1c_3
 \bigr)
$
and the normalized phase state $\psi(c,t)=2^{-4}(-1)^{t\cdot Q(c)}$. This is one Boolean cubic phase layer on the uniform stabilizer state. Use the classical reversible Clifford shear
$
          V|c,t\rangle=|c,t+c\rangle .
$
Every term in $c\cdot Q(c)$ occurs twice, so the phase of $\psi$ is unchanged by $V$. Thus $V|\psi\rangle=|\psi\rangle$ exactly.

The state has no nonidentity Pauli stabilizer. For a displacement $(b,a)$ on $(c,t)$, the derivative polar's mixed control–target block vanishes only if $b$ lies in the common polar radical of the four $Q_i$. That radical is zero: $Q_1$ forces $b_2=b_3=0$, $Q_4$ also forces $b_1=0$, and $Q_2$ then forces $b_4=0$. With $b=0$, the remaining derivative polar is that of $a\cdot Q(c)$. The four quadratic forms are independent in their cross monomials, so this is zero only for $a=0$. Thus every nonzero shift has some nonzero derivative polar and every response at such shift has absolute value less than one. At zero shift the distribution is uniform, so all nonidentity diagonal responses vanish.

The Pauli expansion of $V$ is particularly simple. Let $a,v\in\mathbb F_2^4$, using $X_t^a$ on targets and $Z_c^v$ on controls (which commute). The projector onto $c=a$ gives
$
 V = \sum_a X_t^a\Pi_{c=a}
      = 2^{-4}\sum_{a,v}(-1)^{a\cdot v}X_t^aZ_c^v .
$
For these terms the phase-state expectation is
$
       \chi(a,v)={\mathbb E}_{c}(-1)^{a\cdot Q(c)+v\cdot c}.
$
If the polar of the quadratic $a\cdot Q$ has rank $r_a$, the Walsh transform has $2^{r_a}$ nonzero values of magnitude $2^{-r_a/2}$. Therefore its $\ell^1$ mass is $2^{r_a/2}$, while its squared mass sums to one. By the four explicit quadratic polynomials, the ranks for the sixteen $a$'s consist of one zero, eleven twos and four fours. For example with the usual binary mask for $a$, the rank-four masks are 5, 6, 12 and 15. One can also use the immediate lower bound $31/16$ on the following mass from independence of the quadratics, without tabulating the rank-four cases. The exact single-block values are
$
 \sum_{a,v}\big|2^{-4}(-1)^{a\cdot v}\chi(a,v)\big|=39/16,
 \qquad \sum_{a,v}\chi(a,v)^2=16 .
$
The signed sum is one, as it must be from invariance; the absolute sum is strictly larger.

Take $m$ copies, with state $\psi^{\otimes m}$ and $V^{\otimes m}$. Both Pauli products and signed responses tensorize, the data still have no nonidentity Pauli stabilizer, and the expectation is still one. Optimal single-term importance sampling therefore has variance
$
           (39/16)^{2m}-1 ,
$
whereas the uniform-support second moment is $16^m$. In particular the ordinary independent-sample mean needs exponentially many samples for bounded mean-square error in this estimator class. This is not a concentration lower bound for arbitrary grouped, correlated, truncated or non-Pauli estimators.

## 3. Physical two-layer readout and the contrast with grouping

To realize the example as a trace-zero single Pauli readout, append a stabilizer probe in $|+\rangle$ and use the Hermitian Clifford $X_{\rm probe}\otimes V^{\otimes m}$. The probe's $X$ factor is deterministic. This Clifford is the backward image of the one readout $X_{\rm probe}$ through a second diagonal cubic and Clifford changes of frame: use the Boolean cubic phase $(-1)^{p\sum_{j} c_jt_j}$, with probe bit $p$ and the sum over all blocks. The difference under the probe flip is the product of the controlled-Z phases on the $c,t$ pairs. Hadamard conjugation on all targets converts these to exactly the CNOT shears. A final Hadamard if desired makes the physical readout a single computational output bit. The two weighted diagonal layers are explicit and polynomial size for all $m$.

Removing the known probe factor leaves the same data-block obstruction, with **no additional Pauli stabilizers to strip** from the data. Yet the correct signed output is trivial here by the affine shear symmetry. More generally, if the Clifford observable is monomial in the same computational coordinates in which the first cubic state is flat on its affine support, combine the full matrix row before estimating: its expectation is a known factor of absolute value at most one times a uniformly normalized average of a weighted cubic on an affine intersection. This follows directly by summing the affine basis permutation, leaving just the cubic phase difference and a Clifford phase. Additive estimation can then use [Viola's fixed-degree polynomial pseudorandomness](https://doi.org/10.4086/toc.2019.v015a018) (via the binary low-degree bits of the mod-eight phase), or ordinary bounded samples. For the binary bit claim, expand each mod-eight coefficient into weights 1, 2 and 4. The $j$-th bit of a sum of these weighted monomial bits is the coefficient of $t^{2^j}$ in the product of their factors $1+m t^w$ over $\mathbb F_2$; this is the binomial/Lucas identity on each fixed input. A weighted cubic has monomial degree at most its minimum nonzero weight, so each of its three bits has ordinary Boolean degree at most four. Its eight phase indicators have a fixed degree bound as well. This illustrates why the Pauli single-term lower bound does not apply to adapted grouping.

The general signed-decomposition cost is familiar from [Pashayan–Wallman–Bartlett](https://arxiv.org/abs/1503.07525), and the shallow depth comparison is [Zhang–Zhang](https://doi.org/10.1103/PRXQuantum.6.010337). The point here is the concrete exact-cubic invariant example with no data stabilizers, not a new general variance inequality or a claimed obstacle to every classical simulation.

Run `python3 verify_factor_cubic_signed_pauli_variance.py` in normal mode. It checks the binary polar ranks, exact signed/absolute Walsh sums, the absence of a nontrivial cubic radical, and the relevant trace/Pauli identities over small exact data.
