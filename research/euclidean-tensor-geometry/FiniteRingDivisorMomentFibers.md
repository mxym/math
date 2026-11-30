# Joint fibers of modular divisor moments

This is a finite-ring information-equivalence statement. The only observations are a unit product in a residue ring and a specified list of symmetric moments in that ring. A conclusion about one coordinate means that it is constant on each observational fiber; no computational procedure is asserted.

## 1. The observation model

Let \(R=\mathbb Z/M\mathbb Z\), and fix a nonempty finite bank \(K\subset\mathbb Z_{>0}\). For a pair \(x,y\in R^\times\), the public datum is \(n=xy\), and the observed coordinates are
\[
  V_k(x,y)=(1+x^k)(1+y^k),\qquad k\in K.
\]
These are the reductions of the divisor power sums \(\sum_{d\mid pq}d^k\) in the case of two distinct prime factors. The model can be posed directly on unit pairs without any integer input other than the modulus. It supplies neither an exact integer product nor exact integer moments. The bank is nonadaptive.

For fixed \(n\), put \(S=x+y\). The reduced coordinates \(V_k-1-n^k=x^k+y^k\) are the classical Dickson polynomials \(D_k(S,n)\), as follows from
\[
 D_0=2,\qquad D_1=S,\qquad D_{k+1}=S D_k-nD_{k-1}.
 \tag{1}
\]
In particular, if \(S\) is constant on the observed fibers, so is every divisor-moment coordinate. The question is exactly which banks have this property.

## 2. Classification uniform over all unit products

Write \(R=\mathbb Z/\ell^e\mathbb Z\) first. Say a set of primes *two-covers* \(K\) if there are two primes from that set, allowed to be equal, such that every \(k\in K\) is divisible by at least one of the two.

**Theorem.** Suppose the conclusion is required for every \(n\in R^\times\).
* If \(\ell\) is odd and \(e=1\), it holds exactly when the prime divisors of \(\ell-1\) do not two-cover \(K\).
* If \(\ell\) is odd and \(e\ge2\), it holds exactly when the prime divisors of \(\ell-1\), together with \(\ell\), do not two-cover \(K\).
* For \(\ell=2\), it always holds at \(e\le2\); at \(e\ge3\) it holds exactly when \(K\) contains an odd integer.

For general \(M\), the criterion is applied at every prime-power component. If one single bank must work for all \(M\ge2\) and all unit products, the equivalent criterion is that no two primes two-cover \(K\). In particular, if \(1\notin K\), at least three exponents are required for a bank fixed independently of \(M,n\); \(\{2,3,5\}\) works. This last cardinality statement is not about selecting a different bank after seeing the modulus.

