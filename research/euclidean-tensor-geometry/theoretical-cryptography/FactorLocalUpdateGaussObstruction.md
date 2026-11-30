# Local rank-two updates do not bound the physical Gaussian sign

One short update per public bit is not enough to compile the conditional Gaussian output as a bounded-degree signed phase. There is an explicit uniform constant-gap Clifford+CCZ family with a **cubic** written path phase, everywhere nonsingular conditional Gaussian polars, only rank-two polar updates, and an exactly paid physical Hadamard multiplier. The paid conditional sign has unbounded Boolean degree, and is not even approximable in average absolute error by polynomial-weight combinations of fixed-degree signs. This gives a boundary for the local-update hypothesis in the [conditional sign result](FactorConditionalGaussianSigns.md). It does **not** prevent computing the final averaged physical output: the examples have a separate exact product formula.

## 1. A literal physical family with one data edge per public flip

For integers \(d\ge2\) and \(K\ge1\), use \(K\) chains of \(d+1\) data wires each. Put \(m=K(d+1)\) and expose private selector bits \(z_{ji}\), \(1\le j\le K,\ 1\le i\le d\), and two more uniform control bits \(t,r\). In chain \(j\) take the binary matrix
\[
             A_j(z)=I+\sum_{i=1}^d z_{ji} e_{i+1}e_i^\mathsf T ,
\]
and let \(A\) be their direct sum. Both \(A\) and \(A^\mathsf T\) are exact controlled reversible binary maps: apply the controlled coordinate additions for \(A\) in decreasing index order and for its transpose in increasing order, so the source coordinate has not yet changed. All are controlled CNOTs, hence Toffoli gates and implementable with Clifford+CCZ. There are polynomially many written gates.

Use the four-Hadamard construction of the preceding note on the \(m\) data wires, with these two controlled maps before the respective intermediate Hadamards. At the first and third internal data words apply linear signs \(a\cdot x,a\cdot w\), with \(a\) equal to one at each chain head and zero elsewhere. At the middle word apply \(b\cdot y\) with \(b=t\) at each chain terminal, zero elsewhere. On the independent controls add the sign \(\vartheta(1+t)r\) for a marker \(\vartheta\in\{0,1\}\); this is just a linear sign and a controlled \(Z\). The controls are prepared and returned from uniform superposition. No postselection or conditional renormalization is used.

Exactly as in that four-Hadamard construction, change \(v=x+w\) and sum the dummy internal word. The actual return amplitude is
\[
 2^m\mathbb E_{z,t,r,v,y}
 (-1)^{v^\mathsf T A(z)y+a\cdot v+b\cdot y+\vartheta(1+t)r}.
 \tag{1}
\]
For fixed \(z,t,r\) the \(2m\) data bits have nonsingular polar \(\begin{pmatrix}0&A\\A^\mathsf T&0\end{pmatrix}\). Every flip of a \(z_{ji}\) changes only the term \(v_{j,i+1}y_{j,i}\), a width-two and rank-two polar update. The \(t\) update has only one combined data-linear readout and a public constant, and the \(r\) update is constant in the data. The cubic monomials from the \(z\)'s are even pairwise variable-disjoint. Thus the local width property holds strongly. The two data-coordinate inverse lifts for such updates, however, need not be low degree.

Average \(v\) in (1) to impose \(Ay=a\). The pivot matrix is unit triangular, giving precisely one solution per public word and the factor \(2^{-m}\). The \(j\)th chain terminal equals \(\prod_{i=1}^d z_{ji}\). The physical conditional sign after the full factor is paid is therefore
\[
 F_\vartheta(z,t,r)=(-1)^{tS(z)+\vartheta(1+t)r},
 \qquad S(z)=\sum_{j=1}^K \prod_{i=1}^d z_{ji}
 \quad\text{over }\mathbb F_2 .
 \tag{2}
\]
The exponent has Boolean degree \(d+1\), and the unique inverse image of the readout for a terminal \(y\)-coordinate has a coefficient of degree \(d\), from the corresponding head-to-terminal entry of the triangular inverse. This is a genuine degree obstruction for the low-degree lift condition in the stated chart, not a singularity.

