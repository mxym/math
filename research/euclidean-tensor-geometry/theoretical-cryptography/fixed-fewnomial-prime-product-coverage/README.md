# Exact-root coverage of prime-product families by fixed expanded fewnomial banks

This note gives a sharp coverage bound for a fixed family of sparse equations charged by their expanded terms. It concerns exact roots, not general computational complexity.

Fix \(K\) distinct positive primes \(P=\{p_1<\cdots<p_K\}\), and an integer \(2\le r\le K\). The input family consists of the \(\binom Kr\) numbers
\[
N_U=\prod_{p\in U}p,\qquad U\subseteq P,\quad |U|=r.
\]
All these products are different. The only input that may be used to select a template is the ordinary \(N_U\); the bank itself is fixed on this family, and is allowed to depend arbitrarily on the public set \(P\). We give the chooser unlimited freedom to select, for each \(N_U\), any member of the bank. Thus no assertion is made about the computational cost of choosing one.

A template is a nonzero function
\[
F_j(x,t)=\sum_{\ell=1}^{s_j}c_{j\ell}x^{\alpha_{j\ell}}t^{\beta_{j\ell}}\qquad (x,t>0)
\]
with distinct exponent pairs, nonzero real coefficients and arbitrary real exponents. Terms are counted after like exponent pairs are combined; there is no degree or height bound. The bank has expanded excess-term budget \(\sum_j(s_j-1)\le S\). A hit at \(N_U\) means some \(p\in U\) is a root \(F_j(N_U,p)=0\) of a non-identically-zero specialization \(F_j(N_U,\cdot)\). In the ordered version \(p\) must be \(\min U\). The bounds remain valid with no computational limits on selection because they bound the union of all possible hits.

**Theorem.** For every integer \(0\le S\le K\), in the ordered version the largest possible number of hits is precisely
\[
\binom Kr-\binom{K-S}{r}.
\tag{1}
\]
This is also the precise maximum in the unrestricted version whenever \(r\ge4\). For \(r=3\) with an arbitrary selected prime, the same proof gives (1) except possibly at \(S=K-3\), where the two bounds differ by one hit. For \(r=2\) with either prime allowed, (1) with \(S\) is a lower bound on capacity and with \(\min(2S,K)\) an upper bound. The unordered two-prime exact optimum is not asserted.

This is an expanded representation/coverage bound for fixed banks of exact equations. It is not a lower bound for arithmetic circuit size or for general integer factorization. In particular it says nothing about a rule that computes new arbitrary coefficients from each input without accounting for the resulting bank, about modular predicates, or about approximate real roots. No root-finding or coefficient-selection procedure is claimed.

## 1. Root and degeneracy budgets

A nonzero sum of \(u\) distinct real powers on the positive reals has at most \(u-1\) distinct positive roots: divide by its least power and differentiate, then apply induction and Rolle's theorem. The base case is a nonzero monomial. This is the classical power-sum form of the generalized Descartes bound.

Write \(F_j(x,t)=\sum_{\alpha}x^\alpha C_{j,\alpha}(t)\) grouping by the \(m_j\) distinct \(x\)-exponents. Let \(e_j\) count elements \(p\in P\) for which every \(C_{j,\alpha}(p)\) is zero. If the groups have \(s_{j,\alpha}\) terms, the root bound gives
\[
e_j\le\min_\alpha(s_{j,\alpha}-1)\le s_j-m_j .
\tag{2}
\]
Let \(E\) be the union of these exceptional primes, \(e=|E|\), and \(A=\sum_j(m_j-1)\). Then \(e+A\le S\). On the remaining \(k=K-e\) primes, each fixed possible hit-value \(p\) has at most \(A\) distinct positive \(x\)-roots available across the entire bank. Each distinct product at which \(p\) is a hit uses a different such root. It is safe to count even roots \(F_j(x,p)=0\) for which the specialization in \(t\) would be identically zero, because they can only increase this upper bound. We make no assumption on the number of input values for which that separate degeneration occurs.

## 2. Ordered hits

Ignore all products meeting \(E\), which can only improve the upper bound. In the remaining increasing list, a prime with \(h\) larger remaining primes starts \(\binom h{r-1}\) different \(r\)-subsets. At most \(A\) of these can be hits at that least prime. The number of them missed is at least \(\binom{(h-A)_+}{r-1}\), where \(v_+=\max(v,0)\). To see this, if \(h-A\ge r-1\), the difference of the two binomial coefficients is the sum of \(A\) positive successive Pascal increments; otherwise the asserted lower bound is zero. Summing for \(0\le h<k\), at least \(\binom{k-A}{r}\ge\binom{K-S}{r}\) products are missed.

The bound is attained by the single template \(\prod_{i=1}^S(t-p_i)\). It has exactly \(S+1\) terms since the distinct \(p_i\) are positive and all its elementary symmetric coefficients are nonzero; it is independent of \(x\). Any subset meeting these first \(S\) primes has its minimum there. This is a tightness witness for the representation bound, not an algorithm for obtaining a prime.

