# Narrow genera predict the fixed-trace Dedekind-sum spectrum

Let \(t\ge3\) be a fixed integer such that \(D=t^2-4\) is a fundamental discriminant. Put \(K=\mathbb Q(\sqrt D)\), let \(G=\operatorname{Cl}^+(K)\) be the narrow ideal class group, and put \(Q=G/G^2\). This note concerns squarefree integers \(N>1\) supported on primes which split in \(K\) and do not divide \(D\). If \(r\) is the number of these primes, the congruence \(x^2-tx+1=0\bmod N\) has \(2^r\) solutions. Define \(\mu_N\) as the probability measure on \(\mathbb Z\) which assigns weight \(2^{-r}\), with multiplicity, to
\[
t/N-3-12s(x,N)
\]
as \(x\) runs over those solutions. Here \(s(x,N)\) is the usual Dedekind sum. No computation or production of the solutions is asserted. The object being predicted is the **normalized distribution of integer corrections**, not where its values occur.

There is a fixed table \(\psi:G\to\mathbb Z\), the Rademacher symbol for the fundamental totally positive unit. For \(\gamma\in Q\), let \(\nu_\gamma\) be the image under \(\psi\) of the uniform probability measure on the coset \(\gamma\) in \(G\). There is a genus label \(\gamma(N)\), determined by \(N\bmod D\) on the promised inputs.

**Theorem.** The following assertions hold without a hypothesis on zeros of \(L\)-functions.

1. An exact fixed-congruence predictor for \(\mu_N\) on the promised inputs with any fixed \(r\ge1\) exists if and only if \(G^2=\{1\}\). In that case \(\mu_N=\nu_{\gamma(N)}\) is a point mass. If \(G^2\ne\{1\}\), then for every fixed integer modulus \(M\ge1\) and every fixed \(\eta>0\), there are two distinct point-mass spectra occurring among inputs \(N\equiv1\bmod M\), each on a positive proportion of the inputs in the prime box \(X<p\le(1+\eta)X\) for all sufficiently large \(X\). The proportion can depend on \(t,r,M,\eta\).

2. Choose \(N\) uniformly among products of \(r\) distinct split primes in that prime box, and write \(P_X\) for the number of available primes. For \(1\le r\le P_X\), uniformly including \(r\) varying with \(X\),
\[
\mathbb E\|\mu_N-\nu_{\gamma(N)}\|_{\mathrm{TV}}^2
\ \le\ \frac{|G|-|Q|}{4}\,(1/2+\epsilon_X)^r,\qquad \epsilon_X=o_{t,\eta}(1).
\tag{1}
\]
For fixed \(t\) the predictor is a finite table read from \(N\bmod D\); it does not need \(r\), the \(p\)'s, or any roots. There is no claim that the promise can itself be recognized by these residues.

3. For fixed \(r,\eta\) and fixed \(M\) divisible by \(D\), condition on any permissible product residue \(N\equiv b\bmod M\), i.e. \(b\in(\mathbb Z/M)^\times\) with \((D/b)=1\). The complete limiting law of \(\mu_N\) is obtained as follows: choose \(C_1,\ldots,C_r\) uniformly in \(G^r\) conditioned on \([\prod C_i]=\gamma(b)\) in \(Q\), and take the image under \(\psi\) of the conditional distribution of \(\prod C_i^{e_i}\), with independent equiprobable signs \(e_i\in\{1,-1\}\) for the given \(C_i\)'s. In particular the conditional **mean measure** tends to \(\nu_{\gamma(b)}\); no further fixed congruence data improves on the genus as conditioning information for the limiting law. For a general fixed \(M\), the same conclusion holds if one conditions on both \(N\bmod M\) and the genus, by refinement to \(\operatorname{lcm}(M,D)\).

Fixed congruence means that the modulus is independent of \(X\) and \(N\). The theorem is not a lower bound with access to the whole binary integer. The only distributional assumption in (1) is the indicated uniform prime-box experiment, not a worst-case promise.

## 1. The class label and its extrema

Since \(D\) is fundamental, \(\epsilon=(t+\sqrt D)/2\) has minimal integral polynomial \(z^2-tz+1\) of discriminant \(D\), hence \(\mathcal O_K=\mathbb Z[\epsilon]\). It is the fundamental totally positive unit greater than \(1\): any totally positive unit \(\lambda>1\) can be written \((v+u\sqrt D)/2\) with \(u\) a positive integer and \(v^2-Du^2=4\). Then \(\lambda-\lambda^{-1}=u\sqrt D\ge\epsilon-\epsilon^{-1}\).

