# Rare row prefixes and a full left fibre law

An exact leading exponent for the typical size of an observation fibre need not determine the probability of an unusually small fibre. Here a **fixed number of groups** of initial Bernoulli rows, conditioned through their minority-count patterns, gives the entire small-fibre rate for classes with balanced conditional dimension profiles. A finite transport problem makes the conditioning cost match the entropy deficit. The result is about counting abstract finite-alphabet sums, not an algorithm for choosing or decoding actual observations.

## 1. Statement

Use the notation and observation model of the [pinned dimension–entropy profile](UPSTREAM.md). In detail, \(S\subset\mathbb Z^d\) is a fixed finite alphabet; \(L=\operatorname{span}(S-S)\) and \(\mathcal L\) consists of spans of subsets of differences. Let \(U\in\mathcal L\), let \(X\) be a uniform word of fixed \(n\)-type \(p_n\to p\) on \(S\), and let \(A\) be an independent \(m_n\)-by-\(n\) matrix of Bernoulli entries of mean \(\theta_n\). Assume
\[
 \tau_n=\min(\theta_n,1-\theta_n),\qquad
 \frac{\log(n\tau_n)}{\log n}\longrightarrow\gamma\in(0,1],\qquad
       m_n\log(n\tau_n)/n\longrightarrow c>0.
\]
Write \(\lambda=c/2\). The planted fibre \(Z_U(A,X)\) counts words \(y\) of type \(p_n\) with \(Ay=AX\) and \(y_i-X_i\in U\) for every position, including the planted word. Let \(Y_n=n^{-1}\log Z_U\) and
\[
 \Phi=\max_{V\in\mathcal L,\ V\subseteq U}
       \{H_p(X_0\mid\pi_V X_0)-\lambda\dim V\},\qquad
        \pi_V a=a+V .
\]
Here \(X_0\) denotes a one-letter variable of law \(p\).

**Theorem.** The following classes have
\[
 \lim_n\frac1n\log\Pr(Y_n\le x)=x-\Phi
              \quad(0\le x\le\Phi),                                    \tag{1}
\]
where \(x=0\) means the event \(Z_U=1\) exactly. They also have the full speed-\(n\) large-deviation principle with good rate function
\[
 I(y)=\begin{cases}\Phi-y,&0\le y\le\Phi,\\+\infty,&\text{otherwise}.\end{cases}   \tag{2}
\]
Consequently, their log moments at **all** fixed real orders are
\[
 \lim_n\frac1n\log\mathbb E Z_U^\rho
   =\begin{cases}\rho\Phi,&\rho\ge-1,\\-\Phi,&\rho<-1.\end{cases}           \tag{3}
\]

* **One-dimensional ambiguity.** \(\dim U\le1\), with arbitrary \(S,p\), including an arbitrary number of distinct \(U\)-cosets on the alphabet.
* **Independent symmetric blocks.** \(U=L\). In a fixed affine linear embedding of a direct sum, \(S\) is a product of finite block alphabets \(S_1,\ldots,S_J\), and \(p\) is a product law \(p_1\otimes\cdots\otimes p_J\) in these coordinates. For each block, its difference span \(L_j\) has dimension \(d_j>0\), and there is a finite group of affine automorphisms of its affine hull preserving \(S_j\) and \(p_j\), such that the only group-invariant **difference flats** of the block are \(0\) and \(L_j\). Full irreducibility on \(L_j\) suffices, but absence of proper invariant flats is the assumption. A one-dimensional block needs no nontrivial symmetry. In this case
\[
                    \Phi=\sum_{j=1}^J (H(p_j)-\lambda d_j)_+ .          \tag{4}
\]
A variable at a single alphabet point can be omitted as a dimension-zero block. This includes uniform simplices, cubes and cross-polytopes, their independent products in any injective affine embedding giving an integer alphabet, and many invariant nonuniform sources. The empirical types need only converge to the stated \(p\), not themselves factor as product types.

The proof uses from the [pinned moment theorem](UPSTREAM.md) that \(\mathbb E Z_U^{-1}=\exp(-n\Phi+o(n))\), that \(\Pr(Y_n\ge\Phi+\epsilon)\) is superexponentially small at speed \(n\) for every \(\epsilon>0\), and the moment rate for \(\rho\ge-1\). These apply directly at the stated minority-count scale. The inverse moment gives the upper bound in (1) by Markov. The new part is the matching lower bound, including exact singleton fibres.

