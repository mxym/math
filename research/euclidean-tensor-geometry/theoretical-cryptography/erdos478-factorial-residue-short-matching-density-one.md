# Missing factorial residues on a density-one set of primes

Research note, 1 December 2026. Author checked.

For a prime \(p\), write
\[
 V(p)=\big|\{k!\bmod p:1\le k<p\}\big|,\qquad D(p)=p-V(p).
\]
Since \(0!\equiv 1!\), allowing \(k=0\) does not change \(V(p)\). Let \(M(p)\) be the maximum number of disjoint pairs of indices in \(\{2,\ldots,p-1\}\) such that the two factorials in each pair agree modulo \(p\). The common residue need not differ between pairs. Then \(D(p)\ge M(p)\).

**Theorem 1, unconditional.** For each fixed \(R\), the primes with \(M(p)\ge R\) have relative natural density one among the primes. This holds also relative to any fixed nonempty Chebotarev condition: for every fixed finite Galois extension \(L/\mathbb Q\) and every nonempty union \(C\) of conjugacy classes in \(\operatorname{Gal}(L/\mathbb Q)\),
\[
 \lim_{X\to\infty}
 \frac{\#\{p\le X:p\text{ unramified in }L,\ {\rm Frob}_p\subset C,\ M(p)<R\}}
      {\#\{p\le X:p\text{ unramified in }L,\ {\rm Frob}_p\subset C\}}
 =0 .
\]
In fact, given \(R\) and a prescribed error proportion, the witnessing pairs can all be taken with gaps from one fixed finite set of prime lengths, independent of \(p\). This includes every fixed reduced arithmetic progression.

**Theorem 2, conditional.** Assume GRH for the Dedekind zeta functions of the root fields of the polynomials \(f_d\) below. There is an absolute \(c>0\) such that for all large \(X\),
\[
 \frac{1}{\pi(X)-\pi(X/2)}\sum_{X/2<p\le X} M(p)
 \ \ge c\,\frac{X^{1/4}}{\sqrt{\log X}}.
\]
The same follows for \(D(p)\) on this interval, and up to an absolute factor for its average over \(p\le X\).

[Klurman–Munsch (2017), Theorems 2.1–2.2 and §3](https://jtnb.centre-mersenne.org/item/10.5802/jtnb.974.pdf) use the same rising-factorial polynomials for the mean deficit, obtaining lower orders \(\log\log X/\log\log\log X\) unconditionally and \(X^{1/4}/\log X\) under GRH; their §3 describes a path to almost-all non-distinctness assuming independence of *splitting* fields. The qualitative result here instead uses pairwise first and mixed moments, for which coprime degrees of *root* fields suffice; the conditional refinement uses the smoothed prime ideal theorem and counts overlaps explicitly. The set of distinct residues is the one in [Erdős #478](https://www.erdosproblems.com/478); neither theorem estimates its conjectural leading density \(1-1/e\). Nor do these results establish repeated factorials for every prime, as asked in the related distinctness question (compare [Andrejić–Tatarević, 2016](https://arxiv.org/abs/1603.04086), and [Abramov's separate preprint on pointwise distinctness](https://arxiv.org/abs/2604.26429)). No assertion about repeated factorials in a *single* residue of arbitrarily high multiplicity is made.

## 1. Roots, short collision edges, and overlaps

Set
\[
 f_d(t)=\prod_{0\le j<d}(t+j)-1,\qquad
 \rho_d(p)=\#\{t\in\mathbb F_p:f_d(t)=0\}.
\]
As recalled by Klurman–Munsch (2017, proof of Theorem 2.1), \(f_d\) is irreducible over \(\mathbb Q\). For completeness, if it had a nontrivial factorization into monic integer polynomials, take a factor \(g\) of degree at most \(d/2\). Its values at \(0,-1,\ldots,-(d-1)\) would be \(\pm1\), since \(f_d=-1\) there. Hence \(g^2-1\) has at least \(d\) distinct roots. If its degree is less than \(d\) this is impossible; otherwise by monicity \(g^2-1=\prod_{j<d}(t+j)\). But then \(f_d=g^2-2\) is not divisible by \(g\), a contradiction.

A root represented by the integer \(t\in[0,p-1]\) never has a factor \(t+j\equiv0\pmod p\). Thus if \(d<p\) the interval \([t,t+d-1]\) lies in \([1,p-1]\), and this is precisely the equal-factorial pair \((t-1,t+d-1)\). Conversely each pair at distance \(d\) gives one root. If \(d\ge p\), then every product contains a zero factor, so there are no roots or pairs. The graph on indices \(0,\ldots,p-1\) which connects equal factorials at positive distances at most \(H\) therefore has
\[
 E_p(H)=\sum_{1\le d\le H}\rho_d(p)
\]
edges.

Let \(T_p(H)\) count all increasing triples \(i<j<k\) in this graph's vertex set with equal factorials and both successive gaps at most \(H\), without requiring a short \(i\)-to-\(k\) edge. For gaps \(a=j-i\), \(b=k-j\), such triples are exactly the common roots of \(f_a(t)\) and \(f_b(t+a)\) modulo \(p\). Indeed a common root makes every integer in the joined interval \([t,t+a+b-1]\) nonzero modulo \(p\), so there is no circular wrap and \(i=t-1\). This also covers \(a+b\ge p\), when no joined interval can occur.

These two polynomials are distinct and irreducible in characteristic zero: if \(a\ne b\) their degrees differ; if \(a=b\), translation by \(a\) changes the coefficient of \(t^{a-1}\) by \(a^2\ne0\), including \(a=1\). Hence their integral resultant \(R_{a,b}\) is nonzero. Its valuation at \(p\) is at least the number of distinct common roots modulo \(p\). In fact the Sylvester matrix has nullity equal to the degree of the gcd modulo \(p\): in the map \((u,v)\mapsto uf_a+v f_b(t+a)\) with \(\deg u<b,\deg v<a\), divide each polynomial by its gcd and use coprimality to describe the kernel as the multiples of the resulting basic relation. Each zero invariant factor modulo \(p\) contributes at least one power of \(p\) to the integer matrix determinant, by Smith normal form. For every root \(\alpha\) of \(f_a\), \(|\alpha|<a+1\) by the defining product of absolute value one. Consequently for \(1\le a,b\le H\),
\[
 |R_{a,b}|=\prod_{f_a(\alpha)=0}|f_b(\alpha+a)|
      \le (5H)^{ab},\qquad
 \sum_p T_p(H)\log p
      \le \sum_{a,b\le H}\log|R_{a,b}|
      \ll H^4\log(2H).                                      \tag{1}
\]
For example, \(|\alpha+a+j|<3H+1\le4H\); adding one to the resulting product bound is absorbed by \(5H\).

Any two distinct edges sharing a vertex form such a triple in increasing order; each triple arises from at most three pairs of edges. Deleting one edge for each unresolved shared-vertex conflict costs at most \(3T_p(H)\) edges and leaves a matching. Restricting the resulting matching to index set \(2,\ldots,p-1\) loses at most two edges, so uniformly in \(p,H\),
\[
 M(p)\ge E_p(H)-3T_p(H)-2.                                  \tag{2}
\]
The same deletion argument gives, for any subset of distances at most \(H\), a matching losing at most \(3T_p(H)+2\) edges from that subset. Also \(D(p)\ge M(p)\), because deleting one index of each of the disjoint pairs from the domain \([0,p-1]\) loses no residue. For a fixed \(H\), (1) implies \(T_p(H)=0\) for all but finitely many primes, though no such assertion holds for arbitrary growing \(H\).

Accounting for overlaps matters when applying the root method in growing degree. At \(p=23\), the eight pairs of odd distance \(3,5,\ldots,21\) among the factorial indices \(0,\ldots,22\) are \((1,4),(8,11),(1,8),(4,11),(0,11),(8,21),(4,21),(0,21)\). They all have residue \(1\), and \(D(23)=7\). Thus a pointwise inequality counting each root as an additional missing value is not valid for arbitrary cutoffs. This observation does not contradict the averaged bounds in Klurman–Munsch.

## 2. Coprime root-field degrees and density one

Fix a Chebotarev condition \(C\) in \(L\) as above; \(L=\mathbb Q\) gives the unconditioned assertion. Fix a finite set \(\mathcal P\) of distinct odd prime distances \(\ell\) not dividing \([L:\mathbb Q]\). In a common finite Galois extension \(F/\mathbb Q\) containing \(L\) and the splitting fields of these polynomials, put \(G=\operatorname{Gal}(F/\mathbb Q)\) and \(J=\operatorname{Gal}(F/L)\). Let \(\Omega_\ell\) be the set of roots of \(f_\ell\) in \(F\). The group \(J\) is transitive on \(\Omega_\ell\), and also on \(\Omega_\ell\times\Omega_m\) for distinct \(\ell,m\in\mathcal P\). To prove the second assertion, take any pair of roots \(\alpha,\beta\). The degree over \(\mathbb Q\) of \(L(\alpha,\beta)\) is a multiple of \([L:\mathbb Q]\), \(\ell\) and \(m\), which are pairwise coprime by choice. It is at most their product. Thus the degree over \(L\) is \(\ell m\), and the orbit of this pair under \(J\) is the full product. The argument with one root is the same. No claim is made about disjoint splitting fields.

For any \(G\)-set \(\Omega\) on which \(J\) is transitive, the average fixed point count on each coset \(gJ\) is exactly \(1\): for each \(x\in\Omega\), the condition \(ghx=x\) for uniform \(h\in J\) has probability \(1/|\Omega|\). By Chebotarev and the Frobenius permutation description of roots at primes away from the discriminants, these match the limiting first and mixed root-count moments over the given prime set:
\[
 \lim \mathbb E_C[\rho_\ell(p)]=1,\qquad
 \lim \mathbb E_C[\rho_\ell(p)\rho_m(p)]=1
       \quad(\ell\ne m).
\]
Here \(\mathbb E_C\) denotes the empirical average over primes at most \(X\) obeying the fixed condition and the limits are taken with \(\mathcal P\) fixed. The functions averaged are class functions on a union of cosets stable under conjugacy. A fixed point on the product is precisely a pair of fixed points. For the diagonal, the elementary inequality \(\rho_\ell(p)^2\le \ell\rho_\ell(p)\) suffices.

Let \(Y(p)=\sum_{\ell\in\mathcal P}\rho_\ell(p)/\ell\) and \(\mu=\sum_{\ell\in\mathcal P}1/\ell\). The limiting mean is \(\mu\) and the limiting centered second moment is at most \(\mu\), by the mixed-moment identity. Chebyshev gives an upper limiting relative proportion at most \(4/\mu\) of primes with \(Y(p)<\mu/2\). Take \(H\ge\max\mathcal P\). For this fixed \(H\), all but finitely many primes have \(T_p(H)=0\), so the selected prime distances give a matching of size at least \(\sum_{\ell\in\mathcal P}\rho_\ell(p)-2\ge Y(p)-2\) within the desired index range. Since deletion of finitely many prime distances does not affect the divergence of the reciprocal prime sum, choose \(\mathcal P\) with \(\mu\ge 2(R+2)\) and arbitrarily large. The relative exceptional density is zero, proving Theorem 1. All \(X\to\infty\) limits here were taken before increasing \(\mathcal P\); this qualitative argument alone makes no explicit rate claim.

## 3. Smoothing removes a logarithmic loss under GRH

Let \(K_d=\mathbb Q(\alpha_d)\) for a root of \(f_d\). It has degree \(d\), and from \(|\alpha_d|<d+1\) for every conjugate one gets
\[
 \log|\operatorname{disc} f_d|\ll d^2\log(2d),\qquad
 \log |\Delta_{K_d}|\le \log|\operatorname{disc} f_d| .       \tag{3}
\]
Use the triangular weight supported on \([1/2,1]\),
\[
 w(t)=(1-t)_+-2(3/4-t)_++(1/2-t)_+,\qquad 0\le w(t)\le1/4.
\]
Its integral is \(1/16\). By [Grenié–Molteni, Theorem 1.1](https://arxiv.org/pdf/1312.4465), under the stated GRH, \(\left|\psi_{K_d}^{(1)}(U)-U^2/2\right|\ll U^{3/2}(\log|\Delta_{K_d}|+d)\) for \(U\ge3\), with an absolute constant. Their \(\psi^{(1)}\) is the ideal von Mangoldt sum weighted by \((U-N\mathfrak a)_+\). Apply this bound at \(U=X,3X/4,X/2\), with coefficients \(1,-2,1\) and division by \(X\), to obtain
\[
 \sum_{\mathfrak p^j}
       w(N\mathfrak p^j/X)\log N\mathfrak p
  = \frac{X}{16}+O\!\left(\sqrt X\bigl(\log|\Delta_{K_d}|+d\bigr)\right).       \tag{4}
\]
The left side sums over prime ideals and positive powers. To keep only prime ideals of degree one to the first power, remove all terms over \(p\le\sqrt X\) with \(f(\mathfrak p/p)j\ge2\). For each rational prime \(p\) and exponent \(v\), their total logarithmic weight is at most \(d\log p\), using \(\sum_{\mathfrak p\mid p}f(\mathfrak p/p)\le d\); at most \(\log X/\log p\) exponents occur. The loss is therefore \(O(d\sqrt X\log X)\). For rational primes not dividing the index of \(\mathbb Z[\alpha_d]\) the number of degree-one prime ideals equals \(\rho_d(p)\) by Dedekind. Dropping the exceptional primes from the degree-one ideal count costs at most \(d\log|\operatorname{disc} f_d|\), since each contributes at most \(d\log p\), their product divides the polynomial discriminant by the index-discriminant formula, and the weights are bounded by 1. Adding them to the root count is nonnegative. Thus
\[
 \sum_{p}\rho_d(p)w(p/X)\log p
 \ \ge\ \frac X{16}
    -O\!\left(\sqrt X\,d^2\log(2d)+d\sqrt X\log X+d^3\log(2d)\right).         \tag{5}
\]
Take \(H=\lfloor c_0X^{1/4}/\sqrt{\log X}\rfloor\) for a sufficiently small absolute constant \(c_0>0\). The bound is at least \(X/32\) for every \(d\le H\) and all sufficiently large \(X\). Summing (5), and using (1) and (2) with the same nonnegative weight, shows
\[
 \sum_{X/2<p\le X} M(p)w(p/X)\log p
 \ge \frac{XH}{32}-O(H^4\log(2H)+X)\gg XH .
\]
For the constant loss of two in (2), use the ordinary Chebyshev bound \(\sum_{p\le X}\log p\ll X\). The overlap term is \(O(X/\log X)\) at this cutoff. Since \(w(p/X)\log p\le\log X\), division by the number of primes in \((X/2,X]\) proves Theorem 2 (using the prime number theorem). The assumption in this section is not required in §§1–2.

For finite indexing tests, exact integer factorial residues for all primes below 300 and all \(1\le H\le12\) agreed with the root-to-edge correspondence in 744 cases, and direct triples agreed with common polynomial roots in all 40,300 tested ordered gap/modulus cases. The unweighted overlap inequality (2) was independently checked on the same grid, computing the exact matching size by summing the integral parts of half the residue multiplicities on the restricted vertex set. These checks are not asymptotic inputs.
