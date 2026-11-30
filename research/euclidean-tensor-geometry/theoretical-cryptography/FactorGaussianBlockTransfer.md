# Clifford-encoded Gaussian transfer fails on the last four real banks

This is a gate-derived structured block test, distinct from [long-tail leakage](FactorMirrorMonomialTransport.md) and from a search over wire layouts. We preselect the last four whole banks on each frozen circuit. The proposed replacement is a fermionic Gaussian/covariance transfer in a Clifford encoding. A Gaussian block would propagate its Majorana data without a full state vector (see [Bravyi's fermionic linear optics representation](https://arxiv.org/abs/quant-ph/0404180)). We give two refusal certificates for this block, one for exact parity-preserving Gaussian dynamics and one for a uniform quadratic approximation to the actual readout effect. No full input bias is used by either test.

## Exact parity obstruction from one XOR convolution and a column

Use the global X gauge. The true four-bank operator is
$$U=D_D R_C D_B R_A,$$
where $D_M$ is the diagonal CCZ phase of matching $M$ and $R_M=H^{\otimes n}D_MH^{\otimes n}$. All four matchings are taken from the written suffix, in the written order. For a string $z$ let $r_M(z)$ be the number of nonzero triple restrictions of $z$. Then
$$R_M(x,y)=K_M(x\oplus y),\qquad
K_M(z)=4^{-m}3^{m-r_M(z)}(-1)^{r_M(z)+|z|},$$
where $m=n/3$. Consequently the exact diagonal is
$$U(x,x)=D_D(x)\,[ (K_AK_C)*D_B ](x),$$
with unnormalized XOR convolution and pointwise product $K_AK_C$. Its squared magnitude removes the last sign. The two kernel factors have the same weight parity, which drops out of their product. This computation uses just one symbolic diagonal convolution, not the $2^n$ columns of the block.

If $X^aZ^b$ conjugates $U$ to $U$ or $-U$, then the squared diagonal is invariant under translation by $a$. A nonzero Walsh coefficient at $f$ forces $f\cdot a=0$. Thus if the nonzero frequencies span $\mathbb F_2^n$, necessarily $a=0$. A nonzero diagonal entry then forces the plus sign. With $a=0$, nonzero entries $U(x,0)$ force $b\cdot x=0$. If the support of this **one column** spans the whole binary space, necessarily $b=0$. Its construction starts directly from the explicit column $K_A$, multiplies by $D_B$, uses one remaining reflected bank and multiplies by $D_D$.

Both witness ranks can be certified at the odd prime 65521: all entries are dyadics and every nonzero residue is a genuinely nonzero rational coefficient. XOR convolution uses unnormalized Walsh and divides by $2^n$ modulo the prime. The forward column and the squared diagonal both avoid floating-point arithmetic. On each actual block both ranks are full. It follows that no nonidentity Pauli commutes or anticommutes with $U$. In any Clifford encoding a conventional fermionic Gaussian unitary commutes with its fermion parity, which is a nonidentity Pauli in that encoding. Thus **none of those exact Gaussian blocks represent the written four-bank operator**. This criterion does not assume a Jordan–Wigner wire order and does not exclude an arbitrary non-Clifford encoding or a parity-breaking enlarged model.

## Uniform covariance approximation to the actual detector

Give the approximate receiver more freedom than an actual Gaussian circuit. It may replace the exact backward image $O_B$ of this block's designated Pauli by **any** operator of Majorana degree at most two in any Clifford-encoded Pauli frame. Constants, linear terms and quadratic terms are all allowed. Regardless of coefficients and encoding such an operator has Pauli support size at most
$$K=1+2n+\binom{2n}{2}.$$
In the normalized Hilbert–Schmidt inner product, Pauli labels are orthonormal. The nearest possible approximation by $K$ arbitrary Pauli entries is retaining the largest squared coefficients, which is a relaxation of requiring a valid Majorana frame. The omitted squared coefficient mass is therefore a lower bound on the squared normalized Hilbert–Schmidt error of the proposed covariance receiver. Operator norm dominates this normalized norm, so the same obstruction applies to a **uniform** operator-error certificate on a physical bias.

The coefficients of the true readout are computed as exact dyadics in the alternating frame. The last local reflection takes $Z_t$ to $Z_t(I+X_u+X_v-X_uX_v)/2$. Pull these four signed terms across the previous three banks. The local CCZ transfer is given by the Walsh derivative of the triple sign: a zero conserved word leaves the other word unchanged, and otherwise each allowed change has coefficient $\pm1/2$, with the no-change coefficient $+1/2$. An allowed change is orthogonal to the conserved word and the nonzero change sign is $(-1)^{1+|g|}$. In the Fourier-conjugate case the axes swap and extra sign is trivial on exactly that orthogonality support. At every merge sum the integer signed numerators, not absolute values. Using the common dyadic denominator makes the squared mass exactly rational; the checker asserts that the total is one.

| Wires / total banks | Diagonal-square Walsh rank | First-column support rank | Covariance count allowance $K$ | Unavoidable squared missing mass | Uniform norm lower bound |
|---|---:|---:|---:|---:|---:|
| 15 / 16 | 15 | 15 | 466 | $2153/4096$ | 0.7250 |
| 18 / 10 | 18 | 18 | 667 | $14551/32768$ | 0.6663 |

Both are far outside the uniform $0.05$ bias-error target. A large operator-norm difference is **not** a lower bound on the error of its expectation for the actual specified input, and does not refute an input-aware approximation. Higher-degree decomposable readouts, joint contractions across several different encodings, and approximation at other block boundaries are likewise not covered.

## Cost and replay

Both proposed shortcuts refuse before constructing a new solver. There is no certified alternative bias to time. Seven cold, interleaved, single-thread runs pinned to one logical CPU included matching generation and both full structural checks. Median wall was about **150.83 / 356.57 ms** for refusal versus **52.57 / 76.94 ms** for the complete [alternating Fourier frame](FactorAlternatingFourierFrame.md) on the same run. The latter still evaluates the actual physical bias. These measurements do not claim any performance limit for a better Gaussian test.

Run `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 verify_factor_gaussian_block_transfer.py --test` with NumPy 2. The optional controls form 16 small independent exact modular block matrices, compare the full diagonal and the first column, and compare every pulled-back Pauli coefficient. No general statement about P versus BQP follows.