## 2. An entropy exposure criterion for a fixed rare prefix

Complement the entire matrix if \(\theta_n>1/2\): because all competitors have the same type, their total letter sum is the same, so the fibre constraints are unchanged. Thus the entries used below are independent Bernoulli of mean \(\tau_n\).

Fix a positive integer \(s\) of groups, a fixed \(T\ge1\), and a fixed integer cutoff \(M\). In each group take \(K_n=\lceil T/\tau_n\rceil\) initial rows, and let \(B=(B_1,\ldots,B_s)\) be their group counts at one position. Since \(n\tau_n=n^{\gamma+o(1)}\),
\[
 sK_n=O_{s,T}(1/\tau_n)=o(m_n).
\]
The count components are independent \(\operatorname{Bin}(K_n,\tau_n)\). Their means are between \(T\) and \(T+1\), and their maximum atoms are at most \(C_0/\sqrt T\) for an absolute constant \(C_0\), by the binomial Fourier bound at variance at least \(T/2\). Put \(\beta_n=\Pr(B_1\le M)\) and denote the one-group conditional law by \(Q_{0,n}=\mathcal L(B_1\mid B_1\le M)\). By Markov, for any prescribed \(\epsilon_0>0\) one may fix \(M\) sufficiently large that \(\beta_n\ge1/2\) and \(-s\log\beta_n\le\epsilon_0\) for all \(n\). The maximal atom of \(Q_{0,n}\) is then at most \(2C_0/\sqrt T\). From any subsequence take a further subsequence on which the probability vectors \(Q_{0,n}\) converge on \(\{0,\ldots,M\}\) to \(Q_0\). We use \(\mathcal B=\operatorname{supp}(Q_0)^s\) with \(Q=Q_0^{\otimes s}\) on this subsequence. In particular all its pattern probabilities have positive limits, regardless of which counts are possible at individual \(n\).

Write \(C=\pi_U X_0\). Consider a coupling \(r\) of \(X_0\) and \(B\) on the limiting finite count alphabet such that \(r_{X_0}=p\) and \(r_{B,C}=Q\otimes p_C\). Its exposure cost with respect to this truncated product law is
\[
           J(r)=D(r\|p\otimes Q)=H_p(X_0\mid C)-H_r(X_0\mid B,C).       \tag{5}
\]
Suppose further that \(r\) maximizes \(H(X_0\mid B,C)\) among tables with its fixed \(X_0\)-marginal, its fixed \((B,C)\)-marginal, and all its \(s\) group moments \(\mathbb E[B_i X_0]\in\mathbb R^d\). Any competitor agreeing on the true initial row observations also agrees on the group moments, since they are sums of those rows. Define its residual profile
\[
 h_r(V)=H_r(X_0\mid B,\pi_V X_0),\qquad
 \Psi(r)=\max_{V\in\mathcal L,\ V\subseteq U}\{h_r(V)-\lambda\dim V\}.    \tag{6}
\]

**Exposure criterion.** On an event involving only the initial groups and the planted word, of probability at least \(\exp[-n(J(r)+\epsilon_0)+o(n)]\) along the chosen subsequence, with probability tending to one over the remaining rows one has \(Y_n\le\Psi(r)+\delta\) for any fixed \(\delta>0\). If \(h_r(V)<\lambda\dim V\) for every nonzero \(V\subseteq U\) in the lattice, then \(Z_U=1\) with probability tending to one conditional on the exposure. The estimates are uniform over the planted word and all arrangements of actual initial rows realizing the specified empirical count coupling.

