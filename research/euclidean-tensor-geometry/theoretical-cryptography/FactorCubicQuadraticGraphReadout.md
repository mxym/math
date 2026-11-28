# Exact deterministic readout on quadratic graph codes

The [stabilizer-envelope method](./FactorCubicStabilizerEnvelope.md) solved initialized-ancilla simulation when the first cubic layer takes the initialized code to a stabilizer code. Here it need not do so. There can be arbitrarily many residual initialized coordinates when their phase information is an explicit quadratic **classical graph**.

The elementary model is as follows. Supply a vector of Boolean quadratic functions $q:\mathbb F_2^k\to\mathbb F_2^e$, the isometry $V_q|z\rangle=|q(z),z\rangle$, a weighted cubic diagonal $D_g$ of the data $z$, a logical Clifford $L$, and a Hermitian Clifford $B$ on $e+k$ qubits. For each logical computational input $x$, consider the signed expectation
$
       h(x)=\langle x|L^\dagger D_g^\dagger V_q^\dagger B V_q D_g L|x\rangle.
$
There is a **deterministic polynomial-time test** of whether $h(x)\in\{+1,-1\}$ for every $x$, and a deterministic polynomial-time evaluator of its sign whenever this test succeeds. Moreover, unless it succeeds the mean of $h(x)^2$ on the logical input cube is at most $1-1/128$. Thus confidence at least $511/512$ on every allowed input forces exactness.

This applies to two cubic phase layers with initialized ancillas whenever, after the computable affine/Clifford gauge, the residual first phase has the form
$
      f(t,z)=g(z)+4\sum_{i=1}^e t_i q_i(z)\pmod8 .
$
The initialized $t$'s are $|+\rangle$'s at this cut. Following the first phase by Hadamards on these coordinates (absorbed into the downstream Clifford frame) produces exactly $V_q D_g$. The readout pulls back to $B$ as in the earlier parity theorem. The criterion is in a supplied or computed gauge, not a search over all possible gauges. Arbitrary controlled quarter phases involving the initialized coordinates, or general bounded-error two-layer circuits, are not claimed.

## 1. Detecting preservation of the graph subspace

