# Finding a proper divisor of a cyclotomic product after small-prime stripping

This is an inverse problem for ordinary integers, with no supplied factor or representation. The number, multiplicities, and indices of the cyclotomic slots below are unrestricted. The conclusion is one checked proper divisor, not full factorization and not a claim about unrestricted integers.

## Theorem

For a finite set \(S\) of primes, write \([T]_{S^c}=T/\prod_{\ell\in S}\ell^{v_\ell(T)}\) for the positive-integer part prime to \(S\). Fix integers \(C\ge1\) and \(s_0\ge0\). Let \(N>1\) be composite, with binary length \(L=\lfloor\log_2 N\rfloor+1\). Suppose it has a representation
\[
N=\left[p^a\prod_{i=1}^{r}\Phi_{k_i}(p)\right]_{S^c},
\qquad p\text{ prime},\quad a\ge0,\quad k_i\ge1,\quad
|S|\le s_0,\quad \ell\le L^C\ \ (\ell\in S). \tag{1}
\]
None of \(p,a,r,k_i,S\) is given. Delete all slots for which \([\Phi_{k_i}(p)]_{S^c}=1\), and call the other slots surviving. Suppose one of the following holds:

* \(p\notin S\) and \(a\ge1\).
* \(p\in S\) and there are at least two surviving slots.
* \(p\notin S\), \(a=0\), and there are at least two surviving slots, using more than \(|S|\) distinct indices.

There is a deterministic procedure, polynomial in \(L\) for the fixed \(C,s_0\), which produces a checked proper divisor of \(N\) from \(N\) alone. In the first case the procedure can include the actual \(p\) in a polynomial-size list of verified prime divisors, without claiming its model is unique. In the other two cases its list contains a proper surviving cyclotomic block. If the promise is not true, any reported divisor is still checked by ordinary integer division.

As an application, the result covers the **composite odd parts** of all products of rational-point orders of connected reductive groups defined over finite fields of one common (unknown) characteristic, provided at least one group has positive semisimple rank. The groups, their ranks, their fields, and the number of factors are not supplied. The field extension degrees may differ and are unbounded. The result refers to ordinary rational points over finite fields, not exceptional Steinberg endomorphisms or arbitrary quotients of the finite point groups.

## 1. A single exceptional index per erased prime

For any prime \(\ell\), among the indices \(k\ge1\) there is at most one with \(v_\ell(\Phi_k(p))>1\). If one exists, \(k\le\max(2,\ell-1)\).

