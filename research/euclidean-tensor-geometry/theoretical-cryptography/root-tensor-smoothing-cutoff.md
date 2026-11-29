# Matching smoothing cutoff for higher root-lattice tensors

Let \(\ell\ge4\) be fixed, \(n_i/N\to\beta_i\in(0,\infty)\), and put
\[
 F=\bigotimes_{i=1}^{\ell} A_{n_i-1},\qquad
 \Lambda=F^*,\qquad \Theta(a)=\sum_{X\in F}a^{\|X\|^2}.
\]
Here \(A_{n-1}\) is the integer zero-sum sublattice of \(\mathbb Z^n\). The tensor consists exactly of the integer arrays with zero sum on each coordinate line and has the entrywise Euclidean norm. In the [fixed macroscopic companion](https://github.com/mxym/math/blob/a9fec02de1313102421cfe51c894f75073057a09/research/euclidean-tensor-geometry/theoretical-cryptography/root-tensor-macroscopic.md), let
\[
 c_*(\boldsymbol\beta)=\inf_{0<r_i<1}
  \frac{\sum_i I(r_i)/\beta_i}{2\prod_i r_i},\qquad
 I(r)=\sup_{t\ge0}\{tr-\log I_0(t)\},
\]
where \(I_0\) is the normalized circle exponential integral. The companion establishes that \(N^{-(\ell-1)}\log\Theta(c/N)\to0\) for \(c<c_*\) and has a positive limit for \(c>c_*\). Only a smaller interval of unnormalized subcritical convergence was proved there.

**Theorem.** Put \(s_0=2^\ell\) and \(p=s_0-2\ell\). For every fixed \(0<c_0<c_*(\boldsymbol\beta)\), uniformly for \(0<a\le c_0/N\), as \(N\to\infty\),
\[
 \Theta(a)-1
   = 2\left(\prod_i\binom{n_i}{2}\right)a^{s_0}\bigl(1+O(N^{-1})\bigr).    \tag{1}
\]
In particular for every fixed such \(c_0\),
\(N^p(\Theta(c_0/N)-1)\to 2^{1-\ell}c_0^{s_0}(\prod_i\beta_i)^2\).
For every fixed \(\varepsilon>0\) one has the actual smoothing limit
\[
             \pi\eta_\varepsilon(\Lambda)^2-\log N
                        \longrightarrow -\log c_*(\boldsymbol\beta).      \tag{2}
\]
No assertion is made about the mass at the critical value itself or inside a shrinking critical window. A corollary below gives the smoothing offset for vanishing \(\varepsilon\) as well. The key is an exponential counting improvement for **all connected supports** having no singleton line, including supports which are not inclusion-minimal. This closes the mesoscopic tail between finite shells and the macroscopic estimate.

## 1. Connected cores and their weights

View a coordinate label on an axis as a vertex of that part, and a grid point as a facet containing one label from each of the \(\ell\) parts. A ridge is an \((\ell-1)\)-element subset of a facet, corresponding to a line along the missing axis. Call a nonempty support a core if every ridge in it is in at least two facets. Connect facets sharing a ridge. Every support of a nonzero line-balanced array is a core, and every connected component is a core. All nonzero entries on a line lie in the same component, so restricting an array to one component preserves the zero line sums. For a fixed connected core of \(m\) facets, its total possible coefficient mass is at most
\[
             \left(2\sum_{j\ge1}a^{j^2}\right)^m\le(3a)^m             \tag{3}
\]
for all sufficiently small \(a\), by ignoring the line equations on the entries.

Every nonempty core in a product of \(k\) axes has at least \(2^k\) facets. Induct on \(k\), partitioning into slices by the label on one axis. At least two slices occur, each a core for the other \(k-1\) axes. At equality there are exactly two minimal slices, with the same support because otherwise there is a singleton line on the slicing axis. This identifies equality precisely as the product of two labels on every axis, called a cube. The restriction of a line-balanced integer array to such a cube has one common nonzero integer magnitude and alternating signs, since on each edge its two entries must be opposite. Its mass over that support is \(2\sum_{j\ge1}a^{s_0j^2}\).

Write \(n=\sum_i n_i\), \(D=\ell-1\), and \(\gamma=\ell/2^D<1\). For any core with \(m\) facets, the link of each used label is a nonempty core in \(D\) axes, hence contains at least \(2^D\) facets. Counting facet–label incidences therefore bounds the number of used labels by \(\gamma m\). For each fixed \(m\) there are \(O_m(n^{\lfloor\gamma m\rfloor})\) such supports. More explicitly,
\[
 \#\{\text{cores of size }m\}
 \le (\lfloor\gamma m\rfloor+1)n^{\lfloor\gamma m\rfloor}(\ell m)^{\ell m}. \tag{4}
\]
Indeed choose the used labels, then choose the \(m\) facets among possible \(\ell\)-tuples of those labels. This part does not require connectedness.

## 2. Enumeration of all connected cores of intermediate size

We adapt the heavy-face exposure technique of [Aronshtam–Linial–Łuczak–Meshulam, §4, Lemma 1](https://arxiv.org/pdf/1010.1400). Their minimal-core argument provides the mechanism, not an assumption on the objects counted here. We use saturation relative to the **entire** prescribed connected target and prove the saving-step bound explicitly for nonminimal supports. The following enumeration in fact works for ordinary simplicial facets on \(n\) vertices as well; the multipartite condition was needed in (4) and for the cube shell.

Fix \(m\), and let \(h=m^{1/D}\), \(b=h/n\). A \((D-1)\)-element subface is heavy if at least \(h\) ridges of the final core contain it. For smaller positive size \(r<D-1\), an \(r\)-element subface is heavy if at least \(h\) heavy \((r+1)\)-element faces contain it. All others are light. A heavy table specifies only the heavy \((D-1)\)-element faces; the lower heavy classes are determined by it. There are at most \(\ell m/2\) ridges, since each facet has \(\ell\) ridges and each used ridge occurs at least twice. Incidence counting gives at most \(D\ell m/(2h)=O_\ell(h^{D-1})\) top heavy faces. Recursing downward gives \(O_\ell(h^r)\) heavy faces of size \(r\), in particular \(O_\ell(h)\) heavy vertices. There are at most
\[
                   \exp\bigl(O_\ell(m^{(D-1)/D}\log n)\bigr)             \tag{5}
\]
possible heavy tables, by taking subsets of size \(O_\ell(h^{D-1})\) in a universe of at most \(n^{D-1}\) subfaces. The thresholds may be nonintegral.

Given a connected target core, start with a facet and expose one new facet at a time. A ridge already seen is saturated precisely when **all of its incident facets in the target** have been exposed. If unexposed facets remain, connectivity guarantees a seen unsaturated ridge. Choose one with lexicographically least profile of heavy-face counts, counting heavy subsets of sizes \(1,2,\ldots,D-1\) in that order, breaking ties by a fixed order independent of the core. Given the chosen ridge \(\sigma\), disclose a new incident facet \(\sigma\cup\{y\}\) (e.g. the first eligible facet of the target). Update saturation bits only for its at most \(\ell\) ridges. The bits are part of the encoding. A ridge seen for the first time cannot be saturated, by the final core condition.

Call the extension a saving step if at least one of the following holds:
- \(y\) is heavy;
- for a light \((D-1)\)-element subset \(\tau\subset\sigma\), the ridge \(\tau\cup\{y\}\) was already seen;
- for a light \(\tau\subset\sigma\) of size between \(1\) and \(D-2\), the face \(\tau\cup\{y\}\) is heavy.

At a saving step, conditional on a valid prefix and heavy table, there are \(O_\ell(h)\) possible \(y\). The first condition uses the heavy-vertex bound. In the second, a light \(\tau\) is in fewer than \(h\) final ridges and therefore fewer than \(h\) already seen ridges. In the third, it is in fewer than \(h\) heavy supersets of the next size. There are only a constant number of subsets of \(\sigma\). We need not count prefixes inconsistent with their proposed heavy table.

There are a positive fraction of saving steps for all sufficiently large \(m\). Call a ridge primary if it contains no heavy subface. At a nonsaving step whose chosen ridge is not primary, let \(r\) be the smallest size at which it contains a heavy subface. Remove one vertex \(u\) of such a subface and replace it by \(y\). The ridge \(\sigma'=(\sigma\setminus\{u\})\cup\{y\}\) has strictly smaller profile: old smaller sizes were all light; each new subface through \(y\) of size at most \(r\) is light by the first and third nonsaving conditions; at least one old heavy subface of size \(r\) has been lost. This \(\sigma'\) could not have been seen and unsaturated because it would have had priority. It could not have been seen and saturated because the new facet of the actual target is incident to it. Thus it is new and unsaturated, and the next chosen ridge has strictly smaller profile than \(\sigma\). There are at most
\[
              M_\ell=\prod_{r=1}^{D-1}\left(\binom{D}{r}+1\right)
\]
profiles, so a consecutive run of nonsaving nonprimary steps has length at most \(M_\ell\).

At a nonsaving primary step, all \(D\) unchosen ridges of the new facet are primary by the first and third conditions, and none has appeared before by the second. The number of unsaturated primary ridges increases by at least \(D-1\), allowing the chosen ridge to become saturated. At a nonsaving nonprimary step it cannot decrease: there were no unsaturated primary ridges at selection by the priority rule. At a saving step it decreases by at most \(\ell\), because only that many ridges are touched. The final number is zero. If \(s\) counts saving steps and \(u\) counts nonsaving primary steps, then \(u\le\ell s/(D-1)\). The run bound gives
\[
                        m-1\le s+u+M_\ell(s+u+1).
\]
This proves \(s\ge\kappa_\ell m\) for all sufficiently large \(m\), with fixed \(\kappa_\ell>0\). No step assumes that a proper subcore is absent. In particular marking a ridge saturated as soon as its prefix degree reaches two would not be valid; the true saturation bits matter.

For sufficiently large \(m\le\delta n^D\), where \(\delta>0\) is sufficiently small, this gives
\[
 \#\{\text{connected cores of size }m\}
 \le n^{\ell}\exp\bigl(O_\ell(m^{(D-1)/D}\log n)\bigr)
                     (C_\ell n)^{m-1}(C_\ell b)^{\kappa_\ell m}.          \tag{6}
\]
The initial facet costs at most \(n^\ell\) choices. For each subsequent step, encode one bit designating saving, the label \(y\) within at most \(n\) choices (or \(C_\ell h\) at a saving step), and at most \(\ell\) saturation bits. The decoder identifies the chosen ridge from the previous facets, their bits and the table, so there is no extra factor for choosing a ridge. Choose \(\delta\) such that \(C_\ell b<1\), allowing us to charge only the guaranteed saving fraction. The code is injective on target supports because it reconstructs the entire facet set. Formula (5) gives the overhead.

## 3. Summing the small, intermediate and large parts

First set \(a_0=c_0/N\) and \(m_0=\lceil(\log n)^{D+1}\rceil\). For intermediate supports \(m_0\le m\le\delta n^D\), multiply (6) by \((3a_0)^m\) from (3). Since \(n/N\) is bounded, take \(\delta\) small enough, depending on \(c_0,\boldsymbol\beta,\ell\), that the per-step constant including \((C_\ell\delta^{1/D})^{\kappa_\ell}\) is \(<1/4\). The table overhead is \(e^{o(m)}\) uniformly in this interval, since \(m^{-1/D}\log n=o(1)\) from \(m\ge m_0\). Thus the total contribution of these connected supports is smaller than every negative power of \(N\), bounded by \(O(n^\ell 2^{-m_0})\) after adjusting constants.

For \(m<m_0\), (4) and (3) bound the mass at each \(m\) by \(n^{-(1-\gamma)m/2}\) for all sufficiently large \(N\), uniformly in this range. The per-facet factor polynomial in \(m\) is only polylogarithmic in \(n\). All \(m\ge M\) in this range are negligible at any specified polynomial order by taking \(M\) a sufficiently large fixed integer. For the remaining finitely many \(m\), there are no supports below \(s_0\), and the supports at \(s_0\) are exactly cubes. For \(m>s_0\), \(m-\lfloor\gamma m\rfloor\ge p+1\): this holds at \(s_0+1\) because \(\gamma s_0=2\ell\) and \(\gamma<1\), and the expression is nondecreasing thereafter. Thus for \(B=2\prod_i\binom{n_i}{2}\), the sum of actual weights of all nonempty connected components with at most \(\delta n^D\) facets is
\[
                  S(a_0)=B a_0^{s_0}+O(N^{-(p+1)}).                     \tag{7}
\]
The multiple-magnitude terms of the minimal cubes are even smaller: their sum over each cube beyond magnitude one is \(O(a_0^{4s_0})\).

Arrays whose components all satisfy the size bound have partition mass at most \(e^{S(a_0)}\). Each such array is a collection of distinct connected supports with assigned coefficients. Ignoring compatibility, taking the product over supports of one plus their nonzero mass, then using \(1+w\le e^w\), proves the bound. Since \(S(a_0)=O(N^{-p})\) and \(p>1\), the upper bound is \(1+B a_0^{s_0}+O(N^{-(p+1)})\). The zero vector and the one-cube magnitude-one arrays give the matching leading lower bound.

Finally any array with a larger component has squared norm more than \(\delta n^D\). Pick fixed \(c_1\in(c_0,c_*(\boldsymbol\beta))\) and \(a_1=c_1/N\). The mass of those arrays is at most
\[
             (a_0/a_1)^{\delta n^D}\Theta(a_1)=e^{-\Omega(N^D)},
\]
since the strictly subcritical macroscopic theorem gives \(\log\Theta(a_1)=o(N^D)\). This proves the additive error \(O(N^{-(p+1)})\) at \(a_0\). Every term beyond the zero vector and shortest shell has squared norm at least \(s_0+1\), an integer. Reducing \(a\) from \(a_0\) bounds the remaining error by the same additive bound times \((a/a_0)^{s_0+1}\). Since \(B a_0^{s_0}\asymp N^{-p}\), this gives the relative estimate (1).

For (2), use \(a=e^{-\pi s^2}\) in the theta of the dual \(F\) of \(\Lambda\). For any \(0<c_-<c_*<c_+\), the mass at \(c_-/N\) tends to one by (1), and at \(c_+/N\) tends to infinity by the positive normalized limit. Monotonicity sandwiches the fixed-\(\varepsilon\) smoothing offset between \(-\log c_+\) and \(-\log c_-\) eventually. Taking \(c_\pm\to c_*\) proves the limit.

## 4. Consequence at decreasing smoothing error

Write \(K=2^{1-\ell}(\prod_i\beta_i)^2\), and let \(0<\varepsilon_N\le C\) be any bounded positive sequence. If \(N^p\varepsilon_N\to z\in(0,\infty]\), then
\[
  \pi\eta_{\varepsilon_N}(\Lambda)^2-\log N
     \longrightarrow
        -\log\min\{c_*(\boldsymbol\beta),(z/K)^{1/s_0}\},                 \tag{8}
\]
where the second entry is \(+\infty\) if \(z=+\infty\). Indeed for each fixed \(c<c_*\), (1) compares \(\Theta(c/N)-1\) to \(Kc^{s_0}N^{-p}\). If the proposed interior threshold is below \(c_*\), choose constants on both sides of it within the subcritical region. Otherwise choose an arbitrary pair on the two sides of \(c_*\); the upper-scale mass diverges and \(\varepsilon_N\) is bounded. This proves (8) by monotonicity, also when \(z=K c_*^{s_0}\), without knowing the mass at the exact critical point.

If \(N^p\varepsilon_N\to0\), the uniform form of (1) gives instead
\[
     \pi\eta_{\varepsilon_N}(\Lambda)^2
       =s_0^{-1}\log\left(\frac{2\prod_i\binom{n_i}{2}}{\varepsilon_N}\right)
                    +O(N^{-1}).                                      \tag{9}
\]
For any fixed subcritical \(a_0=c_0/N\), the target mass \(\varepsilon_N\) is eventually below \(\Theta(a_0)-1\). Its unique theta solution \(a=e^{-\pi\eta_{\varepsilon_N}^2}\) is thus in the uniform range of (1), which gives (9) by taking logarithms. These are smoothing-width statements, not a finite-size critical-window law.

## Scope, dependencies and replay

The [macroscopic theorem at a9fec02d](https://github.com/mxym/math/blob/a9fec02de1313102421cfe51c894f75073057a09/research/euclidean-tensor-geometry/theoretical-cryptography/root-tensor-macroscopic.md) is the fixed source of the two macroscopic estimates. Neither its partial smoothing interval nor its scalar phase optimization is used for the mesoscopic count. The proof here also works at \(\ell=3\) with the [three-factor macroscopic result](https://github.com/mxym/math/blob/9e241e4d3f5a629ea956cc9b64eb83df50fa58cd/research/euclidean-tensor-geometry/theoretical-cryptography/triple-cyclotomic-macroscopic.md), where the [known three-factor cutoff](https://github.com/mxym/math/blob/2d725a6c273b8ab94b81ca1cd4c82a3d52833810/research/euclidean-tensor-geometry/theoretical-cryptography/triple-cyclotomic-smoothing-cutoff.md) already gives higher shell terms. The higher-axis result is the increment. The core-counting technique is due to Aronshtam–Linial–Łuczak–Meshulam in the random-complex context. Here it bounds an annealed weighted sum over **arbitrary assigned arrays**, not just the probability of an inclusion-minimal core. The multipartite link bound and the decomposition into connected cores give the leading term.

For distinct odd prime \(n_i=p_i\), the canonical cyclotomic integer lattice at conductor \(\prod_i p_i\) is \(\sqrt{\prod_i p_i}\,\Lambda\) by the trace-Gram isometry in the macroscopic companion; rescale the smoothing widths accordingly. The results are about lattice theta and smoothing, not inverse inference, concrete sampling parameters or cryptographic schemes.

Run `python3 verify_root_tensor_smoothing_cutoff.py` for finite exact checks of core exposure, decoding, saving potentials and the link/shell properties. The limiting statement follows from the analytical proof.