Write $\Gamma(z)=(q(z),z)$, and let ${\cal H}_\Gamma$ be the coordinate subspace spanned by the basis vectors with labels in $\Gamma(\mathbb F_2^k)$. A Clifford matrix has a common magnitude on its joint affine support, and a mod-four Clifford quadratic relative phase on that support; see [Dehaene–De Moor](https://arxiv.org/abs/quant-ph/0304125). These data follow also by applying the Clifford to a half of a maximally entangled state and obtaining the computational description of the resulting stabilizer vector. Phase-aware Clifford evaluation computes the overall scalar when needed.

The affine support projects onto every input column since $B$ is unitary. Consequently it has a polynomially computable parameterization of its nonzero pairs as
$
     (y',y)=(F(y)+M r,y),\qquad r\in\mathbb F_2^b ,
$
where $F$ is affine, $M$ has independent columns, and $b$ is the common column-fiber dimension. For $y=\Gamma(z)$, the coordinates of $y'$ are Boolean polynomials of degree at most two in $(z,r)$. The graph condition on this output is $y'_{\rm anc}=q(y'_{\rm data})$, a list of binary polynomial identities of degree at most four. Their universal validity is decidable in polynomial time by computing the coefficients from evaluations on words of Hamming weight at most four. No vector of size $2^k$ is formed. If the condition holds for all parameters, $B$ maps ${\cal H}_\Gamma$ to itself and hence onto itself by unitarity. Conversely preservation requires all those identities, since each member of the column support has nonzero amplitude.

If $|h(x)|=1$ for all $x$, then $B$ preserves this graph subspace: the vectors $V_q D_g L|x\rangle$ form a basis of it, and each is an eigenvector of the Hermitian unitary $B$. Thus failure of the graph test disproves exact determinism. On passing it define $B_{\rm eff}=V_q^\dagger B V_q$, a Hermitian unitary on the data qubits.

## 2. Why the row evaluation becomes Gaussian

The kernel of $B_{\rm eff}$ is the restriction of the physical Clifford kernel to pairs of graph points. The original Clifford's row fibers have one common linear direction subspace $M_{\rm row}$ by affine support. Each nonzero row within the graph subspace is supported entirely on graph points, since the unitary preserves the subspace and its orthogonal complement. The union of the supports of these rows is the entire graph, since the restriction is a unitary. In particular, for every $y$ in the graph and every $m\in M_{\rm row}$, one also has $y+m$ in the graph. This follows by choosing one row containing $y$ and using its fiber.

It follows that projection of $M_{\rm row}$ onto the data coordinates is injective (a graph has only one point over a data word). Let $L_{\rm row}$ be that projected space. For each $s\in L_{\rm row}$, the difference $q(z+s)+q(z)$ is a fixed vector independent of $z$. Thus each $q_i$ is affine on every coset of $L_{\rm row}$; equivalently $L_{\rm row}$ lies in the common polar radical of the quadratic components. The data support of a row of $B_{\rm eff}$ is an affine coset of $L_{\rm row}$, and the kernel phase is a Clifford quadratic when restricted to that row: mapping the logical coordinates in the coset to graph points is affine.

Put $W=D_g^\dagger B_{\rm eff} D_g$, and let $s_x=L|x\rangle$. Determinism is equivalent to $W$ commuting with the full signed logical stabilizer group $P_i=LZ_iL^\dagger$. Assume this for the sign evaluator. Let $L_{\rm in}$ be the shift image of this group, hence the direction of the computational support of every $s_x$. Commutation with its diagonal subgroup forces the kernel of $W$ (and hence of $B_{\rm eff}$) to connect only points of the same $L_{\rm in}$-coset, so $L_{\rm row}\subseteq L_{\rm in}$.

Choose any logical row $y$ with $s_x(y)\ne0$, and write the nonzero columns as $y+d_0+h$, $h\in L_{\rm row}$. Choose a logical stabilizer with shift $s$ and frequency $v_s$, linearly in $s\in L_{\rm row}$. Commutation forces that
$
       W_{y+s,y+s+d}=(-1)^{v_s\cdot d} W_{y,y+d},
       \qquad d=d_0+h.
$
Away from the $D_g$ phases, take the ratio of the underlying physical Clifford matrix elements at pairs of graph coordinates. Both logical endpoints range in two fixed cosets of $L_{\rm row}$, so the maps to physical graph coordinates are affine in $(s,h)$. The ratio of those Clifford phases is therefore a mod-four Clifford quadratic in $(s,h)$. In the mod-eight exponent the resulting equation has left side
$
       g(y+s+d)-g(y+s)-g(y+d)+g(y)
$
and right side a Clifford quadratic (the Pauli factor adds $4v_s\cdot d$). Take two additive differences in $s$ and one in $h$, all in arbitrary $L_{\rm row}$-directions. Their right side is zero and their left side is a third difference of $g$ on the row coset. This includes repeated directions. Thus $g$ restricts to a Clifford quadratic on the row, by the same coefficient/divisibility test as in the [full-basis row argument](./FactorCubicGlobalParity.md).

The eigenvalue is now evaluated by one Gaussian:
$
       h(x)=\sum_{d\in d_0+L_{\rm row}}
       B_{\Gamma(y),\Gamma(y+d)}
        \zeta^{g(y+d)-g(y)}\,\frac{s_x(y+d)}{s_x(y)} .
$
The physical Clifford row and the stabilizer state support/phases are polynomial-size affine descriptions. The phase-restricted coefficients of $g$ on that row are obtained by evaluating at words of weights at most three; all terms in the sum have constant magnitude and a Clifford quadratic relative phase. The signed result is exact with polynomial bit complexity in the fixed cyclotomic field. The row direction need not be low dimensional. The algorithm queries neither amplitudes of an arbitrary nonstabilizer output nor all entries of the row.

## 3. Recognizing the commutation identities

It remains to test the required global logical commutation without assuming it. This uses the same $(z,r)$ parameterization as in Section 1, after the graph-preservation test succeeds. Every logical nonzero pair is represented uniquely by these parameters: within the graph, projection to the data is a bijection, and $M$ has independent columns. In particular each pair has equal absolute value $2^{-b/2}$. Denote its logical output by $z'$, a Boolean polynomial vector of degree at most two in $(z,r)$.

For one fixed signed logical Pauli with shift $s$ and frequency $v$, first test the simultaneous-translation support condition on all parameters: the physical pair corresponding to $(z'+s,z+s)$ must satisfy the affine support equations of $B$. This is a bounded-degree test. Indeed
$
        q(z'+s)=q(z')+\bigl(q(z'+s)+q(z')\bigr),
$
where the first term is already the actual ancillary part of the output $y'$ of degree at most two, and the parenthesized first difference for fixed $s$ is affine in $z'$. Hence the shifted physical coordinates still have degree at most two in the parameters. A constant-degree identity check suffices; using the bound four is ample. Inclusion of the translated support is equality because the translation is its own inverse on the support pairs.

Once support invariance holds, test the phase ratio for commutation. It is the Clifford kernel phase difference between the two pairs, plus the two first differences of $g$ in a fixed direction $s$, plus a known Pauli phase $4v\cdot(z+z')$ (sign orientation may be reversed consistently). The Clifford relative phase data contribute a mod-four quadratic, doubled to the mod-eight exponent. After dropping the constant first difference of $g$, which cancels between the two slots, each weighted cubic first difference divided by two is itself a mod-four Clifford quadratic. Each of these is evaluated on Boolean polynomial coordinates of degree at most two.

The resulting mod-eight exponent is an ordinary multilinear polynomial of degree **at most four** in $(z,r)$. To see the composition bound, lift a Boolean degree-two expression to mod four using the XOR expansion: modulo four only terms with at most two Boolean monomials can contribute, of degree at most four. A mod-four weighted quadratic has even coefficients on products of two input bits, for which only the degree-two Boolean parts of each slot are needed. This gives degree at most four for the entire mod-four expression, unchanged by doubling to mod eight. The additional Pauli phase is also covered. Test whether this exponent vanishes identically by Möbius inversion on low-weight parameter evaluations, now over $\mathbb Z/8$. The global Clifford scalar cancels from this test. All phase coordinates can be extended affinely off the support if desired; after verifying support invariance they are evaluated only on valid entries.

Run these support and phase tests on the $k$ generator Paulis. Their success is precisely $W$'s commutation, hence exact determinism. Running time is polynomial in the explicit circuit, binary polynomials and qubit count even when $e$ or $b$ grows linearly; fixed degree is the key to the identity tests.

## 4. A finite confidence gap in this graph subclass

We use the elementary minimum weight fact for a nonzero multilinear polynomial of degree at most $d$ on the Boolean cube over either $\mathbb F_2$ or $\mathbb Z/8$: it is nonzero on a fraction at least $2^{-d}$. Choose a highest-degree nonzero monomial and fix all variables outside it arbitrarily. Its coefficient survives each restriction, so the resulting function must be nonzero at some point of that small cube, by invertibility of the Boolean Möbius transform. Averaging proves the fact.

If $B$ fails to preserve the graph, at least one polynomial identity in Section 1 fails on a fraction at least $1/16$ of the parameters. Uniformity of Clifford magnitudes means that the average probability of leaving the graph on the uniform graph basis is at least this fraction. The same average leakage applies in the orthonormal basis $V_qD_gs_x$ of the graph subspace. Each $h(x)^2$ is at most the probability of staying inside it. Therefore this case has mean square at most $15/16$.

If $B$ preserves the graph, use $W$ on the logical space. For any noncommuting member $P$ of the logical signed stabilizer group, either its support test or its phase test fails. In the former case the support condition fails on at least $1/16$ of the original nonzero pairs, where $PWP$ has zero entry. In the latter case the degree-four phase equality fails on at least $1/16$ of them; the squared relative phase difference is at least $2-\sqrt2>1/2$ at each. The uniform row normalization and distinct parameterization show in either case that
$
     \frac{\|W-P W P\|_F^2}{2^k}\ \geq\ 1/32.
$
Thus the normalized trace ${\rm tr}(WPWP)/2^k$ is at most $1-1/64$ for a noncommuter. Unless all members commute, at least half are noncommuters, because the commuting subset is a subgroup. Averaging their conjugations dephases in the $s_x$ basis. As in the full-basis theorem this gives
$
       2^{-k}\sum_x h(x)^2 \leq 1-1/128 .
$
This bound also covers the leakage case. Finally $511/512$ outcome confidence gives $|h(x)|\geq255/256$, whose square is strictly larger than $1-1/128$. Hence exactness follows throughout the allowed input cube. This confidence rigidity does not provide a way to amplify an arbitrary bounded-error circuit within the assumed shape.

## Scope and replay

For instance $q(z)=z_1z_2$ as an ancillary sign is typically not a stabilizer code after dressing: the first frozen shift is lost. Nevertheless all claims here apply. With one graph bit $q(z)=z_1z_2$, a physical CNOT from that bit to logical $z_3$ preserves the graph. Taking the logical input Clifford to be a Hadamard on $z_3$ yields the exact sign $(-1)^{x_1x_2x_3}$. If a physical Pauli readout realization is wanted, tensor a fixed $|+\rangle$ probe and include its $X$ multiplying this CNOT: an appropriately conjugated CCZ on probe, graph bit and target gives that Hermitian Clifford as the pulled-back $X$. The extra probe is unchanged by the first layer. Conversely an isolated fixed $|+\rangle$ with a $T$ phase cannot generally be represented as a computational graph by the Hadamards used here; this is a distinct residual regime.

The ordinary [shallow magic analysis](https://doi.org/10.1103/PRXQuantum.6.010337) and [affine-quadratic Clifford formulas](https://arxiv.org/abs/quant-ph/0304125) provide the background. The point of the present restriction is to force row-wise affine behavior from translation of a nonlinear graph, while retaining uniform low-degree global tests. None of these statements settles unrelativized P versus BQP.

Run `python3 verify_factor_cubic_quadratic_graph_readout.py` in normal mode. The finite exact replay compares direct graph restriction and conjugation with the support and phase tests, checks row radical and covariance, and exercises the quantitative gap on small circuits.