Fix the planted word of type \(p_n\). For each letter, round the conditional pattern frequencies of \(r\) on \(\mathcal B\) to integer counts summing to the exact number of occurrences of the letter, so that the joint empirical table \(r_n\to r\); if \(p(a)=0\), use any available member of \(\mathcal B\) for its \(o(n)\) occurrences. Conditional on every count being at most \(M\), the patterns at positions are independent with law \(Q_n=Q_{0,n}^{\otimes s}\). The multinomial probability for this prescribed table is \(\exp[-n D(r_n\|p_n\otimes Q_n)+O(\log(n+1))]\), multiplied in the unconditional measure by \(\beta_n^{sn}\). In the divergence only the fixed positive-limit patterns are used; using the expression \(-H_{r_n}(B\mid X_0)-\sum_b r_{n,B}(b)\log Q_n(b)\) shows convergence to \(J(r)\). This proves the event probability and leaves the remaining rows independent of the entire exposure. The actual rows inside each group need not be iid under this conditioning; only their exact moment sums and the unconditioned law of the later rows enter the proof.

Fix any actual pattern word satisfying that joint type. For any candidate \(y\) with the correct type, \(U\)-quotient word and prefix row outputs, the empirical pair \((Y,B)\) has the same \(Y\)-marginal and \((B,\pi_U Y)\)-marginal as the planted table and the same integer group moments. Every accumulation point of these pair tables, as \(n\to\infty\), satisfies the constraints in the definition of \(r\) and therefore has \(H(Y\mid B,\pi_U Y)\le H_r(X_0\mid B,C)\). Compactness gives this upper bound with \(o(1)\), uniformly over candidates and arrangements; exact membership of a real optimizer at every finite \(n\) is not needed.

For each pair \((x,y)\) choose \(V\) to be the span of the nonzero differences \(y_i-x_i\) that occur at least \(b_n=\max(1,\lfloor n/\log^2 n\rfloor)\) times. There are \(o(n)\) positions with difference outside \(V\). Thus the joint marginals \((B,\pi_V Y)\) and \((B,\pi_V X_0)\) are \(o(1)\) apart in total variation. Since \(\pi_U\) is a function of \(\pi_V\), the chain rule gives
\[
              H(Y\mid B,\pi_V Y)\le h_r(V)+o(1).
\]
Indeed subtract \(H(\pi_V Y\mid B,\pi_U Y)\), asymptotically fixed by \(r\), from \(H(Y\mid B,\pi_U Y)\). Supplying the exceptional disagreement flag and, at its exceptional positions, the quotient label itself, now gives \(H(Y\mid X_0,B)\le H(Y\mid B,\pi_V Y)+o(1)\). Count candidate joint empirical tables conditional on the two fixed words \(x,B\) by multinomials; at most polynomially many tables are possible, so the number of such candidates of a given \(V\) is at most \(\exp(n[h_r(V)+o(1)])\). No independence of the observations conditional on fixed quotient words is used.

On any remaining row, each selected independent frequent difference has \(b_n\) disjoint occurrences and its count is an independent binomial. As in the original typical law, a rank-\(\dim V\) collision over the remaining \(m_n-sK_n\) rows has probability at most \(\exp[-n\lambda\dim V+o(n)]\). This yields the first conclusion by Markov and the finite number of flats, including \(V=0\) with a trivial collision bound. For exact uniqueness under all strict inequalities, the nonzero frequent spans give total collision probability \(o(1)\). For \(V=0\), a competitor with \(j>0\) changes has a direction repeated at least \(j/|(S-S)\setminus\{0\}|\) times if the difference set is nonempty. Exposing all other entries bounds a row's collision atom by \(1-a\min(1,j\tau_n)\) for a constant \(a>0\) depending only on \(S\). For \(k\tau_n\le1\) in \(k\) retained trials this follows by separately bounding the probabilities of zero and one from below by a constant times \(k\tau_n\); for \(k\tau_n>1\) keep \(\lceil(2\tau_n)^{-1}\rceil\) trials and expose the others. This is the sparse-difference estimate of the pinned first theorem. When \(j\tau_n\le1\), sum the resulting survival bound over at most \((en|S|)^j\) such candidates; the geometric sum tends to zero because \((m_n-sK_n)\tau_n/\log n\to\infty\). When \(j\tau_n>1\), multiply the survival factor \(\exp[-\Omega(n/\log n)]\) by the total cardinality \(\exp(o(n/\log n))\) of competitors with \(V=0\), using the \(O(n/\log^2 n)\) support bound and the usual subset count. This proves the criterion.

