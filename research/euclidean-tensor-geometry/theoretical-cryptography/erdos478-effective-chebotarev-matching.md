# An effective density-one bound for equal-factorial matchings

Research note, 1 December 2026. Author checked. Quantitative supplement to [the factorial-residue matching note](https://github.com/mxym/math/blob/d67591c48138418351c161e9f4833c285cc0f45a/research/euclidean-tensor-geometry/theoretical-cryptography/erdos478-factorial-residue-short-matching-density-one.md).

Let \(M(p)\) be the largest number of disjoint pairs of indices in \(\{2,\ldots,p-1\}\) with equal factorials modulo \(p\), and let \(\log_j\) denote the \(j\)-fold iterated natural logarithm. Fix a finite Galois extension \(L/\mathbb Q\) and a nonempty union \(C\) of conjugacy classes in its Galois group. Let \(\pi_C(X)\) be the number of unramified rational primes \(p\le X\) with Frobenius in \(C\). For every fixed \(0<\eta<1\), the unconditional estimate
\[
 \#\{p\le X:\ {\rm Frob}_{p,L/\mathbb Q}\subset C,\ \
       M(p)<\exp((\log_3 X)^{1-\eta})\}
 \ll_{L,C,\eta}\frac{\pi_C(X)}{\log_4 X}                       \tag{1}
\]
holds for sufficiently large \(X\); the primes in the count are required to be unramified. For any \(C\), the rate is relative to that fixed condition; it is not a statement uniform in varying extensions. In particular the same bound holds for the number of missing residues, since it is at least \(M(p)\). It is also valid within any fixed reduced arithmetic progression. This is an absolute lower scale for almost all primes, not a leading asymptotic.

