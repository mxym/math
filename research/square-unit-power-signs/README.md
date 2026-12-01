# Fixed-congruence classification for power signs on square-unit groups

**Scope.** This note concerns the sign of an already-promised permutation of the subgroup of square units. It is not a result about the permutation on an entire residue ring. The obstruction is to evaluation from one fixed residue class, not to evaluation from the full integer in any general model of computation.

## Theorem

Fix a positive integer \(k\). For an odd squarefree integer \(N>1\), write
\[
G_N=((\mathbb Z/N\mathbb Z)^\times)^2.
\]
On the domain where \(x\mapsto x^k\) permutes \(G_N\), let \(\sigma_k(N)\) denote its sign. There exist a positive integer \(M\) and a function \(f:\mathbb Z/M\mathbb Z\to\{1,-1\}\) such that \(\sigma_k(N)=f(N\bmod M)\) on the whole domain if and only if one of the following holds:

1. \(k=u^2\). Then \(\sigma_k(N)=1\).
2. \(k=3u^2\) with \(u\) even. Then
   \[
   \sigma_k(N)=\left(\frac{2}{N}\right)(-1)^{[\,3\mid N\,]},
   \]
   so \(M=24\) suffices. Here \((2/N)\) is the Jacobi symbol, determined by \(N\bmod8\), and the bracket is an indicator.

For every other \(k\), every \(M\ge1\), and all sufficiently large \(X\) (depending on \(k,M\)), there are two semiprimes \(N_+,N_-\) in the promised domain, each a product of two distinct primes in \([X,2X]\), with \(N_+\equiv N_-\pmod M\) but \(\sigma_k(N_+)=-\sigma_k(N_-)\).

## 1. Local signs and their product

Write \(t_p=(p-1)/2\). By the Chinese remainder theorem and cyclicity of the prime-field unit groups, \(G_N\simeq \prod_{p\mid N}\mathbb Z/t_p\mathbb Z\), in multiplicative coordinates on the left and additive coordinates on the right. The permutation promise is exactly \(\gcd(k,t_p)=1\) at every \(p\mid N\). In these coordinates, the local map is multiplication by \(k\).

The classical Zolotarev–Lerch formula gives the local sign
\[
s_k(p)=
\begin{cases}
(k/t_p), & t_p\text{ odd},\\
1,&t_p\equiv 2\pmod4,\\
(-1)^{(k-1)/2},&4\mid t_p.
\end{cases}
\]
The Jacobi symbol with denominator \(1\) is \(1\). For two finite sets \(A,B\), the sign of \(\alpha\times\beta\) is \(\operatorname{sgn}(\alpha)^{|B|}\operatorname{sgn}(\beta)^{|A|}\): apply each permutation along all slices separately. Consequently
\[
\sigma_k(N)=\prod_{p\mid N}s_k(p)^{\prod_{q\mid N,\ q\ne p}t_q}.
\]
In particular, all local signs multiply without change when all \(t_p\) are odd; if at least two are even, the full sign is \(1\).

## 2. The two periodic cases

If \(k=u^2\), the promise also makes the \(u\)-th power map a permutation, and its square has positive sign.

Now let \(k=3u^2\) with \(u\) even. The promise forces every \(t_p\) odd. If \(p\ne3\), the same promise gives \(p\equiv2\pmod3\), so \(t_p\equiv2\pmod3\). Quadratic reciprocity and \(p=2t_p+1\) give
\[
s_k(p)=\left(\frac{3}{t_p}\right)
=(-1)^{(t_p-1)/2}\left(\frac{t_p}{3}\right)
=-(-1)^{(t_p-1)/2}
=\left(\frac{2}{p}\right).
\]
The last equality follows by checking \(t_p\bmod4\), for which \(p\equiv3,7\pmod8\). At \(p=3\), the group has size \(1\), so its sign is \(1\), whereas \((2/3)=-1\). The product gives the claimed formula. It evaluates the sign on the promised domain; it is not a test of the promise on arbitrary \(N\).

## 3. All other exponents: same product residue, opposite signs

Let \(L=16\prod_{\ell\mid k,\ \ell\text{ odd prime}}\ell\). We build two lists of allowed prime residues \(a,b\) and \(c,d\) modulo \(L\) with \(ab\equiv cd\pmod L\). Their signs will differ for any distinct primes in the chosen classes. All primes below can be chosen larger than \(k\) and \(3\).