## 3. Unrestricted hits for at least four factors

Put \(m=K-S\), \(B=k-m=S-e\ge A\). If \(m<r\), the lower bound on missed products is zero, and tightness already follows from the ordered family. For \(m\ge r\), the union bound on the residual hit primes counts at most \(kA\le kB\) products wholly outside \(E\). If \(B=0\), there are no residual hits. Otherwise
\[
\binom kr-\binom mr=\sum_{j=0}^{B-1}\binom{m+j}{r-1}.
\tag{3}
\]
If \(m\ge r+1\) and \(r\ge3\), the first term is at least \(m+1\) and the increments are at least 2. One verifies the first inequality at \(m=r+1\), where \(\binom{r+1}{r-1}=r(r+1)/2\ge r+2\), and then uses Pascal's identity. The average in (3) is therefore at least \(m+1+B-1=k\). If \(m=r\), \(r\ge4\), and \(B\ge2\), the first term is \(r\) and the increments are at least \(\binom r{r-2}\ge6\); the average is at least \(r+3(B-1)\ge k\). In these cases \(\binom kr-kB\ge\binom mr\), as needed.

The remaining case is \(m=r\), \(B=1\), so \(k=r+1\). If \(A=0\) there are no hits. If \(A=1\), then \(e+A=S\), forcing equality throughout (2) and in the sum of all budgets. Exactly one template has \(m_j=2\); all others have one \(x\)-exponent and cannot give a residual hit. For the two-group template, both groups must be monomials. Indeed, if its total term count were \(s_j>2\), then
\[
e_j\le\min_\alpha(s_{j,\alpha}-1)\le(s_j-2)/2<s_j-2,
\]
preventing equality in the budget. So this template is a binomial with distinct \(x\)-exponents.

Suppose all \(k\) residual products were hit. Each may be written \(N_i=P_0/p_i\), with \(P_0\) the product of all residual primes here re-indexed by \(1,\ldots,k\). Each possible hit prime yields at most one such product. Consequently the assignments between products and hit primes form a bijection \(i\mapsto\pi(i)\) with \(\pi(i)\ne i\). The single binomial on positive inputs gives an affine relation \(\log N_i=a+b\log p_{\pi(i)}\), with \(b\ne0\) since the products differ. Substituting \(\log N_i=\log P_0-\log p_i\) shows that an affine map permutes the ordered set of \(k\) distinct logs with no fixed point. An increasing affine permutation must be the identity. A decreasing one reverses the order and has slope \(-1\), by comparing the two extreme values. If \(k\) is odd it fixes the middle log; if \(k\) is even it forces the products of mirrored primes to have the same value for all mirror pairs. At \(k\ge4\) there are at least two different mirror pairs, so this contradicts unique factorization. Thus at least one residual product is missed, matching \(\binom mr=1\). The ordered tightness witness finishes (1).

## 4. Endpoint qualifications and input sizes

For \(r=3\), the argument for \(m\ge4\) is unchanged. At \(m=3\), \(B=1\) is excluded by the same binomial proof; for \(B\ge3\) the average in (3) is at least \(3+\tfrac32(B-1)\ge k\). Only \(m=3,B=2\) remains undecided by the proof. At \(S=K-3\) the count is therefore either \(\binom K3-1\) or \(\binom K3\), with no asserted choice.

For \(r=2\), adjoin \(F_j^\vee(x,t)=F_j(x,x/t)\) to the bank. The exponent map \((\alpha,\beta)\mapsto(\alpha+\beta,-\beta)\) is one-to-one, so the budget at most doubles. A hit at either prime now gives an ordered hit, because a nonzero specialization remains nonzero under \(t\mapsto x/t\). Apply the ordered bound.

For fixed \(r\), choose all primes in \([X,(1+\eta)X]\) for any fixed \(\eta>0\) with \((1+\eta)^r<2\). If \(X=2^{(L-1)/r}\), all products in the family have binary length \(L\); by the prime number theorem \(K\sim\eta X/\log X\). Thus even a fixed positive coverage fraction requires an excess-term budget of order at least \(K\), exponential in \(L\), in the models above. This remains true when the single bank of that length may be preselected with unlimited computation. It is only a statement about the explicit fixed template model.

## Primary-source comparison

- [G.J.O. Jameson, *Counting zeros of generalised polynomials: Descartes' rule of signs and Laguerre's extensions*](https://doi.org/10.1017/S0025557200179628), treats the stronger sign-variation theorem underlying the univariate bound. The short Rolle proof required here is included.
- [M. Agrawal, N. Saxena and S.S. Srivastava, *Integer Factoring Using Small Algebraic Dependencies*, MFCS 2016](https://doi.org/10.4230/LIPIcs.MFCS.2016.6), Proposition 1.1 and Theorem 1.2, distinguish existence of a sparse dependence for a given pair from the assumption that a suitable dependence is supplied. The present result concerns coverage by a fixed bank on an entire product family, even with unrestricted real powers. It does not obtain, build, or use a missing dependence.
