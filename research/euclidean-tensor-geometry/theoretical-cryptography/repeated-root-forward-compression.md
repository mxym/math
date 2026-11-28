# Asynchronous repeated-root compression for known ideal-quotient probabilities

Repeated roots allow one to aggregate the forward mass of an affine ideal fiber without enumerating that fiber. Different reduced factors may have completely unrelated multiplicity cutoffs. One cannot generally multiply their separate masses: the same coefficient variables feed all factors. The compression below keeps their dependence in a single joint table, while dividing the repeated-root length by the characteristic at every stage.

## 1. Model and result

Let \(F=\mathbb F_q\) be explicitly represented, of characteristic \(p\), let \(P=p^k\), and let \(h\in F[U]\) be monic squarefree of degree \(s\ge1\), with no restriction on its constant term. Put
\[
 S=F[U]/(h(U)),\quad R=F[X]/(h(X^P)).
\]
Given a monic divisor \(g\mid h(X^P)\) and a specified point \(c\) of \(R/(g)\), compute
\[
 {\cal M}(c)=\Pr[Z\bmod (g)=c],\qquad
 Z=\sum_{i=0}^{P-1} X^i Z_i(X^P). \tag{1}
\]
Each \(Z_i\) is a known independent \(S\)-valued random variable with an explicit rational probability table. Tables need not be identical, full support, or factored across components of \(S\). A separate input format gives independent scalar coefficients of \(Z\) in its degree-\(<sP\) power basis, each with an \(F\)-valued rational table. Both formats are covered.

**Theorem.** The probability in (1) is exactly computable by deterministic arithmetic, with bit complexity bounded by
\[
 \operatorname{poly}(\text{input length},s,P,\log q)\,q^{p s}, \tag{2}
\]
without being given an irreducible factorization of \(h\). In the scalar-coefficient input format the exponent \(ps\) in (2) can be replaced by \(p\,d\), where \(d\) is the total degree of the distinct factors of \(h\) on which the ideal quotient is nontrivial. For example, fixed characteristic and \(q^d\) bounded by a polynomial in the input length give exact polynomial time; \(d\) need not be constant. The dependence on the repeated-root length \(P\) is only polynomial even when the fiber and its quotient both have exponentially many points. For an explicit \(S\)-table input it is useful to retain polynomial bounds in those given table lengths independently of this active-degree optimization.

This covers multiple **given** \(R\)-linear maps from the same scalar-ring source together. A map \(Z\mapsto(a_1Z,\ldots,a_mZ)\), with known \(a_j\), has ideal kernel. A specified joint image point, if consistent, is the image of one affine ideal fiber, whose probability is (1). One can represent the specified point from the start by its coset, or compute the coset description by ordinary linear algebra on the known map and given coordinates; the relevant ideal generator is \(\operatorname{lcm}_{j}(h(X^P)/\gcd(a_j,h(X^P)))\). This is a statement about probabilities of fully declared forward laws, not estimation of an unknown input, decoding, or a concrete cryptographic system.

## 2. Centers, multiplicities, and exact target data

As an \(S\)-algebra, \(R\) is \(S[X]/(X^P-U)\): substituting \(U=X^P\) gives the stated coefficient basis and both sides have dimension \(sP\) over \(F\). The Frobenius \(a\mapsto a^P\) is an automorphism of the finite reduced ring \(S\). Thus \(U=a^P\) for a unique \(a\in S\), and
\[
                    X^P-U=(X-a)^P. \tag{3}
\]
This includes a component \(a=0\) if present; no inverse of a center is used.

For exposition, write \(S=\prod_j S_j\) as a product of fields, with \(d_j=\dim_F S_j\), and let \(a_j\) be its center. Every ideal in \(S_j[X]/((X-a_j)^P)\) is \(((X-a_j)^{r_j})\), for a unique \(0\le r_j\le P\). Pick a polynomial representative \(c_0\) of the given residue \(c\) and project its coefficient blocks to \(S_j\). The desired event is the joint conjunction
\[
                    Z^{(j)}\equiv c_0^{(j)}\pmod{(X-a_j)^{r_j}}
                    \quad\text{for every }j. \tag{4}
\]
The lifts used in (4) affect none of the following calculations.