## 3. Finite transport makes entropy tunable

Here are two ways to build the maximizing couplings required in Section 2. We give the finite transport argument to make clear that the truncated limiting patterns retain their full count-product law, and that the maximum-entropy constraint is not an arbitrary distributional assumption.

Let \(\mathcal C\) be the compact transport polytope of couplings with specified marginals; it may specify \(Q\) independently in each given coarse quotient class. Suppose a linear scalar score \(W(r)\) is a fixed real linear combination of the group moments. For \(t\ge0\), maximize entropy plus \(tW(r)\) on \(\mathcal C\), using the conditional entropy appropriate to those fixed marginals. The maximizer \(r_t\) is unique by strict concavity of the entropy of the joint table and continuity; the subtracted conditioning entropy is fixed. It varies continuously at finite \(t\) by compactness and uniqueness. At \(t=0\) it is independence, or conditional independence within each coarse class. As \(t\to\infty\), every limiting coupling maximizes \(W\) (compare with a fixed \(W\)-maximizer and use bounded entropy). For each finite \(t\), the optimizer maximizes conditional entropy among couplings with the same marginals and the same group moments as \(r_t\), as these constraints fix \(W\). Thus it is an admissible exposure optimizer. No computation of the couplings at growing \(n\) is claimed.

A useful entropy bound at any linear transport maximum is the following. Write its score as \(\mathbb E w(B)(X_0)\) for a family of linear functionals \(w(b)\), and optimize with the given positive supported marginals (discard zero masses). Finite linear programming duality gives constants \(a_x,b_\beta\) with \(a_x+b_\beta\ge w(\beta)(x)\), and equality for every \((x,\beta)\) in the support of any maximizing coupling, for any one fixed optimal dual solution. Consequently if a pattern \(\beta\) is split between different symbols \(x,x'\), then
\[
                   w(\beta)(x-x')=a_x-a_{x'} .
\]
If the \(Q\)-probability of any specified value of \(w(B)(x-x')\) is at most \(\varepsilon_T\), then, for each chosen dual, the total \(Q\)-mass of potentially split patterns is at most \(\binom{|S|}{2}\varepsilon_T\). It follows that every linear-score maximizer has conditional symbol entropy at most \(\binom{|S|}{2}\varepsilon_T\log |S|\). This argument can be applied separately within quotient classes when their \((B,C)\)-marginal is fixed, with the same estimate after averaging. For a fixed pattern set, compactness and continuity show that the limsup of the optimized conditional entropy as \(t\to\infty\) is at most this bound: take a convergent subsequence realizing that limsup and then use linear-score optimality of its limit. No quantitative transport convergence rate is required.

**Rank one with a quotient.** When \(\dim U=1\), choose any linear functional \(v\) nonzero on \(U\); it separates distinct letters within each \(U\)-coset. Use one group and \(w(B)=B_1v\). Every value of \(w(B)(x-x')\) for a within-class pair corresponds to at most one count. Hence the bound \(\varepsilon_T\le2C_0/\sqrt T\) tends to zero uniformly in the limiting count law. Fix the product marginal \(Q\) separately inside each quotient class and maximize conditional entropy plus the transport score; the global score decomposes over classes, so every limiting \(W\)-maximum restricts to a transport maximum in each positive-mass class. Between \(t=0\) and large finite \(t\), \(H_{r_t}(X_0\mid B,C)\) can hit any prescribed positive value below \(H_p(X_0\mid C)\) by first choosing \(T\) large enough and then using continuity. The exposure criterion applies with no assumption on the conditional laws of \(X_0\) among classes.

**Symmetric block.** Work in the affine hull of one block, translating to a group-fixed origin, which exists by averaging any point over the finite affine group. Such a translation changes the row scores only by constants fixed by the pattern marginal. Let \(G\) be the block's finite group, choose a linear functional \(v\) nonzero on every nonzero difference of supported symbols, and take a group of initial rows for each \(g\in G\). Use
\[
               w(B)=\sum_{g\in G} B_g\,(g\cdot v),
            \qquad (g\cdot v)(a)=v(g^{-1}a).
\]
The score is invariant under simultaneous action on letters and permutation of the count groups by left translation. The fixed source and product count marginals are invariant, so uniqueness of the entropy-plus-score optimizer makes its joint table invariant. For each pair of supported symbols, condition on every count except the one with \(g\) the identity. There is at most one value of that count for any given value of \(w(B)(x-x')\), exactly as in the rank-one argument. Thus the same \(\varepsilon_T\) bound makes the conditional entropy of the transport maximum arbitrarily small, regardless of the dual constants and without a transitive action on the symbols. The same continuity argument tunes the residual total entropy from \(H(p)\) to any smaller prescribed positive value.

## 4. Symmetry balances all difference-flat costs at once

We record explicitly why lowering a total conditional entropy suffices on these blocks. On the block's finite difference-flat lattice, \(V\land W\) is the span of the alphabet differences in \(V\cap W\), and \(V\lor W=V+W\). For any distribution \(q\) on the block, \(h_q(V)=H_q(X_0\mid\pi_V X_0)\) is supermodular. Indeed the joint \(V,W\) quotient labels are the meet label on the alphabet, while the join label is a deterministic function of either. Thus \(H(\pi_V X_0)+H(\pi_W X_0)\ge H(\pi_{V\land W}X_0)+H(\pi_{V\lor W}X_0)\), giving supermodularity after subtraction. Dimension is submodular since the meet is contained in the real subspace intersection. These facts are unaffected by averaging \(h_q(V)\) over an auxiliary variable \(B\). Thus for any \(s\ge0\), the optimizer family for \(h(V)-s\dim V\) is closed under joins and has a unique greatest member.

For a group-invariant joint table, \(h(V)=H(X_0\mid B,\pi_V X_0)\) is group invariant (the simultaneous permutation of the pattern word identifies the conditional entropies). Its greatest optimizer is therefore a group-invariant difference flat, hence either \(0\) or the full difference span \(L\). Apply this at \(s=h(L)/\dim L\), when both these flats have value zero. No other flat can have positive value, so
\[
                    h(V)\le \frac{h(L)}{\dim L}\,\dim V                 \tag{7}
\]
for all \(V\). The same proof applies without any \(B\) to the original invariant source. It also applies in dimension one, with an arbitrary source, wherever there are only two flats.

Now take the independent product of blocks in the theorem. Assign the disjoint groups for each block \(j\) to a count vector \(B_j\), and take the product of the resulting couplings \(r_j(X_j,B_j)\). The full \(B\)-marginal is the product of the limiting truncated count laws. Given all group moments and full source and pattern marginals, every comparison coupling has the same moment combination for the linear transport score of each block \(j\): projections onto the component coordinates are available as linear maps of the ambient letters, with any affine constants fixed by the pattern margin. Its component marginal \((X_j,B_j)\) is therefore admissible for that block's entropy maximization. Use
\[
 H(X_1,\ldots,X_J\mid B_1,\ldots,B_J)\le\sum_j H(X_j\mid B_j),
\]
with equality at the product coupling, to see that the product is an exposure optimizer of the kind in Section 2. Its cost is \(\sum_j[H(p_j)-H_{r_j}(X_j\mid B_j)]\).

For a possibly mixed flat \(V\), take sequential projections of \(V\) onto its first \(j\) component coordinates and their kernels \(V_j\) in the last component. Then \(\sum_j\dim V_j=\dim V\). Given \(\pi_V X_0\) and the earlier component letters, the next letter is determined modulo \(V_j\), since two possible full vectors differ by \(V\) and agree on the earlier coordinates. The chain rule, dropping excess conditioning, gives
\[
 H(X_0\mid B,\pi_V X_0)\le\sum_j H(X_j\mid B_j,\pi_{V_j}X_j)
        \le\sum_j \frac{H_{r_j}(X_j\mid B_j)}{d_j}\dim V_j.              \tag{8}
\]
In the last inequality replace \(V_j\) by the span of its contained block alphabet differences, preserving the quotient partition on that alphabet and only decreasing the dimension, before invoking (7). Consequently
\[
              \Psi(r)=\sum_j (H_{r_j}(X_j\mid B_j)-\lambda d_j)_+ .      \tag{9}
\]
The upper bound is (8) and \(\dim V_j\le d_j\); equality is attained by the direct sum of the blocks with positive deficit. That direct sum belongs to the full difference lattice: vary one source block while holding the others fixed to realize its generating differences. The same argument without an exposure gives (4). If each block residual entropy is strictly below its block cap \(\lambda d_j\), (8) is strict after subtracting \(\lambda\dim V\) for every nonzero \(V\). This is what is needed at the singleton endpoint, not merely \(\Psi=0\).

## 5. Exact rates from tunable exposures

In rank one write \(H_0=H_p(X_0\mid C)\) and the single cap \(b=\lambda>0\). For product blocks write \(H_j=H(p_j)\) and \(b_j=\lambda d_j>0\). In both cases \(\Phi\) is the sum of positive deficits \((H_j-b_j)_+\), where the rank-one case has just one term with coarse conditioning. In either case each initially positive entropy can be kept unchanged (take the independent coupling) or lowered to any prescribed smaller **positive** entropy by a fixed exposure. Zero entropies need not change. For a product use disjoint initial count groups; the number of groups is fixed independent of \(n\), and the total number of rows used is \(o(m_n)\). For any target residual levels chosen here, first fix \(T\) large enough for the required entropy values and then fix \(M\) so the truncation loss is at most an arbitrary \(\epsilon_0\). From any subsequence extract a further one with the needed count-law limit. Since the anti-atom bounds and costs are uniform over these limits, the resulting lower rates hold for the entire original sequence.

If \(0<x\le\Phi\), choose a target \(v\in[0,x)\) arbitrarily near \(x\) from below. Suppress total deficit \(\Phi-v\) by lowering only entropies above their caps, never below their positive caps. The resulting residual profile is exactly \(v\) by (9) or its rank-one form. Its entropy cost is \(\Phi-v\); choose \(\delta<x-v\) in Section 2 to get the lower probability rate of \(\{Y_n\le x\}\) at least \(-(\Phi-v+\epsilon_0)\), and let \(\epsilon_0\downarrow0\), \(v\uparrow x\). At \(x=0\), first suppress the full deficit, then lower any entropy equal to its positive cap by a further arbitrarily small amount. This gives a strictly negative objective for each nonzero relevant flat, at total cost at most \(\Phi+\epsilon+\epsilon_0\) for arbitrarily small \(\epsilon,\epsilon_0>0\), and yields exact singleton fibres conditional on the exposure. The argument also covers \(\Phi=0\), with no initial deficit to suppress. If all caps were already strict the independent coupling suffices. The case \(U=0\) is immediate. The upper bound from the inverse moment completes (1).

For levels below zero the probability is zero, and upper deviations strictly beyond \(\Phi\) are superexponential from the pinned moment theorem. If \(0\le a<b\le\Phi\), then the event \(a<Y_n\le b\) has rate \(b-\Phi\) by subtracting the two distribution values in (1), whose exponential rates differ. Together with \(Y_n=0\) at rate \(-\Phi\), typical convergence to \(\Phi\), and the upper-tail bound, this gives the open and closed bounds of (2): for an open set choose a point and smaller intervals inside it; for a closed set disjoint from \(\Phi\), its part in \([0,\Phi]\) is bounded above by its largest such point and its part to the right of \(\Phi\) is positively separated. If \(\Phi=0\) the moment bounds and nonnegativity give the degenerate rate directly. For \(\rho<-1\) the lower moment rate is at least \(-\Phi\) by restricting to \(Z_U=1\), while \(Z_U^\rho\le Z_U^{-1}\) gives the upper rate. For the remaining orders the pinned theorem already gives (3).

## 6. Scope

The exposure is a rare event in a random matrix, not a proposal to find or impose such rows efficiently. The entropy symmetry assumption ensures all nonzero quotient ambiguities cross their critical dimension budgets at the same residual density within a block; a mere global entropy decrease is not used as a substitute for that check. The initial counts, not individual bits, are the finite-transport patterns, so the theorem allows vanishing or oscillating entry probabilities under the stated polynomial minority-scale condition. It needs \(c>0\) and does not assert the conclusion for arbitrary alphabets without the stated structure, for a subpolynomial number of minority bits per row, for a random unrevealed type, for adaptive observations, or for any actual system.