To see this, if \(\ell=p\) then the valuations are all zero, by the constant terms of the cyclotomic polynomials. If \(\ell\ne p\) is odd and \(u=\operatorname{ord}_\ell(p)\mid\ell-1\), the usual lifting-the-exponent formula gives
\[
v_\ell(p^n-1)=
\begin{cases}
0,&u\nmid n,\\
v_\ell(p^u-1)+v_\ell(n/u),&u\mid n.
\end{cases}
\]
Using \(p^n-1=\prod_{k\mid n}\Phi_k(p)\), the unique divisor-sum decomposition of these valuations assigns \(v_\ell(p^u-1)\) to index \(u\), the value \(1\) to \(u\ell^j\) for \(j\ge1\), and \(0\) elsewhere. For \(\ell=2\) and \(p\) odd, the same calculation assigns \(v_2(p-1)\) to index \(1\), \(v_2(p+1)\) to index \(2\), \(1\) to \(2^j\) with \(j\ge2\), and \(0\) elsewhere. Exactly one of \(p-1,p+1\) has \(2\)-valuation \(1\). This proves the assertion. These are classical cyclotomic valuations; e.g., [Garge, §2](https://arxiv.org/pdf/math/0409452), treats the corresponding lifting formula.

## 2. Effective normalization bounds without the hidden slots

Let \(B=\max(2,\lceil L^C\rceil)\), \(J=\lceil\log_2(B+1)\rceil\), and \(U=L+s_0 J+2\). Delete the unit slots as in the theorem, retaining indices \(k_1,\ldots,k_t\) with integer parts
\[
u_i=[\Phi_{k_i}(p)]_{S^c}>1.
\]
They are divisors of \(N\), and \(t\le L\). Put \(A=a\) if \(p\notin S\), and \(A=0\) otherwise, so that \(N=p^A\prod_i u_i\), with \(A\le L\).

In the first case \(p\le N\), and in the second \(p\le B\). In the third case the set of distinct surviving indices is larger than the union of the possibly exceptional indices from §1. For at least one surviving \(k_i\), every erased valuation is at most \(1\). Its slot then gives
\[
p-1\le \Phi_{k_i}(p)\le u_i\prod_{\ell\in S}\ell\le NB^{s_0},
\]
where the lower bound follows by taking the product of distances from \(p\) to roots of modulus \(1\). In all three cases \(\log_2(p+1)\le U\). This bound would fail for an arbitrary singleton slot, for example one with a large erased part of \(p-1\) and no other information about \(p\).

There is a uniform lower bound
\[
\Phi_k(p)\ge\Phi_k(2)\ge 2^{\varphi(k)-2}. \tag{2}
\]
The first inequality follows because every distance from a real \(p\ge2\) to a unit root is increasing. For the second, Möbius inversion bounds \(\Phi_k(2)/2^{\varphi(k)}\) below by \(\prod_{j\ge1}(1-2^{-j})\ge1/4\); after its first factor \(1/2\), use the elementary bound \(\prod_{j\ge2}(1-2^{-j})\ge1-\sum_{j\ge2}2^{-j}=1/2\).

Define the restored product and its degree by
\[
T=p^A\prod_{i=1}^t\Phi_{k_i}(p)
   =N\prod_{\ell\in S}\ell^{E_\ell},\qquad
D=A+\sum_{i=1}^t\varphi(k_i).
\]
Only the **retained** slots are restored, so the preceding deletion removes arbitrary invisible multiplicities. If \(k_i\le B\), then \(\varphi(k_i)\le B\) and the slot has at most \(BU\) bits up to an endpoint. If \(k_i>B\), every erased valuation is at most \(1\) by §1, and (2) gives
\[
\varphi(k_i)\le\log_2 u_i+2+s_0J .
\]
Here \(\sum_i\log_2 u_i\le L\). Thus uniform numerical bounds are
\[
1\le D\le D_{\max}=L(B+4+s_0J),\qquad
0\le E_\ell\le E_{\max}=L(BU+1). \tag{3}
\]
These are polynomial in \(L\); the input is not required to encode \(B\) separately. Both the unknown count and the largest actual index are accounted for.

## 3. Integer-root readout and a checked factor

The monic polynomial \(X^A\prod_i\Phi_{k_i}(X)\) has all its roots in the closed unit disk. Its evaluation at \(p\) therefore satisfies
\[
(p-1)^D\le T\le(p+1)^D.
\]
It follows that \(p\) differs by at most one from \(\lfloor T^{1/D}\rfloor\). This comparison uses no approximation to a complex root.

Enumerate the sets of at most \(s_0\) primes through \(B\), and for each such set enumerate all \((E_\ell)\) and \(D\) in (3). For each possibility form \(T=N\prod\ell^{E_\ell}\), compute its exact integer \(D\)-th root, and retain the root and its two adjacent integers that are prime. The authentic base \(p\) occurs. In the first case, test candidates for divisibility into \(N\), giving an actual prime factor \(p<N\). One may retain all passing candidates if a list rather than one divisor is desired.

To cover the other cases, in each candidate base and possible \(S\), compute \([\Phi_k(p)]_{S^c}\) for \(1\le k\le2 D_{\max}^2\) and verify any candidate block strictly between \(1\) and \(N\) by division. The bound on \(k\) follows from \(\varphi(k)^2/k\ge1/2\) (multiplying over prime powers), since every surviving index has \(\varphi(k)\le D_{\max}\). There are at least two surviving blocks in these cases, so each is proper and the authentic ones are considered. In the second case one can instead simply try the primes in the putative \(S\) as bases.

All numerical enumeration limits in (3) are polynomial in \(L\); the number of dimensions of the exponent enumeration is at most the fixed \(s_0\). Restoring \(T\), computing integer roots and performing deterministic primality tests thus costs polynomially many bit operations. The cyclotomic polynomials through the explicit index limit can be constructed using exact monic divisions of \(X^k-1\); intermediate quotient coefficients have polynomial bit length by the root-product bound. Evaluations at the candidate \(p\)'s and stripping only the enumerated small prime set have polynomial bit cost as well. This does not use an integer factorization subroutine on \(N\) or the candidate blocks.

## 4. Application to rational-point orders

The standard order formula for a connected reductive group over \(\mathbb F_q\) is \(q^a\prod_j(q^{d_j}-\zeta_j)\), with integral polynomial order, \(a>0\) when the semisimple rank is positive, and eigenvalues \(\zeta_j\) roots of unity. See [Broué, *Reflection Groups, Braid Groups, Hecke Algebras, Finite Reductive Groups*, §4.4–4.6](https://webusers.imj-prg.fr/~michel.broue/boston.pdf). The integral polynomial, after its monomial factor, is a product of ordinary cyclotomic polynomials, since all the other roots are roots of unity. Replacing \(q\) by \(p^f\) leaves that property, so arbitrary products over a common characteristic have (1) before stripping \(2\). This proves the application in odd characteristic, by the first case of the theorem.

In characteristic \(2\), a Frobenius orbit of \(e\) geometrically simple root components of the nontrivial semisimple part gives the order factor \(q^{2e}-1\). Indeed the degree-two basic invariant on each irreducible semisimple reflection space is the invariant quadratic form, which can be normalized by the root lengths; diagram automorphisms preserve it and Frobenius cyclically permutes the degree-two forms along an orbit. There is no degree-one invariant on the semisimple component, so these degree-two forms give exactly the permutation eigenvalues in the order formula; central torus invariants can be split off on the rational reflection space. Their factor is therefore \(\prod_{\zeta^e=1}(q^2-\zeta)=q^{2e}-1\). When \(q^e>2\), both \(q^e-1\) and \(q^e+1\) are odd and greater than one, so there are at least two surviving cyclotomic slots (also after replacing \(q\) by \(2^f\)). When \(q^e=2\), the factor contributes \(3\), and an odd part that is composite must have another surviving slot. This gives the second case.

The earlier order-identification question is classical: [Garge, *On the orders of finite semisimple groups*, §3](https://arxiv.org/abs/math/0409452), proves uniqueness results by analyzing the characteristic contribution among prime powers. The claim here is a bounded-cost inverse enumeration **without** first having the prime factors, not uniqueness or a new order formula. The previous [short-ray recognition result](homogeneous-cyclotomic-ray-recognition.md) requires a low-height relation between two coordinates of a single homogeneous value; no such relation or fixed number of factors is required here. Both results are restricted and neither gives full integer factorization.

## 5. Exact controls

Tests used direct integer cyclotomic evaluation on \(1\le k\le90\), nine small prime bases and six stripped-prime choices, for \(4{,}860\) valuation controls. With deterministic synthetic choices of products and a stripped set, \(1{,}928\) promised branch instances checked the degree and valuation bounds, root inclusion, and the validity of the corresponding block or prime. A separate small inverse menu, supplied only the numerical \(N=153\) and a fixed stripped-set profile \(\{2\}\) for comparison, recovered the prime divisor \(17\): \(153\) is the odd part of \(17(17^2-1)\). No density or general-input performance is inferred from these controls.