For any root \(x\bmod N\), the ideal \(I_x=(N,\epsilon-x)\) is the kernel of the evaluation map \(\mathcal O_K\to\mathbb Z/N\), so its norm is \(N\). In the positively ordered basis \(1,\omega=(\epsilon-x)/N\) of \(I_x/N\), one has \(\epsilon=N\omega+x\) and
\(\epsilon\omega=(t-x)\omega-(x^2-tx+1)/N\).
Duke's convention (3.5) for the matrix of the unit thus gives
\[
A_x=\begin{pmatrix}x&-(x^2-tx+1)/N\\N&t-x\end{pmatrix}\in\operatorname{SL}_2(\mathbb Z).
\]
In particular \(c=N>0\), trace \(t>2\), and Duke's equations (1.1) and (1.3) state that
\[
\Psi(A_x)=t/N-3-12s(x,N)=\psi([I_x]).
\tag{2}
\]
This is independent of the representative \(x\) and constant on an ideal class by the conjugacy invariance of \(\Psi\) (equation (1.5)). Using \(I_x/N\) does not change the narrow class since \(1/N\) is totally positive.

For a split prime \(p\) write \(C_p\) for either of the narrow classes of its two prime ideals. The other class is \(C_p^{-1}\) since the product is \((p)\). Chinese remaindering the ideal maps identifies the root measure with
\[
\mu_N=\psi_*\rho_N,\qquad
\rho_N=\mathop{*}_{p\mid N}\frac{\delta_{C_p}+\delta_{C_p^{-1}}}{2}.
\tag{3}
\]
Distinct roots are counted separately even when classes or their values coincide. For use in probability below, also note \(\psi(C)=\psi(C^{-1})\) for every \(C\). Indeed each class is represented by one of the ideals above rational split primes, by fixed-field Chebotarev (see §2). Conjugation then corresponds to replacing \(x\) by \(t-x\equiv x^{-1}\bmod p\), and \(s(x,p)=s(x^{-1},p)\) by the defining sum and a change of variable.

The genus characters are the real group characters on \(G\). For a factorization \(D=d_1d_2\) into coprime fundamental discriminants, including the trivial character with \(d_1=1\), the character is \([I]\mapsto(d_1/\mathcal NI)\) for \(I\) prime to \(D\), and these exhaust the real characters (classical genus theory; see Humphries §6.2.2, Genus characters). Therefore all the classes supporting (3) have the same image \(\gamma(N)\) in \(Q\), and their common genus label is given by the character values \((d_1/N)\). Every Kronecker symbol here is periodic modulo \(|d_1|\), so \(N\bmod D\) suffices. With \(t\) fixed the genus table in the theorem is finite. Formula (5) below also describes how the table of \(\psi\)-values is finite; no complexity claim with \(t\) varying is needed.

We need one separation statement for \(\psi\), independent of the coincidences of its intermediate values:
\[
\psi(C)=t-3\quad\Longleftrightarrow\quad C=1.
\tag{4}
\]
Let \(T=\begin{pmatrix}1&1\\0&1\end{pmatrix}\), \(V=\begin{pmatrix}1&0\\1&1\end{pmatrix}\). By the positive normal form for hyperbolic conjugacy classes in \(\operatorname{PSL}_2(\mathbb Z)\) (Duke (1.11)), a representative of the trace-\(t\) unit class of any narrow ideal is
\[
T^{n_1}V^{m_1}\cdots T^{n_k}V^{m_k},\quad n_i,m_i\ge1,
\]
unique up to cyclic rotation of the blocks. Write \(B_1=\sum n_i, B_2=\sum m_i\). Expansion using the two off-diagonal matrix units gives
\[
t\ \ge\ 2+B_1 B_2,\qquad \psi(C)=B_1-B_2.
\tag{5}
\]
Indeed each term with one \(T\)-off-diagonal and one \(V\)-off-diagonal has trace \(n_i m_j\) regardless of their order, and all other terms have nonnegative trace. The second equality is Duke (1.13). Thus \(t-3-\psi(C)\ge(B_1+1)(B_2-1)\), so equality requires \(B_2=1\) and hence \(k=1\). This word is \(T^{t-2}V\) and its \(c\)-entry is \(1\), so the unit lattice of (2) with \(N=1\) is \(\mathcal O_K\), the principal class. The direct correspondence of (1.9), (1.10) in Duke, or the oriented basis of the unit lattice, identifies these classes without further quotienting. This proves (4), including the case \(t=3\).