The earlier note gives the qualitative, fixed-target form and the independent GRH average bound. The present improvement comes from using effective Chebotarev on fields of degree at most \(O_L(H^2)\) with \(H=(\log_2 X)^{1/3}\), while pinning any exceptionally close real zero to the *fixed* subfield \(L\). The use of Stark for a single odd-degree root field already occurs in [Klurman–Munsch (2017), equation (2.5)](https://www.numdam.org/item/10.5802/jtnb.974.pdf#page=5).

## 1. Effective first and mixed root-count moments

Write \(D=[L:\mathbb Q]\). For \(d\ge1\), let \(f_d(t)=\prod_{0\le j<d}(t+j)-1\), \(\rho_d(p)=\#\{t\in\mathbb F_p:f_d(t)=0\}\), and \(K_d=\mathbb Q(\alpha_d)\) for a root. The earlier note proves irreducibility and \(\log|\operatorname{disc}(f_d)|\ll d^2\log(2d)\). Fix \(H=\lfloor(\log_2 X)^{1/3}\rfloor\). For an odd prime \(\ell\le H\) not dividing \(D\), take \(E=K_\ell\); for distinct such primes \(\ell,m\le H\), take \(E=K_\ell K_m\). The latter has degree \(\ell m\) by coprimality, and in either case \([LE:\mathbb Q]=D[E:\mathbb Q]\). Put \(F=LE\). Thus \(F/E\) is Galois with Galois group isomorphic by restriction to \(\operatorname{Gal}(L/\mathbb Q)\), and \([F:L]=[E:\mathbb Q]\) is odd.

The order \(\mathbb Z[\alpha_\ell]\), or \(\mathbb Z[\alpha_\ell,\alpha_m]\) in the mixed case, has a product power basis. In the mixed case its discriminant is, in absolute value,
\[
 |\operatorname{disc}f_\ell|^m |\operatorname{disc}f_m|^\ell
\]
because the trace pairing is the tensor product of the two power-basis trace pairings. Similarly the order obtained in \(F\) by multiplying this basis with an integral basis of \(L\) has discriminant equal in absolute value to the previous order discriminant to the power \(D\) times \(|\Delta_L|^{[E:\mathbb Q]}\). For the tensor identities, the embeddings of a compositum of full product degree are the full set of pairs of embeddings; hence the trace pairing factors. In particular, writing \(n_F=[F:\mathbb Q]\), we have uniformly
\[
 n_F\ll_L H^2,\qquad
 \log|\Delta_F|\ll_L H^3\log(2H).                             \tag{2}
\]
The same logarithmic bound holds for these order discriminants, by their displayed descriptions.

The rational primes away from these order discriminants have an exact interpretation. Degree-one primes of \(E\) above \(p\) number \(\rho_\ell(p)\), or \(\rho_\ell(p)\rho_m(p)\) in the mixed case: after reduction to \(\mathbb F_p\), maps from the power-basis order to \(\mathbb F_p\) correspond to a single root, or to an independently chosen pair of roots in the two variables. This order equals the full integer ring after tensoring with \(\mathbb F_p\) since the index is prime to \(p\). A degree-one prime of \(E\) above \(p\) has relative Frobenius in the class \(C\) in \(F/E\) precisely if \(p\) has Frobenius in \(C\) in \(L/\mathbb Q\): restriction agrees and both residue field sizes are \(p\). The prime ideals of \(E\) of higher degree and norm at most \(X\) number \(O(H^2\sqrt X)\), since their underlying rational prime is at most \(\sqrt X\). Including or excluding the primes supported on the order discriminants costs \(O_L(H^5\log(2H))\) for root and ideal counts, by (2), the bound on the order discriminants, and the degree-product bound on the contribution per rational prime.

Use [Thorner–Zaman, *A unified and improved Chebotarev density theorem*, Theorem 1.1](https://arxiv.org/pdf/1803.02823) for each class in \(C\) on \(F/E\). Its hypotheses hold here: \(F\ne\mathbb Q\) and \(\log X\gg_L\log|\Delta_F|+n_F\log n_F\) by (2). The relative error from the two exponential terms is \(O_{L,A}((\log X)^{-A})\) for each fixed \(A\). The potential exceptional term involves a real zero \(\beta\) of \(\zeta_F\), and is also negligible uniformly. Indeed, [Stark (1974), Lemma 8](https://gdz.sub.uni-goettingen.de/download/pdf/PPN356556735_0023/PPN356556735_0023.pdf#page=152) says that if \(\beta\ge1-(4n_F!\log|\Delta_F|)^{-1}\) then it is a zero of a quadratic subfield of \(F\). Every such quadratic subfield \(Q\) is contained in \(L\), because otherwise \([LQ:L]=2\) would divide the odd \([F:L]\). These finitely many fixed zeta functions have no real zeros in a fixed interval directly below 1 (an effective bound follows, for example, by the bound on the exceptional zero recalled in equation (1.4) of Thorner–Zaman). In the remaining case
\[
 1-\beta>(4n_F!\log|\Delta_F|)^{-1}\ge(\log X)^{-1/4}
\]
for sufficiently large \(X\), since the logarithm of the denominator is \(O_L(H^2\log(2H))=o(\log_2 X)\). In both cases \(\operatorname{Li}(X^\beta)=O_{L,A}(X/(\log X)^A)\). No uniform zero assumption about moving quadratic fields is used.

Writing \(\delta=|C|/|\operatorname{Gal}(L/\mathbb Q)|\), the relative prime ideal counts are thus \(\delta\operatorname{Li}(X)(1+O_L((\log X)^{-3}))\), uniformly for our \(\ell,m\). The same is true of \(\pi_C(X)\) by applying the same theorem to the fixed extension \(L/\mathbb Q\), or the ordinary prime number theorem with its classical error when \(L=\mathbb Q\). The losses just estimated for the degree-one restriction and bad primes are absorbed in the same relative error. Consequently if \(\mathbb E_{X,C}\) denotes the uniform average over these rational primes then
\[
 \mathbb E_{X,C}\rho_\ell(p)=1+O_L((\log X)^{-3}),\qquad
 \mathbb E_{X,C}\rho_\ell(p)\rho_m(p)=1+O_L((\log X)^{-3})
 \quad(\ell\ne m),                                           \tag{3}
\]
with both errors uniform for \(\ell,m\le H\). Implicit constants may also depend on \(C\), and the weaker displayed dependence on \(L\) alone follows by taking the maximum over the finitely many choices of \(C\) in fixed \(L\).

## 2. Quantitative transfer to a matching

Let \(y=\exp(2(\log_3 X)^{1-\eta})\), and let \(\mathcal P\) be the odd prime distances in \([y,H]\) coprime to \(D\). Then \(\log H=(1/3)\log_3 X+o(1)\), and \(y<H\) for large \(X\). Mertens' theorem for primes gives
\[
 \mu=\sum_{\ell\in\mathcal P}\frac1\ell
     =\log\log H-\log\log y+o(1)
     =\eta\log_4 X+O(1).
\]
Put \(Y=\sum_{\ell\in\mathcal P}\rho_\ell(p)/\ell\). The inequalities \(\rho_\ell^2\le\ell\rho_\ell\), (3), and expansion around \(\mu\) show
\[
 \mathbb E_{X,C}(Y-\mu)^2
 \le (1+O_L((\log X)^{-3}))\mu+O_L(\mu^2(\log X)^{-3})\ll_L\mu.
\]
Thus \(Y\ge\mu/2\) except on an \(O_{L,\eta}(1/\log_4 X)\) relative fraction.

The earlier note's resultant bound gives
\[
 0<|\operatorname{Res}(f_a(t),f_b(t+a))|\le(5H)^{H^2}
 \quad (1\le a,b\le H).
\]
Hence for \(p>(5H)^{H^2}\) no two width-\(H\) equal-factorial edges share an index. The primes up to this threshold are negligible in (1), since \((5H)^{H^2}=\exp(o(\log_2 X))\). After deleting indices 0 and 1, at most two edges are lost. For the remaining primes with \(Y\ge\mu/2\), the matching of distances in \(\mathcal P\) therefore has at least
\[
 \sum_{\ell\in\mathcal P}\rho_\ell(p)-2\ \ge\ y\,\mu/2-2
 \ \ge\ \exp((\log_3 X)^{1-\eta})
\]
edges for all large \(X\). This establishes (1).

The same calculation permits a tradeoff: with the same \(H\), choose \(y=H^{1/u}\), where \(u=u(X)\to\infty\) and \(u\le(\log H)/3\). Then \(\mu=\log u+O(1)\), uniformly even if \(y\) stays bounded. Apart from relative \(O_L(1/\log u)\) exceptions there is a matching of size at least \(cH^{1/u}\log u\) for an absolute \(c>0\). The constants needed to apply effective Chebotarev uniformly remain for fixed \(L\) throughout; no field is allowed to grow except the factorial root fields used internally in the proof.
