# Exact quadratic marginals on compressed contraction DAGs

Let \(N\ge2\) be given in binary, \(R=\mathbb Z/N\mathbb Z\), and \(\zeta_m=\exp(2\pi i/m)\). A leaf of a contraction DAG is a function on \(R^b\) of the form
\[
{\bf1}_{Ax=c}\,\zeta_{2N}^{Q(x)} ,
\]
where \(Ax=c\) is a system of linear congruences over \(R\) and \(Q\) is an integral polynomial of degree at most two, periodic modulo \(2N\) under \(x_i\mapsto x_i+N\). Ordinary \(N\)-th root phases are included by using \(2Q\). A gate takes one or two earlier functions, identifies any specified coordinates, multiplies their values, and sums over a specified subset of the resulting distinct coordinates. The other coordinates are the new boundary. Reusing a node reuses its function; on expansion, each occurrence has its own hidden summation coordinates. Let \(w\) be the maximum boundary arity, including leaves. The DAG and all wirings are given explicitly, but the expanded contraction can be exponentially larger.

**Theorem.** At every gate the boundary function is either zero or has an exact description
\[
f(x)=
\begin{cases}
 C\,\zeta_{2N}^{q(u)},&x=x_0+Pu,\\
 0,&x\notin x_0+\operatorname{im}P ,
\end{cases} \tag{1}
\]
where \(P\) has at most as many columns as boundary coordinates, \(q\) is an \(N\)-periodic quadratic polynomial modulo \(2N\), and its value modulo \(2N\) is independent of the choice of \(u\) above \(x\). The nonzero scalar \(C\) can be represented by a single \(8N\)-th root of unity times a product of square roots of positive rational powers; the rational bases and signed exponents are stored in binary, not multiplied out. There is a deterministic computation of (1) in bit time polynomial in the DAG description, \(w\), and \(\log N\), without a supplied prime decomposition of \(N\). In particular it gives the exact phase as well as the magnitude and support.

## 1. One quadratic affine marginal

First consider a single phase \(\zeta_{2N}^{Q(x,z)}\) on an affine system in boundary \(x\) and hidden coordinates \(z\), summed over \(z\). All ranks and dimensions below refer to this one gate, not the expanded DAG.