## 2. Fixed congruence obstruction and limiting law

Let \(H/K\) be the narrow Hilbert class field, so \(\operatorname{Gal}(H/K)\) is \(G\) via Artin reciprocity. It is normal over \(\mathbb Q\), since the conjugation of \(K\) preserves its modulus of all real places. If \(\tau\) lifts the nonidentity element of \(\operatorname{Gal}(K/\mathbb Q)\), then \(\tau C\tau^{-1}=C^{-1}\) for \(C\in G\), since conjugate ideals have inverse narrow class. It follows that the commutator subgroup of \(\operatorname{Gal}(H/\mathbb Q)\) is \(G^2\): commutators of \(\tau\) and \(C\) give \(C^{-2}\), and the quotient by \(G^2\) is abelian since it is generated by the commuting images of \(G\) and \(\tau\). No splitting of this extension as a semidirect product is needed.

For any fixed \(M\), \(F=H\cap\mathbb Q(\zeta_M)\) is thus contained in \(H^{G^2}\), since \(F/\mathbb Q\) is abelian. The Galois group of the compositum over \(\mathbb Q\) is the fiber product of the two groups over \(\operatorname{Gal}(F/\mathbb Q)\). For \(C\in G^2\) the pair \((C,1)\) is allowed. The fixed-field prime number theorem of Chebotarev gives a positive proportion of rational primes in \((X,(1+\eta)X]\) for each such conjugacy class. The primes so counted are split in \(K\), are \(1\bmod M\), and have ideal classes \(\{C,C^{-1}\}\), using the orientation-independent multiset of classes; ramified primes are omitted. Here and below PNT Chebotarev means counting \((|{\cal C}|/|\operatorname{Gal}(L/\mathbb Q)|)\operatorname{Li}(X)+o(\operatorname{Li}(X))\) to \(X\), so subtracting at the fixed relative endpoints of the box preserves the main term.

If \(G^2\) is nontrivial, take some \(C\ne1\) in \(G^2\). In one product family take all \(r\) primes of principal class. In the other take one prime with classes \(\{C,C^{-1}\}\) and \(r-1\) principal primes, all in the prime box and \(1\bmod M\). For fixed \(r\) distinctness removes an asymptotically negligible number of tuples; unique factorization and division of multiplicity bounded by \(r!\) give positive proportions of distinct products. The spectra are point masses at \(\psi(1)\) and \(\psi(C)\) by the inversion symmetry and (3), distinct by (4). Conversely, if \(G^2=1\), (3) has no within-genus variation and gives the asserted predictor. This proves assertion 1.

For assertion 3, let \(M\) be divisible by \(D\). Split primes have residues in the subgroup \(U=\{a\in(\mathbb Z/M)^\times:(D/a)=1\}\), and in the limit their residues are uniform in \(U\). The genus characters define a homomorphism \(\Gamma:U\to Q\), given by \(\Gamma(p)=\gamma(p)\) for split primes. This is onto: every \(C\in G\) is realized by split rational primes by Chebotarev in \(H/\mathbb Q\), avoiding primes dividing \(M\). For a fixed residue \(a\in U\), there is at least one narrow class in the prime experiment, since primes in \(a\) have positive density. Conversely given one allowed class \(C\) in that residue, every \(C'\) in the same genus is allowed by the fiber product, because \(C'C^{-1}\) fixes \(F\), and none outside that genus is allowed by the genus characters. The rational Frobenius class of an allowed pair \((C,a)\) has size \(|\{C,C^{-1}\}|\): the elements of \(G\) commute and conjugation by any element outside \(G\) inverts, while the cyclotomic coordinate is unchanged. Hence for either choice of rational prime chosen uniformly in that residue and an independent uniform choice of one of its two prime ideals, the limiting oriented class is uniform on the genus \(\Gamma(a)\). For a self-inverse class there is one Frobenius element and both ideals have the same class; for other classes the size-two rational density is divided equally by the two orientations. This distinction gives the same weight per oriented class in either case. The same reasoning without the congruence implies that for any inversion-invariant function of classes, its average over split rational primes tends to its uniform average on \(G\).

