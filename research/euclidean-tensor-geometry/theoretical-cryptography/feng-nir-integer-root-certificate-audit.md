# Certifying all integer roots without a fast approximate-factorization hypothesis

This is a worst-case bit-model note about an explicitly supplied univariate polynomial and a supplied claim of its **complete distinct integer-root set**. It does not construct a fast certificate producer. It gives no integer-factorization algorithm and uses no integer factoring, divisibility oracle, or external parameters.

## 1. The source and its contract

Feng and Nir, [*Finding Integer Roots of Polynomials in Nearly Optimal Time*, v1](https://arxiv.org/abs/2611.04730v1), take a dense binary $\mathbb Z[x]$ polynomial of degree $n\ge1$ with coefficients of absolute value less than $2^b$, $b\ge1$. The output consists of distinct integer roots, not multiplicities, real-root isolators, or prime factors. Their Theorem 1.1(a) has a Pan-free bound of $\widetilde O(nb+\min(n,b)^3 b^2)$. Its proof uses the exclusion and subdivision bounds in Appendix A. The $\widetilde O(nb)$ bound for unrestricted $b$ in Theorem 1.1(b) instead uses their Theorem 3.1, the approximate **polynomial** factorization routine as stated in [Mehlhorn–Sagraloff–Wang](https://arxiv.org/pdf/1301.4870v2), Theorem 2. Feng and Nir's Remark 3.2 expressly does not verify part of the bit-cost analysis of [Pan 2002](https://doi.org/10.1016/S0747-7171(02)90531-6), Algorithm 2.6.1. It is the stated complexity of generating the approximations, not a mathematical assumption about the existence of the approximations. The prime-power-divisibility connection motivating their work is [Harvey–Hittmeir 2022](https://doi.org/10.1007/s40993-022-00387-w), Remark A.8, a question about their integer-root subproblem. None of these statements identifies an explicit short polynomial for arbitrary scalar input $N$.

The source's exact polynomial arithmetic does not require units other than $1$ in $\mathbb Z/2^L\mathbb Z$: monic remainder trees use reversal of a monic divisor and inversion of the resulting power series with constant $1$. A ring-general Taylor shift uses divide-and-conquer composition with a linear polynomial, not factorial inverses modulo $2^L$. For example, prior descriptions give a [ring-general divide-and-conquer composition](https://github.com/flintlib/flint/blob/main/doc/src/algorithms/polynomials/composition.md#taylor-shifts). Also, the proof of Lemma 3.5 on unrestricted evaluation points uses soft factors in their accumulated bit length $S$ (including the bucket count), whereas the global convention names $\log n,\log b$. The uses in Theorem 1.1 all have $S=O(b)$, so this distinction does not affect them.

## 2. Unconditional certificate theorem

**Theorem.** In the above model, every correct complete claim has a deterministic, noninteractive certificate of $O(b\,\min(n,b))$ bits, checkable in $\widetilde O(nb)$ worst-case bit operations. No false claim has an accepting certificate. No root multiplicity or separation promise is needed. The count of bits includes the auxiliary data; a sorted canonical encoding of the claimed set itself needs $O(b)$ bits. A certificate is not a promise on the verifier's input: malformed data can be rejected.

Let $d=\min(n,b)$, $a$ be the leading coefficient, and $g$ be the degree-$d$ polynomial consisting of the top $d+1$ coefficients of $f$, moved down by $n-d$ places. For Gaussian complex polynomials write $\|u\|_{\square}=\sum_j(|\Re u_j|+|\Im u_j|)$. This is submultiplicative and bounds the usual coefficient one-norm. Set
$$
\ell=\lceil\log_2(d+1)\rceil,\quad H=b+2d+\ell+2,\quad
K=b+4d+\ell+8,\qquad P=H+K+2\ell+8.
$$
The certificate is a list of $d$ Gaussian dyadics $\beta_j$ on the common grid $2^{-P}\mathbb Z[i]$, with each coordinate of absolute value less than $2^{b+2}$. Give each numerator a fixed signed field of $O(P+b)$ bits. The verifier first checks the encoding and the exact dyadic inequality
$$
|a|W\le 2^H,\qquad W=\prod_{j=1}^d w_j,\qquad
w_j=1+|\Re\beta_j|+|\Im\beta_j|.
$$
Let $\widehat g=a\prod_j(x-\beta_j)$. To check its distance from $g$ **without writing its potentially much larger exact coefficients**, form a balanced tree of the monic linear factors. At every internal node multiply the two grid-valued child polynomials exactly, then truncate both components of each coefficient toward zero to grid $2^{-P}$. Finally multiply by $a$ without rounding; call this $\widetilde g$. The acceptance test on the polynomial is $\|\widetilde g-g\|_{\square}\le 2^{-K-1}$.

**Roundoff.** For a subtree with leaf set $I$, let $V_I=\prod_{j\in I} w_j$, let $Q_I$ denote its rounded product, and let $E_I=\|Q_I-\prod_{j\in I}(x-\beta_j)\|_\square/V_I$. Every $V_I\ge1$; the degree at a node is at most $d$; its additive rounding error is at most $\rho=2(d+1)2^{-P}$. A leaf has $E_I=0$. At an internal node with children $L,R$, bilinearity and submultiplicativity give $E_I\le E_L+E_R+E_LE_R+\rho$, hence $1+E_I\le(1+\rho)(1+E_L)(1+E_R)$. Thus at the root $E_I\le(1+\rho)^{d-1}-1\le 2d\rho$, using $d\rho\le1$. The check on $W$ then yields
$$
\|\widetilde g-\widehat g\|_\square\le 2^{H+2}d(d+1)2^{-P}\le 2^{-K-6}.
$$
In particular the test implies $\|\widehat g-g\|_{1}<2^{-K}$. The estimate is independent of the ordering of the factors, and never sums polynomial coefficients at precision proportional to the full unrounded denominator exponent $dP$.

**From the approximate product to a complete list.** The last bound is strictly below $[8\cdot 9^d(2^b\sqrt{d+1}+1)]^{-1}$, by $9^d<2^{4d}$ and $\sqrt{d+1}\le2^\ell$. By Feng–Nir Lemma 2.3 every root of $g$ lies within $1/8$ of some listed $\beta_j$. This conclusion is only one-sided; no matched root labels, distinctness of the approximations, or local multiplicity information is used. If $d<n$ and an integer root $r$ of $f$ satisfies $|r|\ge2$, then $d=b$ and the tail bound gives $|g(r)|<2^b/(|r|-1)\le2^d$. The product of the distances from $r$ to roots of $g$, multiplied by $|a|\ge1$, equals $|g(r)|$. Some distance is therefore strictly less than $2$; when $d=n$, the distance is zero. Let $z_j$ be an integer nearest to $\Re\beta_j$; ties can be settled either way. We have $|r-z_j|<2+1/8+1/2<3$ for some $j$. So $\mathcal C=\{-1,0,1\}\cup\{z_j+u:|u|\le2,\ u\in\mathbb Z\}$ covers all the integer roots. Moreover $\sum_j\log_2\max(1,|\beta_j|)\le\log_2 W\le H=O(b)$; thus the total candidate bit length is $S=O(b+d)=O(b)$. Exactly evaluating $f$ on $\mathcal C$ and comparing its distinct zeros with the supplied sorted claim verifies completeness as well as membership. Using the bound on $S$, an overlong claimed set can be rejected without scanning an unbounded prefix.

**Every correct claim is certifiable.** Let $\alpha_j$ be the complex roots of $g$, repeated according to multiplicity. Rounding both their coordinates toward zero to the fixed grid gives legal $\beta_j$: the Cauchy bound is $|\alpha_j|<1+2^b$. Write $v_j=1+|\Re\alpha_j|+|\Im\alpha_j|$. Then $w_j\le v_j\le4\max(1,|\alpha_j|)$. The Jensen/Parseval bound on the Mahler measure gives
$$
|a|\prod_j v_j\le 4^d M(g)\le 4^d2^b\sqrt{d+1} <2^H.
$$
Replacing true factors by rounded factors one at a time in the exact product shows
$$
\|\widehat g-g\|_\square\le 2^H d\,2^{1-P}
\le 2^{-K-\ell-7}.
$$
With the already proved internal roundoff bound this is enough for $\|\widetilde g-g\|_\square\le 2^{-K-1}$. The verification therefore needs neither a proof that a numerical solver converges rapidly nor a guarantee that the separations exceed some given threshold. This existence argument is not an efficient production procedure.

**Bit cost.** Exact multiplication of the scalar dyadics for the bound on $W$ uses $\widetilde O(d(P+b))$ bit operations: at each level of a balanced product tree the total operand and result bit lengths are $O(d(P+b))$, even for a rejected norm bound. After that check, $\|Q_I\|_\square\le(1+\rho)^{d-1}V_I\le 3\cdot2^H$ for every subtree by the same recurrence. Each stored numerator has $O(P+H)$ bits; before rounding, each convolution coefficient also has $O(P+H+\log d)$ bits (since the common denominator is $2^{2P}$). Dense convolution of a node of degree $k$ uses $\widetilde O(k(P+H+\log d))$ bit operations by signed Kronecker substitution and [fast binary integer multiplication](https://annals.math.princeton.edu/2021/193-2/p04). At each tree level the degrees sum to $d$; this gives $\widetilde O(d(P+H))=\widetilde O(db)$ total for the rounded product and bound check. Node lists at a level can be processed on sequential tapes; no large-word unit-cost arithmetic is required. Certificate size is $O(d(P+b))=O(db)$; the exact candidate evaluation is $\widetilde O(nb+nS)=\widetilde O(nb)$ by Feng–Nir Lemma 3.5. The remaining parsing, rounding, and sorting all fit the latter bound.

## 3. Difference from the cited work and limits

Feng–Nir already give the proximity lemma, the Mahler bound, and exact evaluation of a bounded candidate list. Section 2 reuses these facts. Mehlhorn–Sagraloff–Wang already explicitly propose checking approximate polynomial products in their discussion following Corollary 1, with the $n\Gamma_p+b$-scale inherited from a largest-root bound; their exact isolation problem also uses a distinct-root-count input. Here the new analysis uses the *aggregate* Mahler bound to keep uniform coefficient precision $O(b+d)$ even with large individual roots, checks a complete **integer-root** claim for all dense integer inputs, and has no separation or root-count input. The [Eriksson fixed certificate corpus](https://airr.science/papers/ARR-2026-06KPNWVHZG9PVRQA/versions/v1/) treats finite truncation, Pellet–Graeffe and exact evaluation checks; its stated scope does not include this asymptotic certificate theorem.

A local exact rational sanity calculation compared 1,350 balanced rounded products against unrounded products (1,275 had nonzero roundoff). It also checked 60 accepted explicit synthetic polynomial claims and 232 rejected malformed lists, missing roots, or invalid approximate factors. Cases included repeated roots, nonreal roots, and a quartic for which a root is covered via a truncated quadratic. The computation uses no numerical root-finder and does not certify Pan's time analysis, establish a uniform fast generator, or transfer the verification theorem to general integer factorization.
