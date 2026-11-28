# First-order damping of weakly occupied quadratic phase interactions

Let \(G=(V,E)\) be an arbitrary simple graph. Let \(X_i\) be independent bits with rational minority probabilities \(p_i\le1/2\), and \(\beta_i\in\{1,i,-1,-i\}\). Define
\[
 A=\mathbb E\!\left[\prod_i \beta_i^{X_i}
                  (-1)^{\sum_{ij\in E}X_iX_j}\right],\qquad
 \tau=\max_i \sum_{j\sim i}p_j,\quad
 \mu=\sum_{ij\in E}p_ip_j .
\]
Assume \(\tau\le2^{-20}\); no ordinary-degree bound is imposed. If an isolated linear factor vanishes, then \(A=0\) exactly. Otherwise put \(f_i=1-p_i+\beta_i p_i\) and \(u_i=\beta_i p_i/f_i\) for the nonisolated vertices, and set
\[
 A_0=\left(\prod_i f_i\right)
              \exp\!\left(-2\sum_{ij\in E}u_iu_j\right).
\]
Then \(A\ne0\), \(|A|\le e^{-\mu}\), and
\[
 A=A_0 e^E,\qquad |E|\le 16384\,\tau\,\mu,\qquad
 |A-A_0|\le 16384\,\tau .
\tag{1}
\]
In particular if \(\beta_i=1\) throughout, \(A>0\) and its real log is \(-2\mu\) plus an error of magnitude at most \(16384\tau\mu\). This is an absolute estimate on the input scale; the leading expression alone need not be a relative approximation uniformly in \(\mu\).

The damping estimate removes the global \(\mu\) promise from the **fixed-accuracy polynomial** result in [the weighted phase note](FactorWeightedQuadraticPhase.md) whenever this local weighted-neighborhood hypothesis holds. If \(\mu\) is large we can return zero, and otherwise the preceding weighted support cutoff suffices. It does not remove the local hypothesis or give a circuit simulation for unrestricted \(\mathsf{BQP}\).

## 1. Quantifying the first cluster term

For a nonisolated vertex one has \(p_i\le\tau\), as its probability occurs in a neighbor's weighted sum. Thus \(f_i\ne0\). Set
\(\alpha=\max_i\sum_{j\sim i}|u_j|\le2\tau\) and \(\mu_u=\sum_{ij\in E}|u_iu_j|\le4\mu\). Remove the isolated vertices after recording their factors. The normalized \(A/\prod f_i\) is \(Z_V(1)\) of the disjoint-support expansion in [the weighted phase note, Section 2](FactorWeightedQuadraticPhase.md), with pair interactions \(\omega=-1\), so a two-vertex component has activity \(w(\{i,j\})=-2u_i u_j\) if adjacent. The support sums there give
\[
 \sum_{|S|=k}|w(S)|\le16\mu_u(8\alpha)^{k-2},\qquad
 \sum_{S\ni j,\ |S|=k}|w(S)|\le |u_j|(8\alpha)^{k-1},\quad k\ge2.
\]
Also every deletion ratio for a single vertex on \(|z|\le2\) has modulus at least \(1/2\). We now refine this bound at \(z=1\).

In any induced allowed set \(W\) and \(j\in W\), the ratio \(Z_W/Z_{W-j}\) equals \(1+D_j(W)\), where
\[
 D_j(W)=\sum_{j\in S\subseteq W} w(S)\,\frac{Z_{W\setminus S}}{Z_{W-j}}.
\]
All \(Z\)'s here are evaluated at one. Sequential deletion bounds each quotient by \(2^{|S|-1}\), so \(|D_j(W)|\le32\alpha |u_j|\) using the rooted bound and the present small \(\alpha\). Its reciprocal differs from one by at most \(64\alpha |u_j|\) in modulus, since the denominator has modulus at least \(1/2\). In particular \(|u_j|\le1\) and all the logarithms of these ratios use the branch near one. Their sum along deletion of all vertices is the normalized analytic log of \(Z_V\). This follows by applying the same deletion identities on the path of \(z\) from zero to one, where ratio minus one remains strictly inside the disk of radius \(1/2\).

Fix a deletion order. Each component \(S\) enters the sums of the \(D_j\)'s exactly once, at its first deleted member. The error obtained by replacing the two-vertex quotient by one is at most \(128\alpha\mu_u\), from its reciprocal one-vertex ratio bound. The contributions of components of size at least three sum in modulus to at most
\[
 32\mu_u\sum_{t\ge1}(16\alpha)^t\le1024\alpha\mu_u .
\]
Likewise the sum of \(|D_j|\) is at most \(4\mu_u+1024\alpha\mu_u\le5\mu_u\). From \(|\log(1+z)-z|\le|z|^2\) for \(|z|\le1/2\), the accumulated log-linearization error is at most \((32\alpha)(5\mu_u)=160\alpha\mu_u\). Thus
\[
 \left|\log Z_V(1)+2\sum_{ij\in E}u_iu_j\right|
       \le2048\alpha\mu_u\le16384\tau\mu ,
\]
proving the logarithmic part of (1).

## 2. Input-scale amplitude decay and approximation

Call \(i\) bad if \(\beta_i\ne1\), and let \(\mu_b\) be the interaction weight of edges meeting a bad vertex; write \(\mu_g=\mu-\mu_b\). Put \(P_b=\sum_{i:\beta_i\ne1}p_i\), so \(\mu_b\le\tau P_b\). For a bad linear field \(|f_i|\le e^{-p_i/2}\): for \(\beta_i=\pm i\) this follows from \(|f_i|^2=1-2p_i(1-p_i)\), and for \(\beta_i=-1\) it follows from \(1-2p_i\le e^{-2p_i}\). On a good-good edge \(u_i u_j=p_ip_j\), and on any other edge \(|u_i u_j|\le4p_ip_j\). Therefore
\[
 \log|A_0|
 \le-\tfrac12 P_b-2\mu_g+8\mu_b
 \le-\tfrac32\mu .
\]
For the last inequality use \((1/2-8\tau)P_b\ge(3/2)\mu_b\). Combining this with the log correction yields \(\log|A|\le-\mu\) since \(16384\tau\le1/64\). Further \(|e^E-1|\le|E|e^{|E|}\), so \(|A-A_0|\le16384\tau\, \mu e^{-\mu}\le16384\tau\), as claimed. If all \(\beta=1\), positivity follows also from the real zero-free interpolation from \(Z_V(0)=1\).

For fixed requested absolute accuracy \(\varepsilon\), whenever \(\mu\ge\lceil\log_2(8/\varepsilon)\rceil\), zero is an adequate approximation. Otherwise apply the deterministic additive method of the weighted phase note at cost \(n^{O(\log(1/\varepsilon))}\operatorname{poly}(N)\). This is polynomial for fixed error, regardless of ordinary degree, with no promise on total interaction mass. When \(16384\tau\le\varepsilon/2\), one may use \(A_0\) instead with elementary numerical exponential evaluation to absolute error \(\varepsilon/2\). With rational inputs this last evaluation has polynomial cost in \(N,\log(1/\varepsilon)\), since all \(f_i\)'s and \(u_i\)'s are exact rationals of polynomial bit length, the exponent has polynomial magnitude, and imaginary argument reduction and real range truncation have polynomial precision. These observations are for this fixed sign-interaction setting, not for arbitrary complex edge tables.

Run [verify_factor_weak_phase_damping.py](verify_factor_weak_phase_damping.py) in normal Python 3 for exact rational checks of the signed first-term approximation and the local deletion inequalities on finite instances.
