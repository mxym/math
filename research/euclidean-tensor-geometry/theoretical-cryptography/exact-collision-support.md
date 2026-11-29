# Exact collision-only seed support via weighted subspace partitions

One can ask a weaker question than reproducing every output distribution of a uniform matrix: match only the probability of zero output at every nonzero input. These questions have sharply different optimal supports. For field-linear maps this note turns the latter into exact positive partitions of the dual projective points, and solves several full parameter ranges.

## 1. Statement

Fix a prime power \(q\) and \(n,k\ge1\). Let \(S_q(n,k)\) be the minimum number of distinct linear maps \(A:\mathbb F_q^n\to\mathbb F_q^k\) with positive mass in an ensemble satisfying
$$
\Pr[Av=0]=q^{-k}\qquad \text{for every }v\ne0.
\tag{1}
$$
Masses may be nonuniform, and maps need not be surjective. As the condition depends only on kernels, an optimum can choose a single map per kernel. Put \(p=q^{-k}\) and \(L=(q^n-1)/(q^k-1)\).

**Theorem.**
* If \(k\ge n\), then \(S_q(n,k)=2\), and the minimum seed entropy in nats is the binary entropy of \(p\).
* If \(k<n\le2k\), then \(S_q(n,k)=q^k+2\).
* If \(k<n\) and \(k\mid n\), then \(S_q(n,k)=L+1\). The minimum Shannon entropy is the entropy of \(L\) copies of \((q^k-1)/q^n\) and one copy of \(q^{-n}\). The entropy-minimizing kernel laws are exactly those from \(k\)-spreads in the dual, with these weights and the lone \(q^{-n}\) atom at the zero map.
* For \(q=2,k=2\) and every odd \(n\ge3\), \(S_2(n,2)=(2^n+10)/3\). Together with the previous cases this gives the full binary two-output support formula.
* For other \(k<n\) one always has \(S_q(n,k)\ge\max\{q^k+2,\lceil L\rceil\}\). When \(n=ak+r\), \(a\ge1,\ 1\le r<k\), an explicit upper bound is
$$
 S_q(n,k)\le\sum_{j=1}^{a-1} q^{\,n-jk}+q^k+2.
\tag{2}
$$
In particular the general nondivisible bounds are relatively sharp when \(n-2k\) grows.

The different ranges can overlap and their formulas agree. Only support, not minimum Shannon entropy, is determined in the second and fourth items as stated. This is not the stronger full-output-law condition considered in the [mixed-length exact-seed theorem](chain-module-exact-seed.md), nor the usual requirement of a collision **upper bound** with no equality. The weighted optimum need not be an optimum among uniform lists or under a fixed fair-bit sampling convention.

## 2. Primal lower bound and the short-rectangle construction

If \(k\ge n\), choose the zero map with probability \(p\) and a fixed injection with probability \(1-p\). For any specified nonzero input, the exact collision event already gives a binary variable of entropy \(-p\log p-(1-p)\log(1-p)\), a lower bound on the map entropy and requiring at least two outcomes. This shows optimality.

Suppose \(k<n\). Every kernel contains some nonzero vector, so its weight is at most \(p\). Thus there are at least \(q^k\) positive-mass kernels. If there are \(q^k\), all weights are \(p\), and the kernels partition the nonzero vectors. If their dimensions are \(d_i\ge1\), the count would give \(\sum_i q^{d_i}=q^n+q^k-1\), impossible modulo \(q\).

There cannot be \(q^k+1\) distinct kernels either. Write their weights as \(p(1-\delta_i)\), \(0\le\delta_i<1\), so \(\sum_i\delta_i=1\) and at least two defects are positive. A nonzero vector covered by \(\ell\) kernels has sum of their defects \(\ell-1\), by (1). Thus it is covered by at most two kernels; if it belongs to a deficient kernel it must have two, containing **all** the positive defects. Consequently there are exactly two deficient kernels and every nonzero vector of either lies in the other. They coincide, contradicting that the kernel supports are distinct. This proves the lower bound \(q^k+2\).