Using integer Smith form with transformations on lifts of the congruence matrices, an affine solution set can be found or shown empty. When nonempty it can be parameterized as \(v_0+Ut\), \(t\in R^s\), with \(s\) at most the number of original coordinates. Every point is then represented \(|\ker U|\) times. The same Smith reduction gives images, kernels, their cardinalities, and lifts of specified vectors in the image. For example a diagonal equation \(du=b\bmod N\) is solvable if \((d,N)\mid b\), and then has \((d,N)\) solutions. These operations have polynomial bit complexity by [Kannan and Bachem](https://doi.org/10.1137/0208040).

Let \(x=x_0+Vt\) be the boundary projection of \(v_0+Ut\). If this linear equation has a solution \(t\), choose one, and write all its solutions as \(t+Ww'\), with \(\operatorname{im} W=\ker V\). Sum over the free vector \(w'\in R^r\); each element of \(\ker V\) occurs \(|\ker W|\) times. The desired marginal equals this sum divided by the constant \(|\ker U|\,|\ker W|\). The pulled-back exponent has the form
\[
Q(v_0+U(t+Ww'))=b(t)+q_0(w')+2\ell(t)^{\mathsf T}w' \pmod{2N}, \tag{2}
\]
where \(q_0(0)=0\), \(b(t)\) is quadratic, and \(\ell(t)\) is linear over \(R\). All terms on the right are well-defined. In fact the cross coefficients in an \(N\)-periodic polynomial modulo \(2N\) are even, by shifting one involved variable by \(N\) and subtracting the shift evaluated at zero in the other. The polarization of \(q_0\) is similarly an even matrix, say \(2B\) with \(B\) symmetric over \(R\).

Set \(H=\ker B\). On \(H\) the function \(q_0\) is additive; since the exponent of \(H\) divides \(N\), its values modulo \(2N\) are even. Choose a fixed \(\ell_0\) satisfying
\[
2\ell_0^{\mathsf T}h=-q_0(h)\pmod{2N}\qquad(h\in H). \tag{3}
\]
Such a choice always exists: every character of a subgroup of \(R^r\) extends to \(R^r\). In Smith coordinates this follows for each subgroup generator \(de_i\), \(d\mid N\), because the value of an additive map \(H\to R\) there is killed by \(N/d\) and hence is a multiple of \(d\). Equation (3) can be solved over \(R\) on subgroup generators after identifying the even residues modulo \(2N\) with \(R\). This does not invert \(2\) in \(R\).

Translation of the \(w'\)-sum by \(h\in H\) multiplies it by \(\zeta_{2N}^{q_0(h)+2\ell(t)^{\mathsf T}h}\). Thus the sum vanishes unless \(\ell(t)-\ell_0\in H^\perp=\operatorname{im}B\). The equality follows from symmetry and the equality of the two subgroup orders under the perfect character pairing on \(R^r\). If the condition holds, choose \(c'\) with \(Bc'=\ell_0-\ell(t)\). Translating \(w'\) by \(c'\) yields the fixed scalar
\[
G_0=\sum_{w'\in R^r}\zeta_{2N}^{q_0(w')+2\ell_0^{\mathsf T}w'}
\]
times the phase
\[
\zeta_{2N}^{\,b(t)+q_0(c')+2\ell(t)^{\mathsf T}c'}.
\]
The fixed scalar does not vanish: in the squared absolute value, replace the difference of the two variables by \(h\); the sum over the other variable is zero unless \(h\in H\), and (3) then makes the phase one. Hence \(|G_0|^2=N^r|H|\). The even-modulus correction in (3) is essential. For instance \(N=2\) and \(q_0(w')=2(w')^2\bmod4\) have zero polarization but a nontrivial character on the radical.

The affine solution system
\[
x=x_0+Vt,\qquad Bc'=\ell_0-\ell(t)
\]
therefore describes exactly the support after projection to \(x\). Choose one solution and a generating matrix for the projected homogeneous module with at most \(\dim x\) columns, again by Smith form. For each column choose a lift to \((t,c')\). This makes \((t,c')\) affine in the new boundary parameter \(u\), and substituting gives a quadratic polynomial \(q(u)\) with the required periodicity. Independence of the choice of parameter follows because each lift gives the same original marginal and the fixed scalar is nonzero. This proves (1) for a single marginal, with scalar \(G_0/(|\ker U|\,|\ker W|)\).

To obtain \(G_0\) exactly, lift to the sum over \((\mathbb Z/2N)^r\) and divide by \(2^r\), using the \(N\)-periodicity. Apply [Cai, Chen, Lipton and Lu, Theorem 1.1](https://arxiv.org/abs/1005.2632), which evaluates a quadratic sum of explicitly given dimension in polynomial bit time. Their reduction factors and Appendix A evaluate the nonzero answer as a product of integer powers, additive-character phases of moduli dividing \(2N\), and one-variable Gauss values with phases among the eighth roots of unity and square-root magnitudes. All these local factors fit the stated scalar representation; the common phase modulus \(8N\) suffices.

## 2. Repeated contractions

Represent each nonzero child by (1). After coordinate identifications, impose \(x_i=x_{0,i}+P_i u_i\) for each child. In the joint sum the auxiliary \(u_i\) can be summed explicitly in place of evaluating a choice of parameter: above a point in the child's support there are exactly \(|\ker P_i|\) choices, all with the same phase. Divide by these two constant cardinalities (or just one at a unary gate). The resulting inner expression is exactly a single affine system with a quadratic exponent \(\sum_i q_i(u_i)\) in \(O(w)\) working coordinates. The previous section eliminates its hidden coordinates and restores form (1). The product of the child scalars multiplies the scalar of this marginal; a zero child gives a zero parent. Leaves are obtained by the same calculation with no hidden coordinates.

A gate introduces polynomially many explicit small rational bases for its scalar, with binary length polynomial in \(w,\log N\) and the gate description. Across the DAG one can index all these bases once and maintain a vector of binary exponents. Reuse only adds such exponent vectors, so their bit lengths grow at most linearly with DAG depth, up to the sizes of the local exponents. Phase exponents are added modulo \(8N\). This proves the stated complexity without materializing the expanded network or its possibly exponentially long scalar magnitude.

For example, with a fixed two-coordinate quadratic phase kernel \(T_N(x,y)\), the cyclic sum of products of \(N\) copies of \(T_N\) is the trace of \(T_N^N\). Repeated contractions by binary powering followed by diagonal identification and summation use \(O(\log N)\) gates. In this family the binary integer \(N\) is the only varying input, even though the original cycle has \(N\) vertices.

## Precedents and scope

Affine support and quadratic relative phase are standard in stabilizer theory: see [Hostens, Dehaene and De Moor, §V](https://arxiv.org/abs/quant-ph/0408190) for arbitrary local dimension, [Bermejo-Vega and Van den Nest, Theorem 8](https://www.rintonpress.com/xxqic14/qic-14-34/0181-0216.pdf) for finite Abelian groups (relative amplitudes up to global phase), and [Liu and Meng, Appendix F](https://arxiv.org/abs/2611.22899) for the binary affine signature class. The local exact numerical sum is the cited result of Cai, Chen, Lipton and Lu. The assertion here is the simultaneous boundary description for a **compressed** contraction DAG of affine quadratic factors over a binary-given modulus, with exact multiplicative scalar bookkeeping and the even-modulus radical correction. It makes no assertion for general tensor networks or for circuits with nonquadratic phases.
