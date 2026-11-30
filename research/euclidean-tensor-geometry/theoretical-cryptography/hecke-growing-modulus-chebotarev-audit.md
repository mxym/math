# A growing-modulus bound for a Hecke residue collision

The fixed-modulus identities for primes in a prescribed modular Galois class do not by themselves give an estimate uniform in the modulus. This note makes one such uniform inference under Dedekind GRH and first checks a sign in the underlying fixed-modulus literature. The conclusion concerns the information in an entire coefficient-residue sequence. It does not evaluate a coefficient at a supplied composite index or give a factoring or recovery procedure.

## 1. The even-power sign in Serre's \(P_0^-\) case

In [Serre, *Divisibilité de certaines fonctions arithmétiques*, exercise (6.4)](https://www.numdam.org/item/SDPP_1974-1975__16_1_A15_0.pdf), \(P_0^-\) has two conditions: \(p\equiv-1\bmod Nm\) and the action of \(T_p\) on the reduced space of weight \(k\) and character \(\epsilon\) is zero. Here \(\mathfrak m\) is the coefficient ideal and \(m\) its norm. The text gives \((-1)^{r/2}\) for its even-\(r\) scalar and zero for odd \(r\). The even scalar in this branch should be **\(1\)** for the usual Hecke operators.

Indeed \(m\) annihilates the additive group of the coefficient quotient, and \(\epsilon(p)=\epsilon(-1)=(-1)^k\). Thus \(p^{k-1}\epsilon(p)=-1\) in the quotient. The standard good-prime identity \(T_{p^{r+2}}=T_pT_{p^{r+1}}-\epsilon(p)p^{k-1}T_{p^r}\), with \(T_1=1\), gives \(T_{p^{r+2}}=T_{p^r}\) there. Equivalently, the general zero-trace even scalar is \((-\epsilon(p)p^{k-1})^{r/2}\), not \((\epsilon(p)p^{k-1})^{r/2}\). See [Couveignes–Edixhoven, §2.2](https://arxiv.org/pdf/math/0605244v3#page=50) for the conventional Hecke normalization. This does not dispute the positive-density conclusion for \(P_0^-\).

For a fixed literal check take weight 12, level one, \(\mathfrak m=(3)\), and \(p=2\). The integral weight-12 space has basis \(E_4^3,\Delta\), as is also seen by comparing their first two coefficients. Modulo 3, the first form is just the constant series 1, on which \(T_2\) acts by \(1+2^{11}=0\); on \(\Delta\) it acts by \(\tau(2)=-24=0\bmod3\). Thus \(2\) belongs to this \(P_0^-\). But \(\tau(4)=(-24)^2-2^{11}=-1472\equiv1\bmod3\), not \(-1\bmod3\). The same sign can be checked at \(p=19\) modulo 5 on \(\Delta\), where \(\tau(19)=10661420\) and \(19\equiv-1\bmod5\).

## 2. Uniform variable-modulus comparison, conditional on Dedekind GRH

Let \(\tau\) be the coefficients of the normalized level-one cusp form \(\Delta\). There is an absolute \(c_0>0\) such that, under Dedekind GRH, for every sufficiently large real \(X\) and **every** integer
\[
2\le M\le c_0\frac{X^{1/32}}{\sqrt{\log X}},
\]
there are squarefree \(m_2,m_4\in[X,3X/2]\) with respectively two and four distinct prime divisors, both coprime to \(M\), for which
\[
m_2\equiv m_4\equiv1\bmod M,\qquad
\tau(m_2^r)\equiv\tau(m_4^r)\equiv
\begin{cases}0,&r\ \text{odd},\\1,&r\ \text{even}\end{cases}\pmod M
\quad(r\ge0).
\tag{1}
\]
In particular for dyadic \(X\) the indices have the same binary length. The modulus is quantified before choosing the pair; the statement does not give one pair simultaneously for all such \(M\).

**Finite Galois parameters.** For \(\ell^a\parallel M\), take the reduction modulo \(\ell^a\) of an integral stable lattice for [Deligne's \(\ell\)-adic representation of \(\Delta\)](https://www.numdam.org/item/SB_1968-1969__11__139_0.pdf). Combine these by CRT to a representation \(\rho_M\) over \(R=\mathbb Z/M\mathbb Z\), together with the mod-\(M\) cyclotomic character \(\chi_M\). Let \(K_M\) be the extension defined by the common kernel. These representations are unramified away from \(M\), including when \(M\) has repeated prime factors. Also \(\det\rho_M=\chi_M^{11}\). One may deduce the identity from the good-prime characteristic polynomial and Chebotarev on finite quotients, or directly from the determinant in the compatible system.

Consequently the group \(G_M\) embeds into the set of pairs \((A,u)\) with \(A\in\mathrm{GL}_2(R)\), \(u\in R^\times\), and \(\det A=u^{11}\). For each \(u\) the matrix fiber has size \(|\mathrm{SL}_2(R)|\le M^3\). Indeed a first column giving determinant 1 must be unimodular, and for each unimodular column the determinant as a function of the second column is a surjective additive map \(R^2\to R\), with fiber size \(M\). Therefore, writing \(d_M=[K_M:\mathbb Q]\),
\[
d_M\le M^3\varphi(M)\le M^4.
\tag{2}
\]
This bound does not assume that the prime-power images are independent or surjective, and does not pay a separate unconstrained cyclotomic factor on top of \(M^4\).

One also has \(\log|\operatorname{disc}K_M|\le 5d_M\log M\). In fact the different exponent at a prime over \(\ell\) is at most \(e-1+e\,v_\ell(e)\), where \(e\) is the ramification index; see [Serre, *Local Fields*, III §6, remark following Proposition 13](https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/Serre-Local.pdf). In a Galois extension of degree \(d_M\), summing with residue degrees gives \(v_\ell(\operatorname{disc}K_M)\le d_M(1+v_\ell(d_M))\). Ramification only at primes of \(M\) now gives
\[
\log|\operatorname{disc}K_M|
 \le d_M\bigl(\log\operatorname{rad} M+\log d_M\bigr)
 \le 5d_M\log M .
\tag{3}
\]

**The class and the interval estimate.** Let \(C_M\) be the conjugacy class of the image in \(G_M\) of complex conjugation. In each characteristic-zero representation, complex conjugation squares to 1 and has determinant \(-1\), hence its trace is zero. These trace and determinant values remain valid after integral reduction, even at 2. Its cyclotomic component is \(-1\). Thus at any good prime with class \(C_M\),
\[
p\equiv-1\bmod M,\qquad \tau(p)\equiv0\bmod M,\qquad p^{11}\equiv-1\bmod M .
\tag{4}
\]
The assertion that these primes have positive density for a **fixed** \(M\) is classical. The closely related [Lichtenstein, Theorem 1.1 and its proof, pp. 3421, 3425](https://doi.org/10.1090/S0002-9939-08-09333-7) already uses complex conjugation in a joint Galois extension for modular annihilation. It gives an effective bound for a first qualifying prime, with the stated dependence on the modulus and form space; that first-prime statement is not a guarantee of several primes in each prescribed relative interval. [Gun–Murty, §2](https://nyjm.albany.edu/j/2014/20-14p.pdf) count all trace-zero primes with a variable coefficient modulus; their count does not impose the additional congruence on the prime that fixes the sign in the Hecke recurrence. The interval estimate used here is an application of [Grenié–Molteni, Corollary 1.2](https://sites.unimi.it/molteni/research/papers-pdf/44-molteni-An_explicit_Chebotarev_density_theorem_under_GRH.pdf). We use their \(\pi_{C_M}\), the unweighted count of unramified primes, not a function that includes prime powers or assigns weights at ramified primes.

For \(Y\ge 3\) and fixed \(h>1\) the corollary, at \(Y\) and \(hY\), gives
\[
\frac{|G_M|}{|C_M|}
   \bigl(\pi_{C_M}(hY)-\pi_{C_M}(Y)\bigr)
 =\int_Y^{hY}\frac{du}{\log u}
   +O_h\!\left(\sqrt Y\bigl(\log|\operatorname{disc}K_M|+d_M\log Y\bigr)\right).
\tag{5}
\]
In particular after normalization the relative error is \(O_h(d_M\log^2 X/\sqrt Y)\) when \(M\le X\) and \(Y\) is a fixed power of \(X\). Put \(Y=X^{1/j}\), \(h=(3/2)^{1/j}\), first for \(j=2\), then for \(j=4\). Equations (2)–(3) and the upper bound on \(M\) make this relative error at most \(1/2\) in both intervals by choosing \(c_0\) sufficiently small. The lower bound for the actual number of primes in each interval is then \(\gg_j Y/(d_M\log X)\), since \(|C_M|\ge1\). It tends to infinity uniformly in this range. Here \(Y>M\) for sufficiently large \(X\), so none of these primes divide \(M\).

A product of \(j\) distinct primes in its interval lies in \([X,3X/2]\). For a prime in (4), the Hecke recurrence gives \(\tau(p^r)\equiv1\) at every even \(r\) and zero at every odd \(r\), independently of \(p\). Multiplicativity gives the coefficient assertion in (1), and the two even values of \(j\) give the index residue 1. This proves (1).

## 3. Scope of the uniform statement

As a simultaneous-moduli consequence, for each fixed \(0<c<1/32\), take \(M\) to be the least common multiple of all integers up to \(\lfloor c\log X\rfloor\). The prime number theorem gives \(\log M=(c+o(1))\log X\), so the same pair in (1) gives congruence of the index and every power coefficient modulo **all** \(b\le c\log X\) at once. The quantitative dependence in (5) is what permits this; a positive-density assertion with \(M\) fixed does not exchange the two quantifiers. Conversely no conclusion is made here about every growing choice of moduli, exact coefficients, or identities when the entire integer index is available. The threshold \(1/32\) is a sufficient exponent from these estimates, not a necessity or an optimality claim.

The [previous fixed-residue comparison](https://github.com/mxym/math/blob/697e025e8627d550c28f6cab511cc4bd31d63464/research/euclidean-tensor-geometry/theoretical-cryptography/hecke-prime-composite-interface-audit.md) used the identity class, with local coefficients \(r+1\); its equal-length collisions generally require exponent congruences in the number of prime divisors. Here the complex conjugation class gives the simple \(0,1\) law, fixed counts two and four, and a uniform growing range under a specified hypothesis. No estimate for the cost of recovering arithmetic data, no practical computation, and no use of any empirical cryptographic instance is asserted.
