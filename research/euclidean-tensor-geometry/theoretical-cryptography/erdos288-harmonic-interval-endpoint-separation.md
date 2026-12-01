# Superquadratic separation and sparse endpoint projections in Erdős problem 288

Author-checked research note, 2026-12-01. The finiteness question is not answered.

For positive integers a≤b and c≤d put R(a,b)=∑_{a≤n≤b}1/n. Order the two intervals by their right endpoints, b≤d, and suppose R(a,b)+R(c,d)=M∈ℤ. Let h=d−c+1 be the length of the upper-endpoint interval and Q the reduced denominator of R(a,b), equivalently of R(c,d).

**Theorem.** Uniformly for all such pairs with b sufficiently large,
\[
d\gg (b/\log b)^{60/29},\qquad h\ll d^{29/60},\qquad
h\log d\asymp b,\qquad
0<M-R(a,b)\ll \frac{b}{d\log d}.
\]
In particular, eventually d>b^{41/20} and \(0<M-R(a,b)\ll b^{-1-1/20}\). The set of possible smaller right endpoints b has natural density zero, even allowing M to depend on both intervals. The number of possible larger right endpoints d≤X is (O(X/\log X)). Also \(\log Q\sim b\); consequently \(h\log d\ge (1-o(1))b\) and in the singleton-upper-interval case \(\log d\sim b\). Along any family with \(\log d/\log b\to\infty\), one has \(h\log d\sim b\). Each bounded range of b supports only finitely many pairs independently of these asymptotics. No assumption of disjointness is needed; the endpoint bounds imply disjointness for large b.

## 1. Basic valuation and long-window bootstrap