An ordered sample of fixed \(r\) different split primes differs in total variation by \(O_r(P_X^{-1})\) from independent sampling with replacement, by conditioning on no repeated prime. The prime residue/class state space for fixed \(M\) is finite, so the joint class and residue law tends to the independent model just proved. Given the product residue \(b\), each admissible sequence of genera with product \(\Gamma(b)\) has the same number \(|\ker\Gamma|^{r-1}\) of residue-tuple lifts: choose the first \(r-1\), the last then follows. Also the condition \(b\) has limiting probability \(1/|U|>0\), so conditioning preserves convergence. It follows that the limiting oriented classes are uniform on \(G^r\) with that product genus. The distribution in (3) is independent of the chosen orientations; this proves assertion 3. For the mean, inversion of any subset of the coordinates is a measure-preserving permutation of the conditioned class-tuple space because \(Q\) has exponent at most two. For fixed signs, the aggregate class is uniform on its fixed genus (fix the first \(r-1\) classes to count lifts), which proves the claim about the mean.

## 3. The growing-factor estimate without replacement

For a probability measure \(\lambda\) on \(G\), write \(\widehat\lambda(\chi)=\sum_g\lambda(g)\chi(g)\). The transform of a uniform genus coset agrees with \(\widehat\rho_N(\chi)\) on characters with \(\chi^2=1\), and is zero on all other characters. The latter squared transform in (3) is
\[
|\widehat\rho_N(\chi)|^2
=\prod_{p\mid N} w_\chi(p),\qquad
w_\chi(p)=(\operatorname{Re}\chi(C_p))^2.
\]
The weights are independent of the chosen orientation and are in \([0,1]\). For any \(\chi^2\ne1\), their average over the split-prime pool is \(1/2+o(1)\) by the just-established equidistribution for inversion-invariant functions and the orthogonality identity
\(\frac1{|G|}\sum_{C\in G}(\operatorname{Re}\chi(C))^2=\frac12+\frac12\operatorname{Re}(\frac1{|G|}\sum_C\chi(C)^2)=\frac12\).
Let \(\epsilon_X\) be the maximum of the absolute errors over those finitely many characters, or zero for an empty maximum. It tends to zero for fixed \(t,\eta\).

For nonnegative weights \(w_1,\ldots,w_{P_X}\), the mean of \(\prod w_i\) on an \(r\)-subset is at most \((\sum w_i/P_X)^r\), by Maclaurin's inequality. For a short proof, averaging a pair of weights at fixed pair sum can only increase the elementary symmetric polynomial: only the term of degree two in the pair can change, and its coefficient is nonnegative. Successively averaging the largest and smallest weights tends to the constant vector, since the variance drops by at least a fixed fraction of its value at each step for fixed \(P_X\). This proves the bound for all \(r\), not just an approximately independent range.

Cauchy–Schwarz and Parseval give
\(4\|\rho_N-U_{\gamma(N)}\|_{\mathrm{TV}}^2\le
\sum_{\chi^2\ne1}|\widehat\rho_N(\chi)|^2\),
where \(U_{\gamma}\) is uniform on that coset. Pushforward by \(\psi\) contracts total variation. Average the last inequality using the preceding weight estimate and note there are \(|G|-|Q|\) nonquadratic characters. This yields (1). In particular convergence in probability holds as \(X\toinfty\) whenever \(r\to\infty\) in this experiment, with no accumulation of an independent-sampling error.


The exponential order of (1) is sharp in the iterated limit. Write \(h=|G|\) and \(k=|Q|\), and keep \(r\) fixed while \(X\to\infty\). In the independent uniform class model, the atom at \(t-3\) is the identity-class mass by (4), so the target error at that atom is
\[
\mu_N(t-3)-\nu_{\gamma(N)}(t-3)
=\frac1h\sum_{\chi^2\ne1}\prod_{i=1}^r\operatorname{Re}\chi(C_i).
\]
Here the notation means mass of the singleton, and the formula applies also outside the principal genus when both masses vanish. For uniform \(C\), the average of \(\operatorname{Re}\chi(C)\operatorname{Re}\lambda(C)\) is \(1/2\) if \(\lambda=\chi\) or \(\chi^{-1}\), and zero otherwise, for nonquadratic \(\chi,\lambda\). (Expand into four characters.) The two matching characters are distinct. Thus the limiting expected squared error at this atom is exactly \(2(h-k)2^{-r}/h^2\). Total variation dominates the error at a single atom. When \(G^2\ne1\), this gives a positive constant times \(2^{-r}\) as a lower bound for the limiting mean squared total variation, without asserting a uniform two-sided estimate for growing \(r\) at finite \(X\).