For \(n=k+d\), \(1\le d\le k\), identify the last \(k\) coordinates with \(\mathbb F_{q^k}\) and the first \(d\) with a fixed \(d\)-dimensional subspace of it. The graphs \(x\mapsto a x\), \(a\in\mathbb F_{q^k}\), have dimension \(d\), are pairwise disjoint off zero, and cover every vector whose first coordinate is nonzero. The vertical \(k\)-space covers the remaining nonzero vectors. These are \(q^k+1\) allowable kernels (each has codimension \(\le k\)); assign each probability \(p-p^2\), and assign the zero map probability \(p^2\). Each nonzero input has one graph-or-vertical contribution and the zero-map contribution, exactly \(p\). The masses sum to one. This attains the bound.

## 3. Exact positive partition in the dual

Let \(a_K\) be the mass of a kernel \(K\) and let \(U=K^\perp\) in the dual \(V^*=(\mathbb F_q^n)^*\). Character orthogonality, using any nontrivial additive character of \(\mathbb F_q\), gives the unnormalized Fourier transform of the indicator of \(K\) as \(q^{\dim K}\mathbf1_{K^\perp}\). The nonzero Fourier coefficients of \(p+(1-p)\mathbf1_{\{0\}}\) are all \(1-p\). Therefore, for each nonzero \(U\) define
$$
 b_U=\frac{a_{U^\perp}q^{n-\dim U}}{1-p}.
$$
Then (1) is equivalent to a positive weighted partition
$$
 0<b_U\le1,\quad 1\le\dim U\le k,\qquad
 \sum_{U\ni u}b_U=1\quad (u\ne0),
\tag{3}
$$
together with a nonnegative mass \(a_{\rm zero}\) at the zero map after converting the weights back. To see the converse, the nonzero Fourier coefficients agree by (3), so the two functions differ by a constant; both equal one at \(v=0\) once the weights sum to one.

Write \(B=\sum_U b_U\). Summing (3) over nonzero \(u\) gives \(\sum_U b_U(q^{\dim U}-1)=q^n-1\), so
$$
 B\ge L,\qquad
 a_{\rm zero}=p+(1-p)q^{-n}(1-B)\le q^{-n}.
\tag{4}
$$
There must be at least \(\lceil L\rceil\) nonzero subspaces in (3). Also each of their kernel atoms has mass at most \(\alpha=(q^k-1)/q^n\), since \(\dim U\le k\) and \(b_U\le1\); the remaining atom is bounded by \(\beta=q^{-n}\le\alpha\).

When \(k\mid n\), realize a \(k\)-spread in \(V^*\) by taking the one-dimensional subspaces over \(\mathbb F_{q^k}\), viewing the resulting space over \(\mathbb F_q\). They partition all nonzero points, so each can take \(b_U=1\). This gives \(L\) kernel atoms of weight \(\alpha\) and one zero atom of weight \(\beta\). Any ensemble has all its aggregated kernel masses \(\le\alpha\), and \(L\alpha=1-\beta<1\), so it needs at least \(L+1\) atoms. Further, this spread probability vector majorizes every possible kernel law: its first \(L\) entries saturate the common atom cap, and its first \(L+1\) entries sum to one. Strict concavity of entropy gives the minimum and the equality condition that the multiset of masses is this one. If \(\alpha>\beta\), each of the \(L\) masses \(\alpha\) must correspond to a \(k\)-space of weight \(b_U=1\). These spaces are disjoint at nonzero points and fill the dual, leaving only the zero map. If \(\alpha=\beta\), then \(q^k=2\) and there are only \(L\) possible nonzero \(U\), all lines; the equality support must use all of them and the zero map. Entropy of a map ensemble is at least that of its kernel law, with equality iff the map is determined by its kernel, which can be arranged by picking one map per kernel.

For \(n=ak+r\), \(1\le r<k\), repeatedly partition the points outside a chosen complementary subspace into \(k\)-spaces. Specifically in dimension \(m\ge2k\), split off a \(k\)-space \(X\) and identify the remaining \(m-k\) coordinates with \(\mathbb F_{q^{m-k}}\). Embed \(X\) linearly in that field, and use the \(q^{m-k}\) disjoint graphs \(x\mapsto a x\), \(a\in\mathbb F_{q^{m-k}}\), exactly as in §2. They cover the nonzero points outside the remaining subspace, with weight one. Iterate until the residual dimension is \(k+r\); this gives \(\sum_{j=1}^{a-1}q^{n-jk}\) saturated \(k\)-spaces.