A rational sum with a single strictly lowest valuation at a prime p has that valuation. If p>d/2 is an odd prime in [c,d], among all denominators of both intervals its only possible positive multiple is p itself. It occurs with multiplicity 1 or 2, a p-adic unit, so the total has p-adic valuation −1. By [Baker–Harman–Pintz, Theorem 1](https://www.cs.umd.edu/~gasarch/BLOGPAPERS/BakerHarmanPintz.pdf#page=1), [d−d^{21/40},d] contains a prime for large d. If h≥d^{21/40}+1 then this real interval is contained in [c,d]. Therefore
\[
h\le d^{21/40}+O(1),\qquad R(c,d)\ll d^{-19/40}=o(1).
\tag{1}
\]
In particular c∼d. If b is bounded, R(a,b) ranges over finitely many rationals. Their least positive gaps to a strictly greater integer have a strictly positive minimum (take gap 1 for an integer); (1) and R(c,d)>0 show that d is bounded as well.

Now take b large, hence d large. Positivity implies M≥1 and R(a,b)≥1−o(1). If a>b/2, then R(a,b)≤log 2+O(1/b), by integral comparison, a contradiction. Thus a≤b/2. Every prime p∈(b/2,b] occurs once as a denominator in [a,b]; no other denominator of that interval is a multiple of p. If no term of [c,d] is divisible by p, the same valuation argument rules out integrality. It follows that
\[
\prod_{b/2<p\le b}p \mid \prod_{n=c}^d n,\qquad
(1/2+o(1))b\le h\log d
\tag{2}
\]
by the prime number theorem. In particular \(b\ll h\log d\). Equations (1) and (2) imply \(b\ll d^{21/40}\log d\).

## 2. Two large-prime-factor windows

The following common mechanism is useful. Suppose there is \(n\in[c,d]\) with a prime divisor \(p>\max(b,h)\) and \(p^2>d\). The interval [c,d] has diameter h−1, so n is the only denominator in it divisible by p, to exponent 1. No denominator of [a,b] is divisible by p. The total then has valuation −1, impossible.

First use [R. C. Baker, *The greatest prime factor of the integers in an interval*, Acta Arith. 47 (1986), (1), printed p.193](https://matwbn.icm.edu.pl/ksiazki/aa/aa47/aa4733.pdf#page=1). For all sufficiently large x there is \(n\in(x,x+\sqrt{x}]\) with a prime \(p>x^{7/10}\) dividing n. Apply it at \(x=d-\lceil\sqrt d\rceil\) if \(h\ge\lceil\sqrt d\rceil+1\). Then \((x,x+\sqrt{x}]\subset[c,d]\), \(x\sim d\), and \(p\gg d^{7/10}\). The bounds (1)–(2) give \(p>h,b\) since \(7/10>21/40\), and \(p^2>d\). This is impossible, yielding \(h\ll\sqrt d\), then \(b\ll\sqrt d\log d\) by (2).

Now apply [Laishram–Murty, *Grimm's conjecture and smooth numbers*, Michigan Math. J. 61 (2012), 151–160, Lemma 2.5](https://arxiv.org/pdf/1306.0765#page=6), [journal DOI](https://doi.org/10.1307/mmj/1331222852). That lemma, extending Ramachandra (1969), gives for \(1/33<\lambda<1/29\), \(\alpha=(1-\lambda)/2\), and large x a positive lower bound of constant times \(x^\alpha\) for the sum over \(j\le x^\alpha\) of
\(\pi((x+x^\alpha)/j)-\pi(x/j)\). We need only one pair (j,p), so there is an integer \(jp\in(x,x+x^\alpha]\) with \(p>x/j\ge x^{1-\alpha}\). Use \(\lambda=1/30\), so \(\alpha=29/60\), and \(x=d-\lceil d^\alpha\rceil\) if \(h\ge\lceil d^\alpha\rceil+1\). Then the entire window fits in [c,d], and \(p\gg d^{31/60}\) exceeds both \(\sqrt d\) and the updated bounds \(h\ll\sqrt d,\ b\ll\sqrt d\log d\). The same contradiction yields \(h\ll d^{29/60}\).

By (2), \(b\ll d^{29/60}\log d\). If \(d\ge b^{60/29}\) the claimed separation is automatic, and otherwise \(\log d\le(60/29)\log b\), giving \(d\gg (b/\log b)^{60/29}\). The exponent 41/20 is strictly below 60/29, so \(d>b^{41/20}\) for all sufficiently large b. No optimality is asserted. Both external windows are used at real x∼d; the upper-endpoint inclusions account for rounding.

## 3. Upper length and common reduced denominator

We give the short proof of the known upper-denominator divisibility condition before using it to estimate the product. If \(h\ge b\) (so \(h\ge2\) here), then \(c>h\) by (1). The classical [Sylvester–Schur theorem](https://arxiv.org/pdf/2603.27990#page=1) gives a prime \(p>h\) dividing the product of the h consecutive integers in [c,d]. Its unique multiple in [c,d] has strictly negative reciprocal valuation and no denominator of [a,b] is divisible by p. Hence \(h<b\). If some n∈[c,d] has \(p^e\mid n\) with \(p^e>b\), choose e as its exact exponent. The diameter of [c,d] is less than \(p^e\), so all other denominators of that interval have p-exponent smaller than e; all those in [a,b] do too. Again the sum has negative valuation. Thus every n∈[c,d] divides \(\Lambda_b=\operatorname{lcm}(1,\ldots,b)\).

Write \(P=\prod_{n=c}^d n\) and \(L=\operatorname{lcm}(c,\ldots,d)\). For each p and j≥1, the number \(t_j\) of multiples of \(p^j\) in [c,d] satisfies \(\max(t_j-1,0)\le\lfloor(h-1)/p^j\rfloor\). Sum over j to see \(v_p(P/L)\le v_p((h-1)!)\). Since \(L\mid\Lambda_b\), we have
\[
P\mid\Lambda_b(h-1)!,\qquad
h\log c\le \psi(b)+\log((h-1)!).
\tag{3}
\]
Here \(\psi(b)=\log\Lambda_b=(1+o(1))b\) by the prime number theorem. Since \(c\sim d\), \(h<b\), and \(d>b^{41/20}\), it follows that \(\log c-\log h\gg\log d\). Using \(\log((h-1)!)\le h\log h\) in (3) yields \(h\log d\ll b\), completing the two-sided order from (2). As \(R(c,d)\le h/c\), we get \(R(c,d)\ll b/(d\log d)\ll b^{-1-1/20}\).

To sharpen the lower side of (2), fix any ε>0. Every prime εb<p≤b has at least one multiple in [a,b]: for p>b/2 the multiple is p, and otherwise the hitherto established \(a\le b/2\) makes the length of [a,b] at least p. Take b large enough (depending on ε) that \(p^2>b\). The contribution from denominators divisible by p is \(\frac1p T\), where T is a nonempty sum of some of the reciprocals of the finitely many positive integers up to \(\lceil1/\epsilon\rceil\). Such T are positive rationals with numerators and denominators bounded in terms of ε. Thus \(v_p(T)=0\) for sufficiently large b, and this part cannot be cancelled by the other p-integral summands. Each such p divides Q. Therefore \(\log Q\ge\vartheta(b)-\vartheta(\epsilon b)=(1-\epsilon+o(1))b\). As \(Q\mid\Lambda_b\), first let b→∞ then ε→0 to obtain \(\log Q\sim b\).

The reduced denominators of R(a,b) and M−R(a,b) are equal by coprimality of numerator and denominator. Thus \(Q\mid P\) and \(\log Q\le h\log d\). If h=1 then \(Q=d\) exactly. If \(\log d/\log b\to\infty\), (3) has \(h\log h=o(h\log d)=o(b)\), and \(h\log d-h\log c=o(b)\) because c∼d. This proves the stated sharpenings. The exponent from §2 did not assume this stronger lower side.

## 4. A zero-density set of smaller right endpoints

The error condition from §3 is uniform in M. In the following paragraph write it as \(0<M-R(a,b)\le Cb^{-1-\gamma}\), with fixed positive \(C,\gamma\) (one may take \(\gamma=1/20\)). For fixed M, integral comparison gives \(a\asymp_M b\) as \(b\to\infty\); this also follows from \(R(a,b)\ge\log((b+1)/a)\) and \(R(a,b)\le a^{-1}+\log(b/a)\). The elementary harmonic-number expansion \(H_n=\log(n+1/2)+\gamma_{\rm E}+O(n^{-2})\) now gives
\[
R(a,b)=\log\frac{b+1/2}{a-1/2}+O_M(b^{-2}),\qquad
a-\tfrac12=e^{-M}(b+\tfrac12)+O_M(b^{-\gamma}+b^{-1}).
\tag{4}
\]
For fixed positive M, \(e^{-M}\) is irrational (indeed transcendental). The fractional parts of \(e^{-M}(b+1/2)+1/2\) are equidistributed, by the geometric-series proof of Weyl's criterion for an irrational rotation. Equation (4) forces these fractional parts to approach zero on the circle as b runs over solutions. For every fixed δ>0, all but finitely many such b belong to the preimage of the circular δ-neighborhood of zero, a set of density \(2\delta\) if δ≤1/2. Let δ→0. For each fixed M the smaller endpoints have density zero.

It remains to justify the union over unbounded M. Pick a b threshold, independently of a and M, such that \(Cb^{-1-\gamma}<1/(b+1)\) above the threshold. For fixed (a,M) there is at most one b above it satisfying the error condition: if \(b_1<b_2\) were two, their partial sums differ by at least \(1/(b_1+1)\), exceeding \(M-R(a,b_1)\). Also \(M\le 2+\log(b/a)\) for all sufficiently large b, by \(R(c,d)<1\) and integral comparison. So for b≤X and M≥M₀, there are at most \(e^2Xe^{-M}\) possibilities for a at each M, and at most this many b. Sum the geometric series to obtain \(O(Xe^{-M_0})\) for the entire tail, apart from the fixed b threshold. The finitely many M<M₀ contribute o(X). First taking the upper limit as X→∞ then M₀→∞ proves natural density zero. This counts smaller endpoints, not interval pairs.

## 5. A quantitative bound for the larger endpoints

Fix a dyadic block \(D\le d<2D\). Discard the fixed finite set of d coming from bounded b. Group b into bins \(B\le b<3B/2\) where B runs through a geometric sequence of ratio 3/2 starting at one fixed sufficiently large threshold; since b≤d there are O(log D) nonempty candidate bins. For each bin fix two distinct primes \(3B/4<p,q\le B\), independent of b and d within the bin; such primes exist by the prime number theorem after increasing the threshold. They satisfy \(b/2<p,q\le b\) for every b in that bin. Both primes must divide upper denominators.

The upper interval lies in \([d-H+1,d]\), where
\[
H=\left\lfloor C\min\{D^{29/60},B/\log D\}\right\rfloor
\]
with an absolute C sufficiently large for all b and d in those bins, by the two displayed bounds on h. If H=0 no d qualifies, otherwise for all large D one has \(H<\min(p,q)\) from \(H\le CB/\log D\). The divisibility conditions therefore force \(d\bmod p\) and \(d\bmod q\) separately to be in \(\{0,\ldots,H-1\}\). By the Chinese remainder theorem these are exactly \(H^2\) residue classes modulo pq. The number of such d in [D,2D) is at most
\[
H^2\left(\frac{D}{pq}+1\right)
\ll \frac{D}{(\log D)^2}+D^{29/30}.
\]
This does not require pq≤D. After summing over O(log D) bins, the error \(D^{29/30}\log D=o(D/\log D)\). The total per dyadic block is \(O(D/\log D)\), giving \(O(X/\log X)\) by summing over blocks \(D\gg\sqrt X\) and admitting all smaller d trivially.

This counts d, not the number of pairs or possible left endpoints at d. Together with §4, both right-endpoint projections have natural density zero, and only the larger projection is given a quantitative rate here. The argument uses fixed two-prime windows chosen as a function of the b-bin and exact full-period CRT with a uniform endpoint remainder; it does not approximate pair correlations by independence on incomplete periods.

## 6. Scope, nearby work, and finite checks

Erdős and Graham, *Old and new problems and results in combinatorial number theory* (1980), p. 34, pose eventual nonexistence (including the singleton variant); see [problem #288](https://www.erdosproblems.com/288). In its [discussion](https://www.erdosproblems.com/forum/thread/288), Terence Tao describes the p-adic obstruction giving lengths o(d) at the rough scale and identifies the widely separated case. Ritvik Nayak’s May 2026 forum research note reports an intersecting-case classification and several disjoint-case obstructions, including \(h<b\), \(h=o(b)\), and every upper denominator dividing \(\Lambda_b\); see the [discussion's research-note index](https://erdosproblems.ai/wiki/problems/unit_fractions/E0288/claims/2026_05_03_nayak) for its documented scope. Those conditions are not claimed here as new; the index mentions related denominator lower bounds and fixed-length constraints, and priority for the sharper denominator consequences is not asserted. The different singleton reduction in the discussion is attributed to Rafik Zeraoulia. Lim and Steinerberger's [*On differences of two harmonic numbers*](https://doi.org/10.1112/mtk.70009) develops harmonic expansion and Diophantine approximation for a single interval near 1 (#314); those approximations neither impose a second interval nor prove this projected zero density. The focus here is the explicit superquadratic separation from two known prime-factor windows and the two projected density arguments, one uniform over all positive integer totals and the other using only two-prime endpoint constraints.

Finite rational-arithmetic checks, not used in the proof: exhaustive matching by complementary fractional parts covered all 12,880 intervals inside [1,160], counting each unordered pair once and keeping diagonal pairs. The four intersecting pairs were ([1],[1]), ([1,2],[1,2]), ([1,2],[2]), ([2],[2]); three disjoint pairs were ([1,3],[6]), ([2,3],[6]), ([3,6],[20]). A reproducible finite sampling check took 30,000 quadruples from Python Random(288), sampling d uniformly in 1..160, b in 1..d, a in 1..b, c in 1..d, in that order; rational sums used exact prefix fractions. It checked 198,457 large-prime valuations of §1, 120,549 unique large-prime valuations of §2, 30,000 product/lcm–factorial divisibilities, and 75,089 lower-interval prime incidences. Among all 12,880 single intervals, 92 met the strict condition \(0<M-R(a,b)<1/(b+1)\) for the integer M strictly above R(a,b), and no two gave the same (a,M). These finite checks offer no evidence of optimality or of the finiteness conjecture.

A separate finite CRT check for §5: using Python Random(2881), sample 2,061 ordered distinct prime pairs p,q≤85, uniform H in 1..min(p,q)−1, start in 1..10pq, and length L in 1..3pq, in that order. Each full period has exactly H² joint residues; enumeration confirmed upper bound \((\lfloor L/(pq)\rfloor+1)H^2\) and exact count on sampled complete periods.
