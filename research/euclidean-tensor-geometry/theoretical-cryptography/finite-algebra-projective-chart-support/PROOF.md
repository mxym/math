# Sparse support and a multiplicity barrier for projective charts

## The model and theorem

A finite-algebra network consists of a finite collection of variables, each with an explicitly tabulated finite-dimensional unital commutative \(\mathbb Q\)-algebra. Its configurations are tuples of complex characters of the variable algebras. A supplied tree of bags contains each variable on a connected subtree. Every local constraint is a rational algebra element on the tensor algebra of a subset of some bag and imposes that its value under the configuration is zero. We retain only configurations satisfying all constraints. The empty tensor is \(\mathbb Q\). We are given two sums of local observables, \(A=\sum_i a_i\) and \(B=\sum_i b_i\), with each summand assigned to a bag that contains its variables.

The fixed chart takes the value \(A/B\) only on configurations with \(B\ne0\). We do not cancel a common numerator-denominator factor and assign a value at its undefined configurations. Suppose that B is real on all feasible configurations. Given a promise that there are at most D distinct defined values, there is a deterministic algorithm, polynomial in D, explicit input bit length and the largest bag-algebra dimension, that constructs the exact squarefree monic polynomial \(C\in\mathbb Q[T]\) with precisely those distinct values as roots. The algorithm can also return a rational polynomial interpolating the **weighted** sums of even powers of the denominator at the roots. A and B can separately take exponentially many values; no bound is required on their local or partial joint supports. The defined ratios themselves are allowed to be complex.