**Identity and sufficiency.** Compare \((x,y)\) and \((x',y')\) of the same unit product \(n\). Set \(z=x'/x\) and \(w=x'/y\). Since \(y'=n/x'\),
\[
 D_k(x'+y',n)-D_k(x+y,n)
 =\frac{(x'^k-x^k)(x'^k-y^k)}{x'^k}.
 \tag{2}
\]
Thus the \(k\)-th moments agree if and only if
\[
 v_\ell(z^k-1)+v_\ell(w^k-1)\ge e,
 \tag{3}
\]
where a valuation can be truncated at \(e\). Trace equality is the same test for \(k=1\). If \(\ell\) is odd and both \(z,w\) are nonidentity modulo \(\ell\), their orders \(d_z,d_w>1\) divide \(\ell-1\). Agreement modulo \(\ell\) forces each \(k\) to be divisible by \(d_z\) or \(d_w\), giving a forbidden two-cover upon taking a prime divisor of each. Hence at least one of \(z,w\) is \(1\) modulo \(\ell\), which already suffices at \(e=1\). At \(e\ge2\), if both are \(1\) modulo \(\ell\), choose \(k\in K\) coprime to \(\ell\). The geometric sum shows that powering by this \(k\) preserves each valuation in (3). If only \(z\) is \(1\) modulo \(\ell\), choose a prime \(r\mid d_w\). Absence of a two-cover by \(\ell,r\) gives a \(k\) divisible by neither; the first valuation is unchanged, and the second is zero. Thus again trace equality follows. For \(\ell=2\), an odd \(k\) preserves both valuations by the geometric sum. At levels \(e\le2\), the identity \((x-1)(y-1)\equiv0\pmod4\) for odd \(x,y\) gives \(S\equiv1+n\pmod4\).

**Necessity.** Every pair of unit ratios \(z,w\) can be realized by two pairs of one common unit product: choose \(x'=1\), \(x=z^{-1}\), \(y=w^{-1}\), \(y'=(zw)^{-1}\). For a cover by primes \(r,s\mid\ell-1\), choose ratios that are roots of unity of orders \(r,s\) whose reductions have those orders; these exist by simple-root lifting. For each \(k\) one factor in (3) is zero in the ring, but the trace difference is nonzero already modulo \(\ell\). For a cover by \(\ell\) and \(r\mid\ell-1\) at \(e\ge2\), take \(z=1+\ell^{e-1}\) and \(w\) of order \(r\); the difference of traces has valuation exactly \(e-1\). If both covering primes are \(\ell\), the same choice with \(w=-1\) works. For \(\ell=2,e\ge3\), if all \(k\) are even, \(z=-1,\ w=1+2^{e-2}\) has trace difference of valuation \(e-1\) but equal even moments.

The Chinese remainder theorem applies to the observation and to its fibers. A local pair of counterexamples extends by taking equal pairs on all other components. Finally, if two arbitrary primes cover a bank, a prime \(\ell\) with \(\ell-1\) divisible by their least common multiple exists by the prime progression theorem, so the bank fails already over a prime field. A bank of at most two exponents larger than one can always be two-covered by taking a prime divisor of each.

## 3. Classification at one fixed unit product

The preceding theorem quantifies over all \(n\) in a ring. A counterexample at one \(n\) does not imply failure at every \(n\). More precisely, prescribed unit ratios \(z,w\) can occur at a specified \(n\) exactly when \(nzw\) is a unit square. Necessity follows from \(x'^2=nzw\); conversely a unit square root \(x'\) of \(nzw\) gives pairs with \(x=x'/z,\ y=x'/w,\ y'=n/x'\). This is an existence identity for the abstract fibers.

For odd \(\ell\), write \(\chi(n)\) for the quadratic character of the reduction of \(n\), and for \(d\mid\ell-1\) put \(\epsilon_\ell(d)=(-1)^{(\ell-1)/d}\). The quadratic character of an element of exact order \(d\) modulo \(\ell\) is \(\epsilon_\ell(d)\): write it as the \((\ell-1)j/d\)-th power of a generator with \((j,d)=1\). A unit is a square modulo \(\ell^e\) precisely when its reduction is a square.

At a fixed \(n\) for odd \(\ell\), a fiber with unequal traces exists exactly when at least one of the following occurs:

1. There are \(d,d'>1\) dividing \(\ell-1\) such that each bank exponent is a multiple of \(d\) or \(d'\), and \(\epsilon_\ell(d)\epsilon_\ell(d')=\chi(n)\).
2. \(e\ge2\) and there is \(d>1\) dividing \(\ell-1\) such that each bank exponent is a multiple of \(\ell\) or \(d\), and \(\epsilon_\ell(d)=\chi(n)\).
3. \(e\ge3\), \(\chi(n)=1\), and every bank exponent is divisible by \(\ell\).

To check necessity, split according to whether zero, one, or two of \(z,w\) reduce to \(1\) modulo \(\ell\). In the first case (3) modulo \(\ell\) gives the two orders, and the square condition gives their characters. In the second case, an exponent divisible by neither \(\ell\) nor the nonidentity order preserves the insufficient trace valuation, so no such exponent can occur. In the third case the trace difference already has valuation at least two, and an exponent coprime to \(\ell\) preserves both valuations, giving the stated restrictions. For sufficiency, in the first case take roots of unity of the two exact orders, and in the second take one such root and a principal unit \(1+\ell^{e-1}\), as in the all-product proof. In the third take principal units \(1+\ell\) and \(1+\ell^{e-2}\); the trace difference has valuation \(e-1\) and powering by a multiple of \(\ell\) raises both valuations. In each case the character requirement supplies the simultaneous realization at the specified \(n\).

For \(\ell=2\), an odd exponent still forces trace equality. With all exponents even, failure at a specified product is as follows: it never occurs at \(e\le2\); at \(e=3\) it occurs exactly when \(n\equiv1\pmod4\); at every \(e\ge4\) it occurs for every \(n\). To see the \(e=3\) exception, if \(n\equiv3\pmod4\), then \(nzw=x'^2\equiv1\pmod4\) forces \(z,w\) to have opposite residues modulo \(4\), giving trace difference of valuation at least three. If \(n\equiv1\pmod4\), use \(z=-1\) and \(w\equiv-n^{-1}\pmod8\); both ratios are \(3\) modulo \(4\), so the trace difference has valuation two. For \(e\ge4\), use the same construction whenever \(n\not\equiv7\pmod8\); in that case \(v_2(w-1)\le2\). If \(n\equiv7\pmod8\) and \(e\ge5\), use \(z=-1,\ w=9\), giving trace difference of valuation four. The remaining \(e=4,\ n\equiv7\pmod8\) is witnessed by \(z=3,w=5\), with trace difference of valuation three but \(z^k,w^k\equiv1\pmod8\) for even \(k\). All these ratios satisfy \(nzw\equiv1\pmod8\), which is exactly the unit-square condition at these levels.

## Context and checks

The identity (1) is classical. [Chou–Gomez-Calderon–Mullen (1988)](https://doi.org/10.1016/0022-314X(88)90006-6) determine value sets of a single Dickson polynomial over a finite field. [Bremser–Gomez-Calderon (1991)](https://doi.org/10.1016/0022-314X(91)90087-R) treat value sets and some fibers of a single Dickson polynomial over Galois rings. Those full-domain, single-coordinate questions differ from the joint fibers of several degrees restricted to traces of unit pairs with fixed product. The note makes no priority claim about classical single-polynomial conditions.

Exact finite checks matched the all-product theorem on 3,780 bank/level combinations across 21 prime powers. Independently, 103,257 bank/level/product combinations across 20 prime powers matched the fixed-product criterion. The proofs do not rely on these finite checks.