An irreducible factorization is not required. Let \(\widetilde h\in F[X]\) be obtained by applying inverse \(P\)-Frobenius to the coefficients of \(h\); then \(h(X^P)=\widetilde h(X)^P\). Its irreducibles are squarefree. With residual polynomial initially \(g\), successive operations
\[
 G_{\ge t}=\gcd(\text{residual},\widetilde h),\quad
 \text{residual}\leftarrow \text{residual}/G_{\ge t}
 \qquad (t=1,\ldots,P)
\]
make \(G_{\ge t}\) the product of the distinct irreducibles with multiplicity at least \(t\) in \(g\). Set \(G_{\ge0}=\widetilde h,\ G_{\ge P+1}=1\). Taking ratios \(G_{\ge t}/G_{\ge t+1}\) and applying coefficientwise \(P\)-Frobenius produces pairwise coprime factors \(h_t\) of \(h\), grouping exactly the CRT components with common cutoff \(r=t\). Use the nonconstant \(S_t=F[U]/(h_t)\) as the components in place of irreducible factors. They may be products, but all the calculations in (3)–(4) are componentwise identities and do not require a field within a component.

The centers can also be obtained without factorization: on each \(S_t\), \(b\mapsto b^P\) is a bijective \(\mathbb F_p\)-linear transformation on an explicit basis. Form and invert its matrix, using polynomial-time arithmetic in \(s,\log q\) and \(\log P\). The monomials \(X^{i+jP}\) are exactly block \(i\), coordinate \(U^j\); grouping them preserves independent blocks under scalar coefficient independence. Reducing each block to a given CRT product is a known linear map over \(F\).

## 3. Synchronized compression with different branches

Consider any stage of length \(L=pM\), with component cutoffs \(r_j\in[0,L]\), centers \(a_j\), and independent rows \(W_i\) in the joint ring of the remaining components. Allow the rows to be unnormalized nonnegative measures. For component \(j\), use
\[
  (X^{M})^b=\bigl(a_j^{M}+(X-a_j)^M\bigr)^b .
\]
For a group at positions \(i,i+M,\ldots,i+(p-1)M\), define
\[
 U_{\ell,i,j}=\sum_{b=\ell}^{p-1}\binom b\ell(a_j^M)^{b-\ell} W_{i+bM,j}
 \quad(0\le\ell<p),\qquad
 W^{(j)}(X)=\sum_{\ell=0}^{p-1}(X-a_j)^{\ell M}U_{\ell,j}(X), \tag{5}
\]
where \(U_{\ell,j}(X)=\sum_{i=0}^{M-1} U_{\ell,i,j}X^i\). All transforms in (5) are local to one group and invertible triangular over the component. For the target data, apply the same transformation to the known current target polynomial.

Write \(r_j=k_jM+b_j,\ 0\le b_j<M\). Then (4) is equivalent, exactly, to:
- all the coefficients of \(U_{\ell,j}\) at \(\ell<k_j\) being their prescribed values;
- if \(b_j>0\), \(U_{k_j,j}\) agreeing with its target modulo \((X-a_j)^{b_j}\);
- no further constraint for this component.

Indeed a degree-\(<M\) polynomial is zero modulo \((X-a_j)^M\) exactly when it is zero, also over the product \(S_j\) by monic division. Apply this fact to the first block and then divide by \((X-a_j)^M\) and repeat. The last partial block is the ordinary remainder assertion. At \(r_j=L\) all blocks are fixed; at \(r_j=0\) they are all free.