If all defined ratios are real, the same procedure can certify when their number exceeds D. If A is also real, the data additionally decide whether the projective point at infinity \([1:0]\) is attained, treating the zero pair \((0,0)\) as undefined. In contrast, computing the *number of configurations* at a specified chart value is \(\#P\)-hard even for width zero, Boolean variable domains, affine integer A and B, no feasibility constraints, and known nonempty ratio support equal to \(\{1\}\). The hardness is by a one-query counting reduction with polynomial-time subtraction. The weighted interpolation polynomial in the positive result is not an unweighted multiplicity certificate.

For most applications it is enough to assume each local summand of B has real spectrum in its algebra. This condition can be checked over \(\mathbb Q\) by squarefree characteristic polynomials and real-root counting. For the real-projective version the same sufficient condition can be used for the local summands of A.

## 1. Exact mixed moments on the tree

Here we give the local arithmetic and bit bounds directly. Pass each variable algebra to its reduced quotient, applying the quotient map to all local data. In characteristic zero the nilradical is the kernel of the trace pairing \((u,v)\mapsto\operatorname{Tr}(M_{uv})\), with \(M_z\) multiplication by z. Indeed over \(\mathbb C\) a local Artinian component contributes \(\ell\chi(u)\chi(v)\) for its length \(\ell>0\); different components give independent character coordinates. Computing this kernel and the quotient requires rational linear algebra on the given table, not a field decomposition. If a variable algebra is zero, there are no configurations and the answer is \(C=1\). Tensoring the remaining reduced algebras preserves their finite étale property. After complexification each bag algebra is a product with one complex coordinate per tuple of characters.

Represent the indicator of a constraint \(q=0\) by the identity \(e\) of the ideal \(\ker M_q\) in its local reduced algebra. Compute e by requiring \(e\in\ker M_q\) and \(eu=u\) on a rational basis of the kernel. The ideal has an identity because the algebra is finite étale; the zero ideal has identity 0. On character coordinates e equals 1 at vanishing q and 0 otherwise. For a separator-to-bag map \(\iota:E\to F\), use the adjoint
\[
 \operatorname{Tr}_{E}(ha)=\operatorname{Tr}_{F}(u\iota(a))\qquad(a\in E)
 \tag{1}
\]
to send an element \(u\in F\) to \(h\in E\). The trace pairing on E is nondegenerate. On complex character coordinates this is ordinary unnormalized summation over the extensions of a character, by testing (1) on coordinate idempotents. A character with no extension receives zero. Thus all operations before recovery can take place in explicit rational tensor algebras of bag or separator size.

Let \(m=2D+2\). Use a bivariate moment jet of total degree m in the basis \(u^i v^j/(i!j!)\), discarding all higher terms. Jet multiplication on stored coefficients is
\[
 (f*g)_{ij}=\sum_{p=0}^i\sum_{q=0}^j
     \binom{i}{p}\binom{j}{q}f_{pq}g_{i-p,j-q}.
 \tag{2}
\]
This is truncated polynomial multiplication expressed with binomial factors. A bag with scaled contributions \(a,b\) has local jet \((a^i b^j)_{i+j\le m}\); a constraint indicator multiplies it by the constant jet e. Use \(0^0=1\) as usual for such coefficients. Root the bag tree. At each node multiply all local jets and child messages embedded from their separators, and apply (1) coefficientwise to the parent separator, or to \(\mathbb Q\) at the root. Child subtrees share no variables outside the parent bag by the running-intersection property. Conditioning on a bag, compatible child assignments therefore combine independently in a Cartesian product. Equation (2) forms powers of the sums of their contributions; (1) sums each extension once. Induction gives, at the root,
\[
 L_{ij}=\sum_{\text{feasible }\omega}(sA_\omega)^i(sB_\omega)^j,\qquad i+j\le m,
 \tag{3}
\]
for a common positive integer scale s. A or B absent from a bag is treated as zero there. The construction never requires testing the nonlocal condition \(B=0\).

For bit bounds, choose s to clear the denominators of the finitely many rational multiplication matrices of local observables. Its bit length is at most the sum of those denominator bit lengths. Every scaled local character value is then an algebraic integer. Its absolute value is at most the maximum row sum of the corresponding integral matrix. Let Q bound the sum of those local row-sum bounds plus 1, and let \(U\) be the product of the reduced variable dimensions. A completed message coefficient of bi-index \((i,j)\) takes at every local character an algebraic integer value of modulus at most \(UQ^{i+j}\): it is a sum, over some subset of compatible extensions, of products of powers of scaled partial sums. This statement applies after combining any subset of child messages and local jets, not just at the root. The logarithm of \(UQ^m\) is polynomial in the input size, m, and the largest possible bag dimension.

To bound the rational *coordinates* of such an element independently of depth, fix a table basis \((u_k)\) in any bag or separator. Choose a common integer \(\delta\) making all \(M_{\delta u_k}\) integral and use the scaled basis. Its trace Gram matrix is invertible and integral, with polynomial entry bit length in the table data. A vector whose character values are algebraic integers of magnitude at most H has trace products with each \(\delta u_k\) that are rational algebraic integers, hence integers. In absolute value they are bounded by the dimension times H times the maximum character magnitude of the scaled basis elements. Solving through the fixed Gram matrix bounds all coordinate bit lengths by a polynomial in the table size and \(\log H\), via the determinant/minor bound. All bag and separator tables, embeddings, traces, kernel bases and exact solves have polynomial bit cost in their maximum dimension and input size. The number of jet indices is \(O(m^2)\). Combining a new message uses polynomially many rational operations on polynomially sized numbers, and the outputs at each stage have the same absolute bound above. Thus no height blowup propagates down a deep tree. In particular (3) consists of rational algebraic integers, hence exact integers.

## 2. Homogenized support and the zero chart boundary

For \(0\le j\le 2D\), keep the one diagonal of mixed moments
\[
 P_j=L_{j,m-j}.
\]
Since \(m-j\ge2\), all configurations with \(B=0\) contribute zero, including those with \(A\ne0\). Collecting the other terms by their distinct ratios \(\lambda\) gives
\[
 P_j=\sum_\lambda w_\lambda\lambda^j,\qquad
 w_\lambda=\sum_{\omega:\,B_\omega\ne0,\ A_\omega/B_\omega=\lambda}
                 (sB_\omega)^m .
 \tag{4}
\]
Every weight is strictly positive because B is real, B is nonzero on the indicated terms, and m is even. In particular \(P_0=0\) if and only if the chart has empty support; then return \(C=1\). This positive weighting matters. For instance, if arbitrary complex B were permitted, take one variable z, \(z^{m+1}=1\), and \(A=B=z\). Every configuration is defined with ratio 1, but this diagonal has \(P_j=\sum_z z^m=0\) for every j.

For nonempty support write r for the number of ratios. The Hankel matrix \(H_k=(P_{i+j})_{0\le i,j<k}\) factors as \(V_k\operatorname{diag}(w_\lambda)V_k^{\mathsf T}\), where \(V_k\) has a column \((1,\lambda,\ldots,\lambda^{k-1})^{\mathsf T}\) for each ratio. Over \(\mathbb C\), \(H_r\) is invertible by the Vandermonde determinant and nonzero weights, and no larger \(H_k\) is invertible. Under the promise \(r\le D\), take the largest nonzero leading determinant, not the first place at which it becomes zero. Solve
\[
 H_r(c_0,\ldots,c_{r-1})^{\mathsf T}
     =-(P_r,\ldots,P_{2r-1})^{\mathsf T}.
\]
The true monic polynomial of the ratios solves this recurrence by (4), and uniqueness gives \(C\in\mathbb Q[T]\) exactly. Alternatively, Galois automorphisms permute the local configurations and the feasible nonzero denominators, so they permute the defined values. This reconstruction makes no cardinality assertion above D in the general complex case. If the ratios are real, \(H_{D+1}\) is a weighted Gram matrix of rank \(\min(D+1,r)\); this detects excess support and recovers the true rank when within bound.

If desired obtain the polynomial W of degree \(<r\) with \(W(\lambda)=w_\lambda\) by solving \(\operatorname{Tr}_{\mathbb Q[T]/C}(WT^j)=P_j\) for \(0\le j<r\). This is nonsingular because C is squarefree; the identity at roots follows from the Vandermonde matrix. Divide W by \(s^m\) to weight with \(B^m\) rather than \((sB)^m\). All of these operations use only rational arithmetic of polynomial bit complexity. The recovery step is classical Prony or an affine version of a catalecticant method: \(\binom mjP_j\) is the coefficient of \(X^{m-j}Y^j\) in \(\sum_\omega(sB_\omega X+sA_\omega Y)^m\). The point is how this diagonal is produced and made valid on the designated chart.

For the real-projective variant, the same moments (3) also tell whether infinity occurs if A is real on all feasible configurations. Homogenize \(C\) as \(\widetilde C(a,b)=b^r C(a/b)\), interpreted as a polynomial at \(b=0\). With \(r=0\) take \(\widetilde C=1\). Compute
\[
 I_\infty=\sum_{\text{feasible }\omega}
      \big(sA_\omega\,\widetilde C(sA_\omega,sB_\omega)\big)^2 .
\]
The summand is a polynomial of total degree \(2r+2\le m\), so (3) suffices. For \(B\ne0\) the summand vanishes by the recovered support; for \(A=B=0\) it vanishes because of the leading factor. At \(B=0,A\ne0\) it is \((sA)^{2r+2}>0\), since C is monic and A real. Thus this one additional evaluation detects the exact projective support at infinity without identifying zero denominators individually.

## 3. Unweighted multiplicities are hard at one known value

Take a counting-Subset-Sum instance with positive integers \(a_1,\ldots,a_n\) and positive target t. A witness is a subset of the *labelled* input positions, permitting repeated weights. Let independent Boolean characters \(x_1,\ldots,x_n,y\) all range over \(\{0,1\}\) by using the algebra \(\mathbb Q[X]/(X^2-X)\) at each singleton bag. A tree joining the singleton bags has width zero. Impose no local constraints. For \(L>t+\sum_i a_i\), set the two affine additive observables to
\[
 A=B=\sum_i a_i x_i-t+Ly .
\]
The integer L has polynomial bit length. If \(y=1\), every configuration is defined, so the support is nonempty and equals \(\{1\}\). If \(y=0\), exactly the subsets summing to t have \(A=B=0\) and are outside the specified chart. Consequently the number of defined configurations at 1 is exactly \(2^{n+1}-\#\mathrm{SubsetSum}(a,t)\). A polynomial-time exact multiplicity procedure would allow subtraction and compute the original count. The proof does not assume a separation of complexity classes. The promised width-zero version is in \(\#P\) in the usual witness-counting sense by checking the displayed arithmetic on guessed Boolean states.

For completeness the standard counting reduction to labelled positive Subset Sum can be seen without invoking an oracle. Encode a 3-CNF with one decimal position per variable and one per clause. For each variable create one number for each of its two assignments with digit 1 in that variable position; in each clause position its digit is the number of literal occurrences satisfied by that choice. Add two clause-only slack numbers with clause digits 1 and 2. The target digits are 1 on variables and 4 on clauses. Even choosing all the numbers gives no carry (a clause receives at most 3 contribution units plus slack 3). Any solution chooses exactly one assignment number per variable. A clause with k true literal occurrences can attain 4 exactly when \(k\in\{1,2,3\}\); then the slack bit pair summing to \(4-k\) is unique. The count is therefore preserved, including shorter clauses and repeated literal occurrences. One may add a fresh variable forced true if necessary to ensure a positive target and a nonempty input without changing the count. Starting from a Boolean circuit verifier, a standard 3-CNF gate encoding gives a unique auxiliary assignment per input wire assignment, so the starting \(\#3\)-CNF counting problem is \(\#P\)-hard. This establishes the claimed one-query counting reduction, not a parsimonious reduction from Subset Sum to the complementary chart count.

This obstruction depends on the supplied representation of the chart or the actual zero pair, not on a rational function continued after cancellation. Where all denominators are known never to vanish, this particular one-value count obstruction does not apply.

## 4. Example and scope

For a width-one star, let h range over the two complex characters with \(h^2+1=0\), let \(x_i\in\{0,1\}\) independently, and take
\[
 B=\sum_{i=0}^{n-1}2^i x_i-2^{n-1},\qquad A=hB
\]
for \(n\ge1\). Each term of A is local on a bag \(\{h,x_i\}\) or on \(\{h\}\). The denominator B takes every integer in \([-2^{n-1},2^{n-1}-1]\), including 0. A and B can thus have exponential numbers of values, while the chart has the two ratios \(\pm i\) and recovered polynomial \(T^2+1\). This shows that an unweighted small-support result on A or B alone does not provide the chart result.

An effective chart-support polynomial may serve as a host if separately proved to cover the actual digit roots in a factorization problem. No factor-coverage theorem for general integers, cryptographic scheme, or promised key distribution follows. The result concerns a rational finite-algebra constraint model, a projective chart, and an exact counting distinction internal to that model.