## 4. A four-class example: \(t=15,\ D=221\)

The permissible positive cyclic words of trace \(15\) are exactly four. For one block \(T^nV^m\), one needs \(nm=13\), giving two words with \(\Psi=12,-12\). For two blocks \(T^nV^mT^{n'}V^{m'}\), the trace is \(2+(n+n')(m+m')+nn'mm'\). If a sum is \(2\), the trace condition reduces to \((h+2)(h'+2)=17\) for the other two block exponents, impossible. If both sums are at least \(3\) and either at least \(4\), the added contribution is at least \(3\cdot4+2\cdot3=18>13\). Thus both sums are \(3\), with the exponents \(1,2\) in both positions, and there are two cyclic words, both giving zero. At least three blocks give trace at least \(\operatorname{tr}((TV)^3)=18\), by entrywise monotonicity of products of nonnegative matrices. The Duke correspondence therefore counts four narrow classes. There are two genera, as \(D=13\cdot17\) has two prime discriminants. Hence \(G\) is cyclic of order four.

The principal class is the word \(T^{13}V\). The opposite extreme \(TV^{13}\) also lies in the principal genus: its norm form is \(Q(x,y)=13x^2-13xy-y^2\) from (1.9), and \(Q(2,1)=25\) is prime to \(D\) with both genus symbols \(+1\). To check the use of a represented norm, for a unit matrix with \(c>0\) the associated integral ideal \(I=(c,\epsilon-a)\) has norm \(c\), and \(\mathcal N(c x+(\epsilon-a)y)=c Q(x,y)\). A positive represented value \(Q(x,y)\) coprime to \(D\) is therefore the norm of the integral ideal \((c x+(\epsilon-a)y)I^{-1}\) in the inverse narrow class, since the generator has positive norm and can be made totally positive by sign. Inversion does not change a real character. Thus, as a function on \(\mathbb Z/4\mathbb Z\), the values are
\(\psi(0)=12,\ \psi(2)=-12,\ \psi(1)=\psi(3)=0\).

For fixed \(r\), write \(u\) for the number of odd oriented classes in the independent class model. For nonprincipal product genus, every root correction is \(0\). For principal product genus, \(u\) is even. If \(u=0\), the outcome is one point mass, with either extreme sign equally likely. If \(u\ge2\), changing one sign in an odd class adds \(2\bmod4\), and exactly half of the roots give each extreme. Given principal product genus, this last case has probability \(1-2^{1-r}\), because \(u\) is binomial with parameter \(1/2\) before conditioning and \(\Pr(u=0\mid u\text{ even})=2^{1-r}\). In particular, for two large split primes in the box, this is exactly \(1/2\) in the limit given any permissible fixed product residue of principal genus (and each one-value extreme has limiting conditional probability \(1/4\)). This example concerns the limiting frequency of distinct integer corrections, not producing any of the roots.

## Sources and scope of the comparison

This is a research note with a self-contained proof of the new statements from the cited classical inputs; external review is not claimed.

- W. Duke, [*Higher Rademacher symbols*](https://www.math.ucla.edu/~wdduke/preprints/rad.pdf), (1.1), (1.3), (1.5), (1.9)–(1.13), (3.5), and its example of fundamental \(t^2-4\). These supply the class interpretation and positive conjugacy normal form; they are not presented as new.
- K. Girstmair, [*On the equality of Dedekind sums*](https://math.colgate.edu/~integers/v98/v98.pdf), Corollary 1, gives the \(t=3\) constant-sum example on split prime products. His [criterion for equality modulo \(\mathbb Z\)](https://doi.org/10.1142/S179304211350108X) gives the fractional-part criterion and counts fractional-part coincidences on squarefree moduli. This note studies integer-correction spectra, their information in the fixed product residue, and their distribution over distinct split-prime products.
- P. Humphries, [*Equidistribution in shrinking sets and \(L^4\)-norm bounds for automorphic forms*](https://doi.org/10.1007/s00208-018-1677-9), discussion of genus characters, for the classical narrow genus formulas. The prime number theorem of Chebotarev is only used for fixed number fields, as in [Pierce, Turnage-Butterbaugh and Wood, *An effective Chebotarev density theorem for families of number fields*](https://arxiv.org/abs/1709.09637), introduction and classical baseline. No uniformity with a growing field, growing discriminant, or growing residue modulus is used.