Let \(J'=\{j:b_j>0\}\). The new joint alphabet is \(S'=\prod_{j\in J'}S_j\), with an empty product interpreted as a singleton. For each \(0\le i<M\), form its unnormalized measure by summing the product of the \(p\) old row weights over all \(p\)-tuples satisfying the prescribed complete blocks of that group, while retaining the joint output
\[
                           (U_{k_j,i,j})_{j\in J'} . \tag{6}
\]
The indices \(k_j\) can differ, including when several components remain active. Different groups partition the old sites, so their new weights multiply before the remaining constraints. In particular, neither the retained coordinates within one group nor the discarded coordinates need be independent in CRT coordinates. The new instance has length \(M\), cutoffs \(b_j\), targets \(U_{k_j,j}\), and the same centers \(a_j\). Thus one recursion suffices for *all* components; the old factors do not branch into independent subproblems. The partition sum identity is immediate by distributing the finite sums and products over disjoint groups.

At length 1 keep the prescribed value for components of cutoff 1 and sum over others. If all components disappear earlier, multiply all the scalar weights. No conditional normalization or division by a possibly zero event is used.

## 4. Active degree and exact running time

An initial component of cutoff zero can be marginalized out. For a given joint row table, sum over its entries with the same projected value. For scalar coefficients of the original row, build the initial table over the active product using successive finite convolutions: each scalar coefficient adds a random \(F\)-multiple of the known image of \(U^j\). One convolution uses at most \(q^{d+1}\) pairs, instead of expanding the full \(q^s\) original joint table. If \(d=0\), the answer is just the mass 1 of the only quotient point. Otherwise \(d+1\le pd\). The alphabets during compression can only shrink.

At each group of a stage the cost of evaluating (5) and retaining (6) by enumeration is \(q^{p d_{\rm cur}}\) times a polynomial in the explicit algebra data and \(p\); the number of groups over all stages sums to at most \(P/(p-1)\). More exactly the current degree is
\[
 d_{\ell}=\sum_{j:\,r_j\bmod p^\ell>0}d_j
\]
after taking the initial stage separately, when the current length is \(p^\ell<P\). This gives a work sum indexed by active degree and base-\(p\) cutoff digits, not the dimension or cardinality of the final quotient. All target transforms use the same local arithmetic as (5) without enumeration.

With nonnegative rational inputs, use a common denominator for each original independent table (the product of its input denominators suffices). At the scalar-to-row initialization and at each merging step, the new denominator is the product of denominators on its disjoint predecessor blocks. Because the weights are nonnegative subprobability tables throughout, their integer numerators are bounded by these products. All numerator/denominator bit lengths are thus polynomial in the full original bit length. Algebra preprocessing, including grouping the cutoff factors, uses polynomially many finite-field and polynomial operations without integer or finite-field factoring. This proves (2).

The same identity over the semiring of polynomials with nonnegative integer coefficients computes the Hamming-weight enumerator of the declared affine fiber: in the scalar format, start from weight \(1\) for coefficient zero and weight \(T\) otherwise. Each intermediate degree is at most \(sP\), and each coefficient is at most \(q^{sP}\). Thus only a polynomial factor is added to the arithmetic bound. This conclusion concerns the weight distribution of the known fiber, not a representative of any particular weight.

## 5. Why a product over CRT factors can be wrong

Take \(F=\mathbb F_2,\ P=2,\ h(U)=U(U+1)\). Each row is \(A_i+B_iU\), with all four bits independent of parameter \(1/4\). The two CRT coordinates of the row are \(A_i\) and \(A_i+B_i\). Consider the zero quotient label with cutoff 1 at center 0 and cutoff 2 at center 1. Its event is
\[
      A_0=0,\quad A_0+B_0=0,\quad A_1+B_1=0.
\]
The exact probability is \((9/16)(5/8)=45/128\), while multiplying the separate CRT marginal masses gives \((3/4)(5/8)^2=75/256\). The example has nontrivial fibers and no fitted model. Synchronized tables retain this correlation and also remain valid when two surviving partial cutoffs use different branches in (6).

## 6. Corollary: no repeated-root promise on the ambient quotient

Given any monic \(g\in F[X]\), an independent rational scalar input for \(Z(X)\) of length \(n\), and a specified remainder modulo \(g\), the same method uses
\[
 \operatorname{poly}(\text{input length},n,\deg g,p,\log q)\;q^{p\,\deg\operatorname{rad}(g)}
 \tag{7}
\]
bit operations, where \(\operatorname{rad}(g)\) is the product of its distinct monic prime factors. The constant case \(g=1\) is immediate. In particular this applies to any declared forward polynomial ring \(F[X]/(m)\) and any ideal fiber with \(g\mid m\), without a restriction on the multiplicities or the other factors of \(m\). In this application \(n=\deg m\), using the ordinary power basis. The claim is for scalar-coordinate product weights in that basis; a change to an arbitrary dense basis is not an independence-preserving input conversion.

To prove (7), let \(h_0=\operatorname{rad}(g)\), and let \(P\) be the smallest power of \(p\) at least \(\max(n,\deg g,1)\). Then \(g\mid h_0^P\), and \(h_0(X)^P=h(X^P)\) where \(h\) is obtained by applying \(P\)-Frobenius to the coefficients of \(h_0\). Its degree is \(d=\deg h_0\). Pad the independent coefficient input with deterministic zeros to length \(dP\). The forward remainder modulo \(g\) is unchanged: the polynomial drawn is literally the same polynomial and reduction factors through the known map \(F[X]/h_0^P\to F[X]/g\). Apply the theorem in that ambient ring. The padding and all arithmetic outside the exponential factor have size polynomial in \(n,\deg g,p,\log q\); the \(p\)-factor when \(p\) is variable is absorbed because \(P=O(p\max(n,\deg g,1))\), the sum of groups is \((P-1)/(p-1)\), and the bound displays the polynomial factor in \(p\). The initial nontrivial row tables in this padding use only the scalar values in the diagonal copy of \(F\) inside \(S\).

For completeness, the radical does not require factoring into irreducibles. For a nonconstant \(f\) with \(f'\ne0\), set \(b=\gcd(f,f')\); then \(f/b\) is squarefree and
\[
          \operatorname{rad}(f)=\operatorname{lcm}(f/b,\operatorname{rad}(b)).
\]
For \(f'=0\), take its polynomial \(p\)-th root by dividing the exponents by \(p\) and applying inverse Frobenius to coefficients, then recurse on that root. This strictly decreases degree whenever \(f\) is nonconstant. The squarefree assertion follows by looking at each irreducible \(v\): with multiplicity \(r>0\), the valuation of \(f'\) is \(r-1\) when \(p\nmid r\), since \(v'\) is coprime to \(v\), and is at least \(r\) otherwise. This is ordinary positive-characteristic squarefree arithmetic. Thus (7) is independent of how \(g\)'s multiplicities are given or factored.

## Prior scope

- van Lint, [Repeated-root cyclic codes](https://pure.tue.nl/ws/files/2368525/593510.pdf), Sections I–II, gives the binary \((u,u+v)\) and general characteristic repeated-root decompositions, including a multi-root ternary example. These algebraic decompositions are not claimed here as new.
- Castagnoli, Massey, Schoeller and von Seemann, [On repeated-root cyclic codes](https://www.isiweb.ee.ethz.ch/papers/arch/gcasta-mass-inspec-1991-1.pdf), gives the Hasse-derivative description and distance structure. The powers in (5) are a block version of the same basic binomial change of basis.
- Arıkan, [Channel polarization](https://arxiv.org/abs/0807.3917), derives single-prefix recursions for the binary transform. Yao, Fazeli and Vardy, [A deterministic algorithm for computing the weight distribution of polar codes](https://arxiv.org/abs/2102.07362), Definition 1 and Theorem 1, evaluate the weight enumerator of binary polar cosets. A single binary root is the corresponding Pascal/Plotkin special case, up to the ordering of the coordinate transform. We do not claim that case as a new algorithm.
- Mahdavifar, El-Khamy, Lee and Kang, [Achieving the Uniform Rate Region of General Multiple Access Channels by Polar Coding](https://arxiv.org/abs/1407.2990), Section V-A, also gives the relevant joint-likelihood precedent. Their complexity counts linked binary polar recursions with a fixed polarization base and its lifted ordering; their comparison with earlier multi-user MAC recursions explicitly tracks a joint alphabet. Keeping joint local likelihoods is not by itself the contribution here. The recursion (5)–(6) handles independent cutoffs all the way through the repeated-root depth, in an arbitrary squarefree algebra with potentially distinct centers and without a fixed lifted order.
- The stated scope is the exact weighted *joint* probability with different factor-specific prefixes, using one aggregate row table and permitting arbitrary squarefree \(h\), unequal cutoffs, inhomogeneous rational weights, and active degree independent of the repeated-root length. No exponential enumeration of the synchronized prefixes is used. Nothing here changes the complexity of general Ring-LWE, arbitrary modules over \(R\), or rings of mixed characteristic.

**Replay:** the companion `verify-repeated-root-forward-compression.py` checks the identities on explicit small rings, including a mixed-degree reduced product. It is a bounded synthetic verification of sums, not a decoder or a system evaluation.