Let \(\beta=(1-2^{1-d})^K\). The two physical amplitudes are \((1+\beta)/2\) and \(\beta/2\): at \(t=0\) the means are 1 and 0, and at \(t=1\) the independent chain product has sign mean \(\beta\). With \(K=2^{d^2}\), \(\beta\le \exp(-2^{d^2-d+1})<1/4\). Four independent all-zero return tests followed by OR give YES probability at least \(175/256>2/3\) and NO probability at most \(\beta^2<1/3\). The dyadic product formula has polynomial bit length in the written circuit, making these explicit YES and NO families easy as whole scalar outputs.

## 2. High-fidelity bounded-degree sign compilations require superpolynomial weight

Fix a proposed degree bound \(D\), put \(k=D+1\), and take \(d\ge k\). For the single-block sign \(a_d(u)=(-1)^{\prod_{i=1}^d u_i}\), consider the ordinary \(k\)th Gowers cube average, a product over \(2^k\) translates. The direction tuple \(h_i=e_i\), together with base point having its first \(k\) bits zero and all others one, has cube product \(-1\): exactly one vertex has all bits one. Under independent uniform origins and shifts this configuration has probability \(2^{-d(k+1)}\). Thus
\[
        \|a_d\|_{U^k}^{2^k}\le 1-2^{\,1-d(k+1)} .
\]
Independent block products multiply the \(U^k\) norms by direct separation of the cube average. For a Boolean polynomial \(P(z)\) of degree at most \(D\), its phase has trivial \(k\)-fold multiplicative derivative; iterated Cauchy–Schwarz gives the [standard Gowers correlation bound](https://www.cs.columbia.edu/~viola/papers/gen.pdf)
\[
 \left|\mathbb E_z (-1)^{S(z)}(-1)^{P(z)}\right|
       \le \|(-1)^S\|_{U^k}
       \le \exp\!\left(-K\,2^{\,1-d(k+1)-k}\right)
       =:\rho .
 \tag{3}
\]
There is no independence assumption on the terms of \(P\) across blocks.

Suppose \(H=\sum_\nu c_\nu(-1)^{P_\nu(z,t,r)}\) is a bounded-degree signed representation, with \(\deg P_\nu\le D\), and \(\mathbb E|F_\vartheta-H|\le\epsilon\) for a fixed \(\epsilon<1/2\). On the half of inputs \(t=1\) its average absolute error is at most \(2\epsilon\). Since the true sign there is \((-1)^S\), its correlation with \(H\) is at least \(1-2\epsilon\) in absolute value. But for every fixed \(r\), each \(P_\nu(z,1,r)\) still has degree at most \(D\), so (3) bounds that correlation by \(\rho\sum_\nu|c_\nu|\), even after \(r\) is averaged. Therefore
\[
                      \sum_\nu |c_\nu|\ \ge\ (1-2\epsilon)/\rho .
\]
For \(K=2^{d^2}\), this is superpolynomial in written input length for every fixed \(D\). In particular a single fixed-degree sign disagrees on at least \((1-\rho)/4\) of all words, already from the half \(t=1\). The same obstruction applies to a polynomial number of cells given by simultaneous bounded-degree Boolean equalities with one bounded-degree phase per cell: each cell indicator is a Fourier average of signs of its defining equations, of total absolute coefficient weight one. Combining the cells gives only polynomial coefficient weight. This argument concerns phase representations in the stated exposed variables and does not forbid arbitrary nonlinear changes introducing high-degree sign labels.

## 3. Implication for the general signed bridge

The [copy-forest normal form](FactorIncidencePhaseThreshold.md) for physically normalized cubic path sums already yields local width at most three if one leaf of each disjoint cubic is declared public: its flip touches one product of two data bits, plus at most one combined linear readout from quadratic edges. This does **not** certify the local inverse lifts, bounded radical space, or pointwise sign compilation needed to use the earlier positive theorem. The family above shows that an everywhere full-rank polar does not close that gap even when local width is two. The Gowers device itself is related to the earlier [low-degree decoded-chart obstruction](FactorLowDegreeChartObstruction.md); the distinct statement here realizes the high-order function as the **already normalized conditional Gauss sign** of cubic physical paths, with one rank-two update per relevant public flip.

Run `python3 verify_factor_local_update_gauss_obstruction.py` in normal mode. It checks exact triangular controlled maps, conditional Gauss signs, small literal H-path sums and degrees, and several elementary cube-derivative counts independently. The obstruction is deliberately about high-fidelity sign compilation, not about the scalar acceptance probability or \(P\ne BQP\).