**Case A: an odd prime \(\ell\ge5\) has odd valuation in \(k\).** Put all four residues at \(3\bmod16\) and \(-1\) modulo every odd prime of \(k\) other than \(\ell\). At \(\ell\), use the two lists \(v,v^{-1}\) and \(w,w^{-1}\), where \(v\ne1\) is a nonzero quadratic residue and \(w\) is a nonresidue. Such \(v,w\) exist for every \(\ell\ge5\). Each pair has product \(1\bmod\ell\); none of the entries is \(1\bmod\ell\). The residues give \(t_p\equiv1\pmod8\), and give \(\ell'\nmid t_p\) at every odd prime \(\ell'\mid k\). Thus the permutation promise holds. In the odd-denominator formula for the sign, the factors from the square part of \(k\), the prime \(2\), all other primes, and reciprocity signs are identical across the two pairs. For the remaining factor, at \(p\equiv z\bmod\ell\), quadratic reciprocity reduces \((\ell/t_p)\) to a fixed factor times \((z-1\mid\ell)\). Indeed the sign from reciprocity is fixed by \(t_p\bmod4\), and \(t_p\equiv (z-1)/2\bmod\ell\). The two entries \(z,z^{-1}\) of a pair then give the varying factor
\[
\left(\frac{(z-1)(z^{-1}-1)}{\ell}\right)
=\left(\frac{-z^{-1}(z-1)^2}{\ell}\right)
=\left(\frac{-1}{\ell}\right)\left(\frac{z}{\ell}\right).
\]
It takes opposite values for \(z=v,w\).

**Case B: no such \(\ell\ge5\), but \(v_2(k)\) is odd.** The squarefree part of \(k\) is \(2\) or \(6\). Use \((3,11)\) and \((7,7)\) modulo \(16\); both products are \(1\bmod16\). Put all four at \(-1\) modulo every odd prime dividing \(k\). The local groups are odd and all choices satisfy the promise. For the first pair, \(t_p\) is \(1,5\bmod8\), so the product of the symbols \((2/t_p)\) is \(-1\). For the second, \(t_p\) is \(3,3\bmod8\), so it is \(1\). If the squarefree part is \(6\), the additional pairwise multiplier from the prime \(3\) is \((2/(pq))\) by the calculation in §2 at \(p,q\ne3\); it agrees in the two pairs because their products agree modulo \(8\).

**Case C: the only remaining nonperiodic possibility is odd \(k=3u^2\).** Use \((1,5)\) and \((3,7)\) modulo \(16\); their products are \(5\bmod16\). Again put all four at \(-1\) modulo every odd prime of \(k\). The promise holds: \(k\) is odd, and no odd prime of \(k\) divides \(t_p\). The first pair has two even-order square-unit groups, so its sign is \(1\). The second pair has two odd-order groups. Section 2's local reciprocity calculation still applies to these odd-order groups, giving pairwise sign \((2/(pq))=-1\) because their product is \(5\bmod8\).

These cases exhaust the exponents other than 1 and 2 of the theorem. To match an arbitrary requested modulus \(M\), put \(Q=\operatorname{lcm}(L,M)\). The reduction on unit groups from \(Q\) to \(L\) is surjective (lift at common prime powers and impose unit classes at the other primes). Lift \(a,b,c\) to any units \(A,B,C\bmod Q\), and use \(D=AB C^{-1}\bmod Q\). It reduces to \(d\bmod L\), so the sign calculations are unchanged, while \(AB=CD\bmod Q\). The prime number theorem in arithmetic progressions for this fixed modulus gives asymptotically \(X/(\varphi(Q)\log X)\) primes in each selected class in \([X,2X]\). Thus one can take the four primes distinct, including when some classes coincide. The resulting semiprimes prove the obstruction.

## Prior work and verification

- Zolotarev–Lerch is the classical cyclic-group sign evaluation. See Lemma 1.1 of [Li-Yuan Wang and Hai-Liang Wu, *Applications of Lerch's theorem and permutations concerning quadratic residues*](https://arxiv.org/abs/1810.03006). Their Theorem 1.2 uses the same exponent-coordinate idea for the prime-field power permutation on the full nonzero residue set. Their Theorem 1.5 also calculates the squaring sign on quadratic residues when \(p\equiv3\bmod4\). These are antecedents of the local calculation, not the classification of dependence on \(N\bmod M\).
- [M. Hablicsek and G. Mantilla-Soler, *Power map permutations and symmetric differences in finite groups*](https://arxiv.org/abs/1109.2256), Theorem 1.5, gives a more general character formula for a fixed finite group, encompassing the abelian groups here. The question here fixes the exponent and changes the modulus and hence the group.
- An internal finite check directly enumerated the square units and their permutation cycles for the 3,398 admissible \((N,k)\) pairs with \(1\le k\le45\) and \(N\) either an odd prime at most 67 or a product of two distinct such primes. The local/product sign formula agreed throughout, including all 471 pairs in the two periodic cases. This check is separate from the proof; the note has not been externally refereed.
