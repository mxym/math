# Prime-indicator Hecke coefficients and two distinct composite interfaces

The theorem that computes Ramanujan's \(\tau(p)\) for primes \(p\) does not accept a general composite index in that role. Below we distinguish scalar reduction from an explicit Galois representation, audit a quantitative cutoff in the primitive-form proof of Bruin, and prove two separate failures of identification from composite residue data. These are statements about published theorems and abstract information models, not methods for integer factorization.

## 1. The prime, the level, and the residue characteristic are different parameters

Write \(L\) for the level, \(k\) for the weight, \(m\) for an integer coefficient index, \(p\) for a prime coefficient index, and \(\ell\) for the characteristic of an auxiliary coefficient field \(F\). At a good prime \(p\nmid L\ell\) a normalized cuspidal eigenform with nebentypus \(\epsilon\) has the characteristic polynomial
\[
X^2-a_p X+\epsilon(p)p^{k-1}
\]
for its Frobenius matrix, reduced into the auxiliary field. The \(p\)-power Hecke recurrence then identifies \(a_{p^r}\) with the trace of the \(r\)-th **symmetric power** of this matrix. It does not identify it with the trace of the \(r\)-th power of the matrix: at \(r=2\) the two are \(a_p^2-\det\) and \(a_p^2-2\det\), respectively. At a prime of bad reduction or \(p=\ell\), the displayed unramified interface is not a general statement. For the Hecke identities and the auxiliary representation, see [Couveignes–Edixhoven, (2.2.10)–(2.2.12) and Theorem 14.1.1](https://arxiv.org/pdf/math/0605244v3).

* [Couveignes–Edixhoven, Theorem 15.1.1](https://arxiv.org/pdf/math/0605244v3#page=401) gives deterministic time polynomial in \(\log p\) for the **exact integer** \(\tau(p)\) on prime input, without GRH. Its proof reconstructs from many small auxiliary primes; apart from a fixed exceptional set and \(p\) itself, a cutoff \(O(\log p)\) suffices. This does not require an explicit modular Galois representation for an arbitrary auxiliary prime supplied in binary. In fact, for the fixed form \(\Delta\), **the scalar** \(\tau(p)\bmod b\) is computable in deterministic time polynomial in \(\log p+\log b\) for any positive modulus \(b\), growing or fixed: the exact prime coefficient has \(O(\log p)\) bits and can simply be reduced. There is no primality promise on \(b\) in this scalar corollary.
* Theorem 14.1.1 instead concerns a surjective morphism from the level-one Hecke algebra to \(F\), with associated representation reducible or with image containing \(\mathrm{SL}_2(F)\), and has a bound polynomial in \(k,\#F\), not in \(k,\log\#F\). In that explicit output model one lists the matrices of all automorphisms of the field cut out by the kernel. For \(\Delta\) and the nonexceptional rational primes \(\ell\) with image containing \(\mathrm{SL}_2(\mathbb F_\ell)\), the list alone has at least \(\ell(\ell^2-1)\) entries. The size obstruction is to this explicit object, not to the scalar just discussed. See the same book, §1.1 and Theorem 14.1.1.
* The level-one Hecke-algebra theorem [15.2.1](https://arxiv.org/pdf/math/0605244v3#page=403) takes \(m\) **with its prime factorization**. It is deterministic and unconditional for fixed weight, and has the uniform polynomial bound in \(k,\log m\) under the stated RH for the number-field quotients. The varying-level [Bruin, published Theorems 1.1, 3.1 and 5.1](https://www.numdam.org/item/10.5802/pmb.a-133.pdf) fix \(L_0\), require \(L=L_0L_1\) with squarefree \(L_1\) coprime to \(L_0\), and take the form by its explicit initial coefficient vector in a specified coefficient-field model. The exact coefficient theorem again takes \(m\) in factored form. Its time guarantee is an **expected** polynomial, conditional on the RH for Dedekind zeta functions; it is not an average over input integers. Its field representation step has expected time polynomial in \(k,L_1,\#F\), with \(\operatorname{char}F>k\); the post-representation prime-Frobenius computation is deterministic with the additional parameter \(\log p\). These are not polynomial bounds in \(\log L_1\) for binary-encoded level alone.
* For bare composite \(m\), the [Bruin Remark 1.3](https://www.numdam.org/item/10.5802/pmb.a-133.pdf) discussion is about a hypothetical generalization of the **exact** all-form coefficient theorem; its example involves a fixed Eisenstein series on distinct-prime products. [Bach–Charles, Theorem 2.2](https://arxiv.org/pdf/0708.1192) instead assumes an exact algebraic coefficient interface for a fixed non-CM even-weight cusp form and obtains a density-one implication on distinct-prime products, not a worst-case guarantee. The exact interface in their proof includes discrimination among conjugates, not just a residual coefficient. Neither premise is furnished by the prime-only theorem.

There are genuine uniform composite identities at particular fixed moduli. For example, the classical Jacobi identity (differentiate \(\vartheta_1\) at zero, [DLMF 20.2.1](https://dlmf.nist.gov/20.2.E1) and [20.4.2](https://dlmf.nist.gov/20.4.E2)) yields
\[
\prod_{j\ge1}(1-u^j)^3=\sum_{h\ge0}(-1)^h(2h+1)u^{h(h+1)/2}.
\]
In characteristic 2, \((1-q^j)^{24}=(1-q^{8j})^3\), so
\(\Delta(q)\equiv\sum_{h\ge0}q^{(2h+1)^2}\).
Thus \(\tau(m)\) is odd exactly at odd square indices, with no supplied factorization. This is a fixed-modulus result, not an identity giving arbitrary moduli or exact coefficients at bare composite indices.

## 2. The cutoff in Bruin's (11) cannot omit the prime-index length

The published [Bruin §5.2 before (11), p. 30](https://www.numdam.org/item/10.5802/pmb.a-133.pdf) bounds an auxiliary cutoff \(x\) by a polynomial in the level and weight, without listing \(\log p\) among its parameters. For any fixed form of weight \(k\ge2\), this is false as written: the product over auxiliary primes below a fixed \(x\) is bounded, whereas the right side of (11) tends to infinity with the prime index \(p\). The published Lemma 4.2 correctly counts **logarithmically weighted** norms of residue-degree-one primes. The omission of the log weight in the available [author manuscript](https://pub.math.leidenuniv.nl/~bruinpj/coefficients.pdf) is already corrected in the journal version; it is not the issue with (11).

Here is the precise scale of (11). Let \(K\) be the coefficient field of the fixed form, \(d=[K:\mathbb Q]\), let \(A\) be the order generated by its eigenvalues, and set \(J=[\mathcal O_K:A]\). Let \(x_{\min}(p)\) be the least \(x\) with (11), keeping that equation's fixed parameters and exclusions. Then, unconditionally for each fixed form,
\[
x_{\min}(p)\sim \frac{d(k-1)}{2}\log p\quad(p\to\infty\text{ through good primes}).
\tag{1}
\]
Indeed the log of the left side of (11) is
\[
\sum_{k<\ell\le x,\;\ell\ne p} r_A(\ell)\log\ell,
\qquad r_A(\ell)=\#\{\mathfrak m\subset A:\ |A/\mathfrak m|=\ell\}.
\]
Here \(r_A(\ell)=r_{\mathcal O_K}(\ell)\) for \(\ell\nmid J\), since the two rings agree locally at these primes. At any \(\ell\) there are at most \(d\) such maximal ideals, since their distinct residue quotients are a product quotient of the \(d\)-dimensional algebra \(A/\ell A\). The ordinary fixed-field prime ideal theorem gives \(\sum_{\ell\le x}r_{\mathcal O_K}(\ell)\log\ell\sim x\). One can pass from the prime-ideal Chebyshev function to this sum by discarding prime-power norms of rational degree at least two; their total contribution is at most \(d\sqrt x\log x\). See the fixed-field prime ideal theorem and its distinction from the uniform version in [Couveignes–Edixhoven, §§15.2.7–15.2.8](https://arxiv.org/pdf/math/0605244v3#page=406), and the uniform Chebyshev bound in [Grenié–Molteni, Corollary 1.3](https://arxiv.org/abs/1312.4463). The exclusions \(\ell\le k\) and \(\ell\mid J\) cost only fixed constants; the exclusion \(\ell=p\) is irrelevant for \(x\) a fixed constant times \(\log p\). The log of the right side of (11) is \(d(k-1)\log p/2+O_d(1)\). Substituting fixed factors just above and below 1 times this leading term brackets \(x_{\min}(p)\) and proves (1).

The missing dependence does not invalidate Bruin's main theorem. For the uniform conditional conclusion, let
\(H=2+d+\log|\operatorname{disc}\mathcal O_K|+\log J+k+\log p\).
From published Lemma 4.2 with \(\delta=1/4\), or the Chebyshev estimate just cited, the logarithmic degree-one norm sum is at least \(x/2\) once \(x\ge C H^8\) for an absolute sufficiently large \(C\). Omitting the norms over \(\ell\le k\), \(\ell\mid J\), and \(\ell=p\) loses at most
\(O(dk)+d\log J+d\log p\), using the elementary rational Chebyshev upper bound. The threshold of (11) is \(O(d^2+dk\log p)\) after taking logs. Thus a cutoff polynomial in **level, weight and \(\log p\)** satisfies (11) under the source's hypothesis, using the bounds on \(d,\log|\operatorname{disc}\mathcal O_K|,\log J\) in the preceding paragraph of §5.2. Formula (1) concerns only the stated norm-product threshold, not the minimum amount of information needed by a different representation or algorithm.

## 3. A single product of Frobenius representatives is not a composite coefficient

In a finite field \(F\) of characteristic \(\ell\), let \(G\) be any finite subgroup of \(\mathrm{GL}_2(F)\) and \(T(g)=\operatorname{tr}(g)\). There exists a function \(\Phi:G\to F\), even without requiring it to be a class function, satisfying
\[
\Phi(gh)=T(g)T(h)\qquad(g,h\in G)
\tag{2}
\]
**if and only if** the natural two-dimensional representation of \(G\) has semisimplification \(c\oplus c\) for one character \(c:G\to F^\times\).

To prove this, setting \(h=1\) forces \(\Phi=2T\). In odd characteristic, (2) is equivalent to \(c=T/2\) being multiplicative. It is nowhere zero since \(c(1)=1\). Using \(T(g^2)=T(g)^2-2\det(g)\) and \(c(g^2)=c(g)^2\) gives \(\det(g)=c(g)^2\). Thus every \(c(g)^{-1}g\) is unipotent. In characteristic 2 the condition reduces to \(T\equiv0\); then take \(c(g)=\sqrt{\det(g)}\), the unique square root in the finite field, which is multiplicative. Again every \(c(g)^{-1}g\) is unipotent. In either case the rescaled image is a finite \(\ell\)-group, because each element has \(\ell\)-power order and Cauchy's theorem excludes any other prime divisor of the group order. Such a group fixes a nonzero vector: its orbits on \(F^2\) have sizes that are powers of \(\ell\), so the number of fixed vectors is divisible by \(\ell\), and zero is one fixed vector. The induced character on the one-dimensional quotient is also 1 since every element is unipotent. This proves the asserted semisimplification. Conversely \(T(g)=2c(g)\) under this semisimplification, which satisfies (2) with \(\Phi=2T\), also in characteristic 2.

For a modular residual image, the [Chebotarev density theorem](https://doi.org/10.1007/BF01206606) lets each conjugacy class occur at arbitrarily many good primes. Therefore any rule that was claimed to reproduce \(a_{pq}=a_p a_q\) for all distinct good primes by taking **any** representatives of their Frobenius classes and applying a function to their product would have to satisfy (2). The classification rules it out for absolutely irreducible residual images, in particular for the large images of \(\Delta\) in §1. A two-matrix example over \(\mathbb F_5\) is \(g=\mathrm{diag}(2,3)\): both \(g\) and \(g^{-1}=\mathrm{diag}(3,2)\) lie in the same conjugacy class in \(\mathrm{SL}_2(\mathbb F_5)\), but \(g^2\) and \(gg^{-1}\) have traces 3 and 2 respectively. This obstruction is about discarding the two local classes in favor of their single product. It does not rule out different data formats or arbitrary algorithms for bare composite indices.

## 4. Even all powers can collide in a fixed finite residue model

Fix normalized cuspidal newforms \(f_i\), fixed integer coefficient moduli \(b_i\ge2\), and any fixed modulus \(B\) for additionally observing the index modulo \(B\). Write \(b=\mathrm{lcm}_i b_i\), let \(E=\max_{\ell^e\parallel b} e\), and let \(\lambda(b)\) be the exponent of \((\mathbb Z/b\mathbb Z)^\times\). There is a fixed positive-density set of good primes such that for every squarefree \(m\) supported on this set, the entire sequence of residues is
\[
m\equiv1\bmod B,\qquad
a_{m^r}(f_i)\equiv (r+1)^{\omega(m)}\pmod {b_i\mathcal O_{K_i}}
          \quad\text{for every }r\ge0.
\tag{3}
\]
For (3) take primes splitting completely in the finite compositum cut out by the reductions of the integral \(\ell\)-adic representations modulo the prime-power ideals dividing \(b_i\mathcal O_{K_i}\), and in \(\mathbb Q(\zeta_B)\). Such reductions follow from [Deligne's representations](https://www.numdam.org/item/SB_1968-1969__11__139_0.pdf); a continuous representation over a local coefficient field has a stable lattice by compactness of the image. All relevant Frobenius matrices are the identity in their finite reductions, so the trace and determinant are 2 and 1. The local Hecke recurrence gives \(a_{p^r}=r+1\) in the residue ring. This local phenomenon is classical: [Serre, §6.4](https://www.e-periodica.ch/cntmng?pid=ens-001%3A1976%3A22%3A%3A100) already treats the scalar Hecke action on fixed modular-form spaces modulo an ideal. The claim here uses its consequence for what an entire sequence in (3) can distinguish.

Indeed the residue sequences (3) for two positive counts \(j,j'\) coincide exactly when
\[
j=j'\quad\text{or}\quad
\min(j,j')\ge E\text{ and }j\equiv j'\pmod{\lambda(b)}.
\tag{4}
\]
For rational integers, congruence modulo \(b_i\mathcal O_{K_i}\) is congruence modulo \(b_i\), because a rational algebraic integer belongs to \(\mathbb Z\). Hence comparing all the residues in (3) amounts to \(t^j\equiv t^{j'}\bmod b\) for every positive integer \(t\). The unit choices demand the exponent condition. If \(j<j'\) and \(j<E\), testing \(t=\ell\) at a prime of exponent \(e=E\) in \(b\) distinguishes the valuations below \(e\). Conversely when both exponents are at least \(E\), at each \(\ell^e\parallel b\) all nonunits give zero and the units agree under the exponent condition. This proves (4).

For any distinct counts \(j,j'\ge2\) allowed by (4), the composite indices can even have the **same binary length**. For a dyadic \(X\) tending to infinity, products of \(j\) distinct primes from the splitting set in \([X^{1/j},(3X/2)^{1/j}]\) lie in \([X,3X/2]\). The fixed-extension Chebotarev asymptotic supplies arbitrarily many primes in each such fixed-ratio interval for all sufficiently large \(X\). The identical argument for \(j'\) gives products in the same binary-length interval but with a different number of prime factors. As a small instance requiring no splitting-field data, \(\tau(15^r)\) and \(\tau(105^r)\) have identical parity for every \(r\) by the odd-square identity, despite two versus three distinct primes. This example illustrates the residue collision, not the additional equal-length condition. The polynomial-time or identifiability status when the index itself is supplied with other data, when auxiliary moduli grow with it, or when all coefficients are exact integers is not addressed by (3)–(4).