On the residual subspace use the dual of §2's short-rectangle construction. It gives \(q^k\) dual \(k\)-spaces each of weight \(q^{r-k}\), and one \(r\)-space of weight one. Its sum of weights is \(q^r+1\). The global \(B\) exceeds \(L\) by \(1-(q^r-1)/(q^k-1)\), and substitution in (4) gives \(a_{\rm zero}=q^{r-k-n}>0\). The support is exactly the right side of (2), proving the upper bound. If \(n-2k\) grows, the possible excess \(q^k+2\) over the graph-block terms is \(O(q^{-(n-2k)})\) relative to the lower bound.

## 4. Exact binary two-output case in every odd dimension

Let \(q=2,k=2,n\ge3\) odd. A dual 2-space contains three nonzero points summing to zero, and a dual 1-space is a singleton. Put \(N=2^n-1=3M+4\), so \(M=(2^n-5)/3\). Let \(W_1\) be the total weight on singleton blocks in (3). Then \(N=3B-2W_1\), and (4) with \(p=1/4\) gives \(W_1\le2\), with equality exactly when \(a_{\rm zero}=0\).

Call a block saturated if its weight is one. Such a block shares no nonzero point with any other block. Suppose there were at most \(M+4\) kernel atoms. Let \(S\) be the number of saturated triples and \(L_1\) the number of saturated singletons. Then \(S\le M\): \(M+1\) disjoint triples would leave just one nonzero point, contrary to the fact that the sum of all nonzero vectors, and the sum of each removed triple, is zero. Larger \(S\) cannot fit. Write \(s=M-S\ge0\), \(g=\mathbf1_{\{a_{\rm zero}>0\}}\), and let \(u,t\) be the numbers of unsaturated singletons and triples. Every residual point is covered by at least two unsaturated blocks. There are \(3s+4-L_1\) such points, and from the support budget \(t+u\le s+4-L_1-g\). Hence
$$
 2(3s+4-L_1)\le 3t+u
       \le 3(s+4-L_1-g)-2u,
 \qquad
 3s+L_1+3g+2u\le4.
\tag{5}
$$

If \(g=1\), (5) forces \(s=u=0\) and \(L_1=0\) or \(1\). For \(L_1=0\) the four residual points sum to zero; they cannot contain a triple, because its fourth point would have to be zero. For \(L_1=1\) the three residual points sum to the removed nonzero singleton, so again they are not a triple. Neither case can be covered by the available blocks.

If \(g=0\), the singleton weight is \(W_1=2\). When \(L_1=0\) this requires at least three unsaturated singletons since each weighs less than one; when \(L_1=1\) it requires at least two. Both contradict (5). When \(L_1=2\) there are no other singletons and (5) gives \(s=0\). The two residual points cannot contain a triple. This exhausts the alternatives and proves \(S_2(n,2)\ge M+5\).

In (2) with \(q=2,k=2,r=1\), the graph blocks contribute \((2^n-8)/3=M-1\), and the residual construction plus zero map contributes six. Thus \(S_2(n,2)=M+5=(2^n+10)/3\). The binary lower bound is a small residual geometry argument, not a numerical enumeration over increasing \(n\).

## 5. Attribution, reproduction, and limits

The identification of linear hash ensembles with kernel-code ensembles is standard; see [Tsurumaru–Hayashi, *Dual Universality of Hash Functions and Its Applications to Quantum Cryptography*](https://arxiv.org/abs/1101.0064) and its treatment of duality. Their almost-universality setting is an inequality and includes other rank conventions, different from this exact weighted support optimization. Spreads and field-multiplication graph partitions are standard finite geometry. The distinctions here are the positive weighted dual partition for (1), the two-defect support obstruction, the entropy equality condition in the spread range, and the exact binary two-output residual analysis. We do not assert optimality for general nondivisible \(n>2k\).

Run `python3 verify_exact_collision_support.py` for exact finite-field graph and spread constructions, dual partitions, and original weighted collision checks in small binary cases. The verifier uses no implementation, secret, or concrete cryptographic parameter. Exact zero-collision identities alone suffice for the centered second-moment argument for a scalar finite-field source; they do not in general imply the full character identities across multiple module quotients.
