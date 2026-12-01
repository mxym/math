# One infinite set with squarefree sums at Konyagin's finite lower-bound scale

**Research note, 1 December 2026. Independently checked internally; not externally peer-reviewed.** This establishes an existence bound in the direction of Erdős #1103, not the optimal growth rate and not a decision of the polynomial-growth question.

**Theorem.** There are an absolute \(c>0\) and a single infinite \(A\subseteq\mathbb N\) such that every \(a+a'\), including \(2a\), is squarefree and
\[
 |A\cap[1,N]|\ \ge c(\log N)^2\log\log N
 \quad\text{for every sufficiently large }N.
\]
Equivalently for this existence statement there is a sequence \(a_1<a_2<\cdots\) with squarefree sums and \(a_m\le\exp(C\sqrt{m/\log m})\) for all sufficiently large \(m\), with an absolute \(C\). Neither inequality is only a subsequence statement.

**Prior work.** Konyagin, [Problems on the set of squarefree numbers](https://www.mathnet.ru/eng/im486), Izv. Math. 68 (2004), Theorem 3, gives this lower bound for the extremum over a separate finite set at each \(N\). His §6 sign orientations and signed second-moment argument are the starting point. [English full text, publisher-linked copy](https://www.mathnet.ru/links/07197a2b13c7b0f47f59a3a41bf24b15/im486_eng.pdf#page=9). [Van Doorn and Tao, §1.3 (Acta Arithmetica 224 (2026), 173–195)](https://arxiv.org/abs/2512.01087) explicitly suggest modifying Konyagin to obtain this all-\(N\) statement; [their first arXiv version](https://arxiv.org/abs/2512.01087v1) obtains the weaker \(a_m\le\exp(O(m/\log m))\). The new elements here are one shared orientation across scales, uniform balance in progressions whose moduli may contain oriented small primes, and a sieve that handles earlier blocks only at primes beyond their own orientation cutoffs. This theorem does not settle #1103 in the sense of determining the optimal rate. A separate bound in the opposite direction is [the subpower-factor refinement](https://github.com/mxym/math/blob/f6acafe1f43f579bd4b4ddc31ef41338395b719b/research/euclidean-tensor-geometry/theoretical-cryptography/erdos1109-squarefree-sumsets-sharper-subpower-factor.md).

## 1. A global orientation and its conditional progression law

For each odd prime \(p\), and each unordered pair of distinct nonzero residues \(\{r,-r\}\bmod p^2\), independently select one of the two with probability \(1/2\). Write \(B_p\) for the resulting set of \((p^2-1)/2\) residues. The orientations live on one common product space; in particular a prime reused at many scales always has the same \(B_p\).

For a large integer \(N\), let \(I_N=(N/2,N]\cap\mathbb N\), \(L=\log N\),
\[
 \delta=\tfrac1{100},\qquad z=\delta L\log L,\qquad
 \mathcal P_N=\{p\text{ odd prime}:p\le z\},\qquad T_N=|\mathcal P_N|.
\]
Define
\[
 D_N=\{n\in I_N:n\equiv1\bmod4,\ n\bmod p^2\in B_p\ (p\in\mathcal P_N)\},\qquad
 M_N=\frac{|I_N|}{4}\,2^{-T_N}\!\prod_{p\in\mathcal P_N}(1-p^{-2}).
\]
For each odd prime define \(\nu_{N,p}\) on residues modulo \(p^2\) to be uniform on \(B_p\) if \(p\in\mathcal P_N\), and otherwise uniform on all \(p^2\) residues. For an odd squarefree \(d\) and \(l\bmod d^2\) write
\[
 \nu_{N,d}(l)=\prod_{p\mid d}\nu_{N,p}(l\bmod p^2).
\]
We show that, with probability \(1-O(N^{-\xi})\) for some absolute \(\xi>0\),
\[
 \left|\#\{n\in D_N:n\equiv l\bmod d^2\}-M_N\nu_{N,d}(l)\right|\le N^{2/3}
 \quad \text{simultaneously for all odd squarefree }d\le N^{1/10},\ l\bmod d^2.
 \tag{1}
\]
This is a random model with a deterministic discrepancy after selecting the orientation. The local measure in (1) depends on the actual chosen signs at primes dividing \(d\). Replacing it by \(1/d^2\) at these primes would be false.

### 1.1 A deterministic CRT rounding fact

For any odd integer \(b\ge1\), any residue class \(l'\bmod b^2\), and any subset \(\mathcal R\subseteq\mathcal P_N\) of primes coprime to \(b\), the number of \(n\in I_N\) with \(n\equiv l'\bmod b^2\), \(n\equiv1\bmod4\), and \(p^2\nmid n\) for \(p\in\mathcal R\) is
\[
 \frac{|I_N|}{4b^2}\prod_{p\in\mathcal R}(1-p^{-2})+O_\epsilon(N^\epsilon).
 \tag{2}
\]
Uniformity includes \(b^2>N\) and an empty \(\mathcal R\). Indeed, truncate inclusion–exclusion at the two consecutive orders adjacent to \(K_0=\lceil L/\sqrt{\log L}\rceil\). Each CRT count differs from its length prediction by at most one. Since \(T_N=O(L)\), the number of terms up to \(K_0\) is \(N^{o(1)}\) by the standard binomial estimate (if \(T_N<K_0\), full inclusion–exclusion obeys the same bound). In the independent density products the size of the term of order \(k\) is at most \((\sum_p p^{-2})^k/k!\); at order \(K_0\) this is \(o(N^{-1})\). Bonferroni bounds for the progression count and for the model give (2).

We also use that the number of squarefree \(q\le N\) supported on \(\mathcal P_N\), counted with multiplicity \(2^{\omega(q)}\), is \(N^{o(1)}\). The product of \(k\) distinct primes is at least \((k+1)!\), hence \(\omega(q)=O(L/\log L)\). Summing \(\binom{T_N}{k}2^k\) over that range with \(T_N=O(L)\) gives the assertion.

### 1.2 Conditional first and second moments

Fix \(d,l\) for (1). If \(p^2\mid l\) for some \(p\in\mathcal P_N\) dividing \(d\), both terms in (1) vanish identically, so assume this does not occur. Put
\[
 \mathcal R=\{p\in\mathcal P_N:p\nmid d\},\qquad t=|\mathcal R|,\qquad
 C_{d,l}=\{n\in I_N:n\equiv l\bmod d^2,\ n\equiv1\bmod4,\ p^2\nmid n\text{ for all }p\in\mathcal R\}.
\]
Consider \(X_{d,l}\), the number in \(C_{d,l}\) passing all orientations for \(p\in\mathcal R\) alone. The final count in (1) equals \(X_{d,l}\) times the indicator that \(l\bmod p^2\in B_p\) for all \(p\in\mathcal P_N\) dividing \(d\). That indicator is independent of all coins defining \(X_{d,l}\), though independence is not needed for the probability bound after multiplying by it.

Every \(n\in C_{d,l}\) has survival probability \(2^{-t}\). Equation (2) gives
\[
 \mathbb E X_{d,l}=2^{-t}\frac{|I_N|}{4d^2}\prod_{p\in\mathcal R}(1-p^{-2})
          + O_\epsilon(N^\epsilon).
 \tag{3}
\]
After multiplication by the same indicator, the main term in (3) is exactly \(M_N\nu_{N,d}(l)\); for each active oriented \(p\mid d\) the ratio to uniform \(p^{-2}\) is \(2/(1-p^{-2})\).

For \(n,n_0\in C_{d,l}\), the joint survival probability is
\[
 4^{-t}\prod_{p\in\mathcal R}
 \big(1+\mathbf1_{n\equiv n_0\bmod p^2}
          -\mathbf1_{n\equiv -n_0\bmod p^2}\big).
 \tag{4}
\]
The two nonzero congruence indicators cannot both equal one at an odd prime, since zero residues were excluded. If the residues are equal they share one coin, if opposite they cannot both survive, and otherwise the two coins are independent. Distinct primes use independent coins.

Sum (4) over \(n\ne n_0\) and expand the product using disjoint squarefree moduli \(q_1,q_2\) for the plus and minus terms, respectively, with coefficient \(\mu(q_2)\). Then \(q=q_1q_2\) is supported on \(\mathcal R\). A nonzero term forces \(q^2\mid n^2-n_0^2\), so \(q\le N\) because the two positive integers are distinct and at most \(N\). For fixed \(n_0,q,q_2\mid q\), CRT combines \(n\equiv l\bmod d^2\), \(n\equiv n_0\bmod q_1^2\) and \(n\equiv -n_0\bmod q_2^2\) into one class modulo \((dq)^2\). Because \(n_0\) was nonzero modulo \(p^2\) at every \(p\in\mathcal R\), the nonzero conditions at primes dividing \(q\) are automatically met. By (2) with the remaining \(\mathcal R\setminus\{p:p\mid q\}\), the count of possible \(n\ne n_0\) is
\[
 \frac{|I_N|}{4(dq)^2}\prod_{p\in\mathcal R,\ p\nmid q}(1-p^{-2})+O_\epsilon(N^\epsilon).
\]
Removing the possible \(n=n_0\) affects only the error. The main term is independent of \(q_2\), for the same fixed \(n_0,q\), and cancels by \(\sum_{q_2\mid q}\mu(q_2)=0\) if \(q>1\). For \(q=1\) the off-diagonal contribution is \(4^{-t}|C_{d,l}|(|C_{d,l}|-1)\), and the diagonal contributes \(2^{-t}|C_{d,l}|\) directly. Subtracting \((2^{-t}|C_{d,l}|)^2\), and using the weighted smooth modulus count above to sum the errors at \(q>1\), yields
\[
 \operatorname{Var}(X_{d,l})\ \ll_\epsilon\ |C_{d,l}|\,N^\epsilon
 \ \le O_\epsilon((N/d^2+1)N^\epsilon).
 \tag{5}
\]
The arbitrary \(\epsilon\) on the final bound is achieved by using a smaller \(\epsilon\) in (2).

The sum over \(l\bmod d^2\) of \(N/d^2+1\) is \(N+d^2\ll N\) in the range of (1). By Chebyshev at \(N^{2/3}/2\), then a union bound over all \(d\le N^{1/10}\) and \(l\), the probability of failure is
\[
 O_\epsilon(N^{1+1/10+\epsilon-4/3}),
\]
which is \(O(N^{-\xi})\) for some absolute \(\xi>0\). For large \(N\) the deterministic error in (3) is smaller than \(N^{2/3}/2\). This proves (1).

## 2. Sifting sets of residues in one balanced block

The following deterministic lemma is uniform in the prescribed forbidden sets, which may depend on the orientation and on all previously selected integers.

Assume (1) holds. For odd \(p\le\sqrt{2N}\) let \(F_p\) be any forbidden set of residues modulo \(p^2\), of size \(r_p\le R\) with \(R\le L^3\), and put \(w_p=\nu_{N,p}(F_p)\). Choose
\[
 y=L^3,\qquad v=N^{1/20},\qquad K=\left\lfloor\frac{L}{100\log L}\right\rfloor.
\]
Suppose that \(0\le w_p\le 1/2\) for \(p\le y\), and
\[
 \lambda:=\sum_{3\le p\le y} w_p\ \le K/(10e).
 \tag{6}
\]
Then, for all sufficiently large \(N\), there are at least \(M_N\Gamma/3\) integers in \(D_N\) avoiding all \(F_p\), where \(\Gamma=\prod_{3\le p\le y}(1-w_p)\).

For the low primes, take inclusion–exclusion through the two consecutive orders \(K-1,K\). In terms of the model product measures, the size of the gap between these two bounds is at most \(M_N\lambda^K/K!\le M_N10^{-K}\), while \(\Gamma\ge\exp(-2\lambda)\) by \(w_p\le1/2\). Thus the relative gap is \(o(1)\) uniformly. For actual counts every intersection condition on at most \(K\) distinct primes \(\le y\) is a union of CRT classes modulo \(d^2\) with \(d\le y^K\le N^{3/100}\). Each class differs from its independent model by at most \(N^{2/3}\) by (1). The total number of class terms over orders up to \(K\) is at most \((K+1)(y(1+R))^K\le N^{6/100+o(1)}\). Hence the total discrepancy is \(O(N^{2/3+6/100+o(1)})\). The prime number theorem gives \(T_N=(1+o(1))\delta L\), and the finite Euler product in \(M_N\) stays bounded below absolutely. Consequently
\[
 M_N\Gamma=N^{1-\delta\log 2+o(1)}
 \tag{7}
\]
uniformly under (6), using \(K=O(L/\log L)\). The count after the low-prime sieve is therefore \(M_N\Gamma(1+o(1))\).

For a **middle prime** \(y<p\le v\), bound the number of low survivors in any fixed forbidden class \(a\bmod p^2\) by the upper Bonferroni truncation for the low primes with this class imposed. Each modulus now has \(d\le p y^K\le N^{1/20+3/100}<N^{1/10}\). Model main terms are multiplied by \(1/p^2\), because \(p>y>z\) and the product law in (1) uses the uniform model at \(p\). The Bonferroni model gap is bounded by \(M_N10^{-K}/p^2=o(M_N\Gamma/p^2)\), with uniform relative error. The total rounding discrepancy over all middle prime classes is
\[
 O(N^{2/3+6/100+1/20+o(1)}),
\]
the extra factor accounting for at most \(vR\) choices. The total model mass to subtract is at most \(M_N\Gamma(1+o(1)) R\sum_{p>y} p^{-2}=o(M_N\Gamma)\). Indeed \(\sum_{p>y}p^{-2}\ll1/(y\log y)\) by the prime number theorem or Chebyshev, and \(R\le L^3=y\). By (7) the discrepancy is also \(o(M_N\Gamma)\).

For **large primes** \(v<p\le\sqrt{2N}\) bound the forbidden elements even in all of \(I_N\) by
\[
 \ll R\sum_{v<p\le\sqrt{2N}}(N/p^2+1)
 \ll R(N/v+\sqrt N)=N^{19/20+o(1)}.
\]
Here the first estimate is the progression count plus rounding, summed over forbidden residue classes; a sum over all integers \(p>v\) suffices for its last bound. This is \(o(M_N\Gamma)\) because \(1/20>\delta\log 2\). Altogether enough integers survive, proving the lemma. No sets at \(p>\sqrt{2N}\) are needed for pairs of positive terms \(\le N\).

## 3. Choosing a single infinite set

Let \(N_j=\lfloor\exp(2^j)\rfloor\) and \(L_j=\log N_j\), and denote the cutoffs in §1 by \(z_j=\delta L_j\log L_j\). By (1) and the first Borel–Cantelli lemma, almost every global orientation is balanced simultaneously at every \(N_j\) beyond some finite \(J\); the probability sum converges and independence between scales is not required. Fix such an orientation. Increase \(J\) as needed for the asymptotic estimates below. Intervals \(I_{N_j}\) are disjoint and increasing.

Choose a small absolute constant \(\tau>0\) to be specified; we will choose exactly \(b_j=\lfloor\tau L_j^2\log L_j\rfloor\) integers in \(D_{N_j}\) at each \(j\ge J\). Construct greedily inside each block with all earlier blocks held fixed. Suppose some elements of block \(j\) and every earlier block \(i\ge J\) have been selected as required. The new candidate \(n\) must avoid producing any square divisor in \(2n\) and in \(n+a\) for each already selected integer \(a\).

At the prime 2 all candidates and previously selected integers are \(1\bmod4\), so all these sums are \(2\bmod4\). At an odd prime \(p\le z_j\), \(n\) is nonzero modulo \(p^2\); if \(a\) was selected from a block \(i\) with \(z_i\ge p\), both \(a\) and \(n\) adhere to the same \(B_p\), so their sum is not zero modulo \(p^2\). Thus for odd \(p\le z_j\), the only forbidden residues are the \(-a\bmod p^2\) coming from earlier blocks \(i\) with \(z_i<p\). For \(p>z_j\), forbid \(0\) and \(-a\bmod p^2\) for all already selected \(a\), including earlier entries of the current block. At all \(p>\sqrt{2N_j}\) no exclusions are needed.

These sets meet the hypotheses of §2 uniformly at every selection. Here are the bounds that ensure this:

* The total number of previously selected terms, including the current block's current prefix, is at most \(\sum_{i=J}^j b_i\ll\tau L_j^2\log L_j\), because \(L_i\) approximately doubles. Thus \(r_p\le 1+C\tau L_j^2\log L_j\le L_j^3\) for large \(j\).
* For \(p\le z_j\), the same geometric sum over only \(i\) with \(z_i<p\) implies
  \[
     r_p\ll (\tau/\delta^2)p^2/\log p.
  \tag{8}
  \]
  To see this, if the index range is nonempty let \(i_*\) be its largest index. It contributes an upper bound \(\ll\tau L_{i_*}^2\log L_{i_*}\), which is \(\ll(\tau/\delta^2)z_{i_*}^2/\log z_{i_*}\) for large \(i_*\). The latter quantity is at most \(\ll(\tau/\delta^2)p^2/\log p\) by monotonicity. If there is no such index, \(r_p=0\). The model at \(p\le z_j\) therefore gives \(w_p\le 2r_p/(p^2-1)\ll(\tau/\delta^2)/\log p\).
* For \(p>z_j\) the model is uniform, \(w_p=r_p/p^2\); use the total bound and \(\sum_{p>z_j}p^{-2}\ll1/(z_j\log z_j)\). On the first range use \(\sum_{3\le p\le z_j}(\log p)^{-1}\ll z_j/(\log z_j)^2\), for example by splitting at \(\sqrt{z_j}\) and using the prime number theorem. For \(y=(\log N_j)^3\) the two ranges together give
  \[
    \lambda\ll (\tau/\delta)\frac{L_j}{\log L_j}
  \tag{9}
  \]
  for large \(j\) (the extra singleton zero at \(p>z_j\) adds \(o(1)\)). The constants are uniform over the blocks and choices. Fix \(\tau\) sufficiently small compared with the absolute constant in (9) so that (6) holds for all large \(j\). The single probabilities are also at most \(1/2\): for \(p\le z_j\) apply (8), noting they vanish for \(p\le z_J\), and for \(p>z_j\) apply \(r_p/p^2\le(1+C\tau L_j^2\log L_j)/z_j^2=o(1)\).

By §2, at each step there are \(\gg M_{N_j}\Gamma=N_j^{1-\delta\log 2+o(1)}\) allowable candidates. This is larger than \(b_j\), hence one can discard all current selections and still extend the block by another integer. Earlier blocks are outside the interval and need no removal. Induction at every step gives the required size-\(b_j\) blocks, with all cross and diagonal sums squarefree, and finally \(A\) is their union.

For every \(N_j\le N<N_{j+1}\), \(A\cap[1,N]\) contains the entire block \(j\), and \(\log N\le L_{j+1}=(2+o(1))L_j\). Thus \(b_j\gg(\log N)^2\log\log N\) uniformly throughout each gap, proving the theorem. To get the bound on \(a_m\), take \(N=\lfloor\exp(C\sqrt{m/\log m})\rfloor\); then \((\log N)^2\log\log N\sim C^2m/2\), and sufficiently large fixed \(C\) gives at least \(m\) elements. Conversely, for an increasing sequence satisfying this bound for large \(m\), set \(m=\lfloor c(\log N)^2\log\log N\rfloor\) with small enough fixed \(c\), and the bound forces \(a_m\le N\) for large \(N\).

## 4. Supplementary finite arithmetic checks

These do not enter the asymptotic proof. With oriented primes 3 and 5, an exact enumeration over all 65,536 sign choices was run in 67 progression cases from d = 1, 3, 5, 7, 15, 21, 35 in the interval (95/2, 95], using the admissible residue cases of §1.2. The empirical first and second moments over the *entire finite orientation space* equal the exact moments obtained from (3) before CRT rounding and the pair formula (4), including 116 ordered off-diagonal terms. The progression choices cover both overlap and disjointness between d and the oriented primes. A separate full CRT period of length 44,100 for oriented 3 and 5, unoriented 7, and fixed congruence 1 mod 4 also gave the exact product density after three mixed forbidden-residue restrictions.
