# An exchangeable width clock for random products over finite chain rings

For a chain of supplied rectangular dimensions, consider the images of successive independent uniform linear maps over a finite chain ring. Two reductions are available. First, at a finite number of steps the full image-module type depends only on the multiset of output widths, even though the intermediate images and path do not. Second, when every output width grows, the entire fixed-depth Smith filtration near extinction has a universal, nonstationary limit. The correct elapsed time is the sum of the inverse residue-field sizes raised to the output widths.

These are forward laws of fully specified uniform ensembles. They do not treat nonuniform error models, secret inputs, a search problem, or a concrete cryptographic system.

## 1. Statements

Let \(R\) be a finite commutative chain ring with maximal ideal \((\varpi)\), nilpotence length \(e\ge1\), and residue field of size \(q\ge2\). For \(e=1\), \(\varpi=0\) works. A finite \(R\)-module \(H\) has elementary lengths \(a_1\ge\cdots\ge a_r\ge1\) with
\[
 H\cong\bigoplus_{i=1}^{r} R/(\varpi^{a_i}),\qquad
 s_j(H)=\#\{i:a_i\ge j\},\quad 1\le j\le e .
\]
Thus \(\mathbf s(H)=(s_1,\ldots,s_e)\) is its Smith type and \(|H|=q^{\ell(H)}\), where \(\ell(H)=\sum_j s_j\). The empty type is zero. Consider an initial given submodule \(H_0\subset R^{m_0}\) and
\[
 H_i=A_i H_{i-1}\subset R^{m_i},\qquad
 A_i\in R^{m_i\times m_{i-1}}
\]
with independent uniform entries, independent across \(i\). The free initial case takes \(H_0=R^{m_0}\).

**Theorem A (exact width exchangeability).** The transition of \(\mathbf s(H_i)\) is a Markov kernel \(T_{m_i}\) depending only on the current type, output width \(m_i\), \(q\), and \(e\). Its explicit formula is in (1) below. All the \(T_m\) commute. In particular the final **type**, not the intermediate path, has exactly the same law under any permutation of the output widths. The conclusion holds even with widths smaller than the initial rank or very different from one another, with no asymptotic regime.

**Theorem B (vanishing clock mesh and extinction).** Fix \(q,e\) and let the initial types vary so that \(s_e(H_0)\to\infty\). In each row of a triangular array take any deterministic positive widths \(m_i\), with \(\min_i m_i\to\infty\). No bound relates their minimum to the initial rank. Give step \(i\) clock length \(q^{-m_i}\). If the accumulated clock at a terminal observation tends to \(t\in(0,\infty)\), its type law converges in total variation to the law at \(t\) of a continuous-time process entering from infinite free rank. In fact one has joint convergence of types at every finite list of positive clock times, extending the chain piecewise-constantly between matrix steps whenever those times are covered. In this process the only jumps at a finite state \(\mathbf s\) are
\[
 \mathbf s\longrightarrow\mathbf s-\mathbf e_j
 \quad\hbox{at rate}\quad \frac{q^{s_j}-q^{s_{j+1}}}{q-1},
 \qquad j=1,\ldots,e,\quad s_{e+1}=0,                       \tag{A}
\]
where \(\mathbf e_j\) is the unit vector in position \(j\). Its one-time laws are the increasing-start limits of the same continuous chain begun at \((b,\ldots,b)\), \(b\to\infty\). These laws are finite at every positive time, continuous in time there, and form a consistent entrance law. This is a limit of the whole fixed-\(e\) type, not just the rank modulo the maximal ideal.

In particular the probability that the product annihilates the entire initial submodule has a nontrivial limiting profile \(\Pr[\mathbf s(t)=0]\) at every \(t>0\), going from \(0\) to \(1\) as \(t\) increases from zero to infinity. For \(e=1\), the limiting extinction time is the sum of independent exponentials of rates \((q^r-1)/(q-1)\), \(r=1,2,\ldots\). This profile includes, for equal width \(n\), chains with order \(q^n\) factors, when the remaining rank itself is finite.

## 2. A restricted map is uniform

A homomorphism from any submodule \(H\subseteq R^d\) into \(R^m\) extends to \(R^d\). Indeed, by the Smith form over a chain ring an invertible ambient basis change puts \(H\) in the form \(\bigoplus_i\varpi^{e-a_i}R f_i\) for ambient basis elements \(f_i\). The image of \(\varpi^{e-a_i}f_i\) under one output coordinate is killed by \(\varpi^{a_i}\), and so is a multiple of \(\varpi^{e-a_i}\). Choose its preimage coefficient for \(f_i\) and extend coordinatewise. This argument also extends maps defined on a submodule of an arbitrary finite \(H\), since \(H\) embeds in a free module by this same diagonal description. The Smith form itself follows by pivoting on an entry of smallest valuation, which divides every entry, then clearing its row and column and proceeding. In particular applying a uniform random matrix in the ambient space gives a uniform homomorphism on every possible current \(H\), even conditional on the entire earlier chain.

Write \(B\) for a candidate output type with descending elementary lengths \(b_1,\ldots,b_u\). The exact transition is
\[
 T_m(H,B)=
 \frac{|B|^m}{|H|^m}\,
 \frac{\#\operatorname{Sur}_R(H,B)}{\#\operatorname{Aut}_R(B)}
 \prod_{i=0}^{u-1}(1-q^{i-m}),                               \tag{1}
\]
where the last product is defined to be zero if \(u>m\). For each image copy of \(B\) inside \(R^m\), the number of maps from \(H\) onto it is \(\#\operatorname{Sur}_R(H,B)\), and the number of such copies is \(\#\operatorname{Inj}_R(B,R^m)/\#\operatorname{Aut}_R(B)\). The total number of candidate maps is \(|H|^m\), since \(\operatorname{Hom}_R(R/(\varpi^a),R)\) is the ideal \(\varpi^{e-a}R\) of size \(q^a\). A map from \(B\) is injective exactly when its restriction to the socle \(B[\varpi]\) is. A uniform map to \(R^m\) gives a uniform \(m\times u\) matrix on socles, by the extension property just proved or by applying it to each cyclic generator; hence the product in (1).

For completeness the remaining factors in (1) need no ring arithmetic beyond \(q\):
\[
 \#\operatorname{Sur}_R(H,B)=
 q^{\sum_{i,j}\min(a_i,b_j)}
 \prod_{j=1}^{u}\bigl(1-q^{j-1-s_{b_j}(H)}\bigr),              \tag{2}
\]
with zero if \(s_{b_j}(H)<j\) at any \(j\). The power is \(|\operatorname{Hom}(H,B)|\), by choosing each elementary-coordinate homomorphism. Such a map is surjective exactly when its image modulo \(\varpi B\) is onto, by iterating \(B=\operatorname{im}+\varpi B\). In that matrix the \(j\)-th row is uniform on the span of the input coordinates with \(a_i\ge b_j\); the remaining coefficients reduce to zero. These allowed row spaces are nested in the displayed order, and row draws are independent. Successively adding rows yields the product. Finally \(\#\operatorname{Aut}_R(B)=\#\operatorname{Sur}_R(B,B)\), by finiteness. This proves exact universality over rings of the same \(e,q\).

As a finite computation, for fixed \(e\) and an explicit width list, (1) gives a deterministic exact probability algorithm polynomial in the numerical initial generator rank, the sum of the numerical widths, the list length, and the bit length of \(q\). There are at most \((s_1(H_0)+1)^e\) reachable types. Each step's transition has denominator dividing \(q^{m\ell(H_0)}\), by its interpretation as a fraction of homomorphisms, so after multiplying kernels a common denominator with at most \(\ell(H_0)(\sum_i m_i)\log_2 q+1\) bits suffices. This is not a claim of bit-polynomial time in binary encodings of huge ranks and widths alone.

## 3. Why the exact finite kernels commute

Put \(H^\vee=\operatorname{Hom}_R(H,R)\), naturally of the same type as \(H\). For a homomorphism \(H\to R^m\) whose \(m\) coordinates are uniform independent elements of \(H^\vee\), the dual of its image is the submodule those \(m\) coordinates generate inside \(H^\vee\). Indeed every functional on the image extends to \(R^m\), so its pullback is precisely an \(R\)-linear combination of the coordinate maps. Therefore \(T_m\) on types is also the law of the submodule generated by \(m\) independent uniform points in an abstract module of the given type.

This sampling interpretation commutes on actual subgroups inside a fixed module. For two successive sampling widths \(m,k\), draw a uniform homomorphism \(F:R^m\to H\) and an independent uniform matrix \(C\in R^{m\times k}\); the final subgroup is \(\operatorname{im}FC\). Conditional on \(F\), the \(k\) columns of \(FC\) are uniform independent in \(\operatorname{im}F\), because each fiber of \(F\) has the same size. Conditional instead on \(C\), put it into Smith form. The invertible basis change on \(R^m\) does not change the uniform law of \(F\); the invertible change on \(R^k\) does not change the generated subgroup. The result is the span of independent points, one uniform on \(\varpi^{\nu_i}H\) for each nonzero diagonal entry \(\varpi^{\nu_i}\), with zero diagonals contributing nothing. This conditional law uses only the list of nonzero Smith diagonal entries. Transposing the uniform coefficient matrix exchanges \(m,k\) and preserves this list. Thus the two-step subgroup law agrees; taking types proves \(T_mT_k=T_kT_m\).

There is no claim that the matrix products commute, that intermediate subgroup trajectories are invariant, or that replacing uniform matrices by biased ones preserves the argument.

## 4. Infinitesimal loss of one socle line

Write \(\delta=q^{-m}\) for a step of output width \(m\). For any fixed length bound \(B\), uniformly on types \(\ell(H)\le B\), we have an expansion
\[
                  T_m=I+\delta Q+O_{q,e,B}(\delta^2)           \tag{3}
\]
in row total variation. Here \(Q\) is the generator in (A). To see this, each order-\(q\) submodule \(L\) of \(H\) is a line in \(H[\varpi]\). A random map \(f:H\to R^m\) kills it with probability \(q^{-m}\), by uniform restriction. The chance its kernel has length at least two is \(O_{q,e,B}(\delta^2)\): such a kernel contains some submodule of length two, every one of which is killed with probability \(q^{-2m}\), and the list of submodules of a group of size at most \(q^B\) is finite and uniformly bounded here. In particular the probability \(\ker f=L\) is \(\delta+O_{q,e,B}(\delta^2)\). An individual successful single-line kill replaces \(H\) by \(H/L\).

For each \(j\) let \(K_j=H[\varpi]\cap\varpi^{j-1}H\), of dimension \(s_j\) over \(R/(\varpi)\). A line in \(K_j\) not contained in \(K_{j+1}\) has smallest nonzero cyclic-coordinate length \(j\). By a basis change among the length-\(j\) blocks, move its length-\(j\) coordinates to one basis socle. Shears from that selected block into the longer ones can remove its longer components, since a map from a length-\(j\) block into a length-\(a\) block, \(a>j\), can send the generator to any multiple of \(\varpi^{a-j}\). The change is invertible and sends the line to the socle of a single length-\(j\) block. Quotienting shortens that block by one, decreasing only \(s_j\). There are \((q^{s_j}-q^{s_{j+1}})/(q-1)\) such lines. This proves (3).

The chain with generator \(Q\) is well-defined for every finite initial type, since each jump lowers \(\ell\) by one. For a bounded initial length, finite-time laws of the discrete steps converge to those of the continuous chain in their accumulated clock. More quantitatively, a fixed observation interval of clock size at most \(U\) from a bounded initial type can be compared step by step to the semigroup \(\exp(\delta Q)\) on the finite downward-closed state set. The comparison is \(O_{q,e,B,U}(\max_i\delta_i)\) in total variation of the coupled observations at step endpoints: the per-step kernel error is \(O_{q,e,B}(\delta_i^2)\) and \(\sum_i\delta_i^2\le U\max_i\delta_i\). There is also a finite joint observation version with arbitrary fixed clock positions, since replacing such a position by an endpoint changes the bounded-state continuous chain with probability \(O_{q,e,B}(\max_i\delta_i)\).

## 5. A tightness estimate that permits arbitrarily narrow intermediate bottlenecks

We give a uniform estimate, independent of the initial number of cyclic blocks. For width list \(m_i\) let \(\delta_*=\max_i q^{-m_i}\), and let \(Z_B\) denote the clock consumed until the first state of length at most \(B\) or until the end of the list, whichever comes first. Include the crossing step in this clock. Then
\[
                 \mathbb E Z_B\le C_{q,e} q^{-B/e}
                                     +\frac{\delta_*}{1-q^{-1}}. \tag{4}
\]
For a continuous chain started at any finite type, the analogue holds with no \(\delta_*\) term.

At a length \(\ell>B\) put \(r=s_1\), so \(r\ge\ell/e\). If \(m\ge r\), the chance of a strict drop is at least \(q^{r-1-m}\), by the injectivity probability in (1). Thus its survival probability is at most \(\exp(-q^{\ell/e-1}\delta)\) for that step. If \(m<r\), a drop is certain because an image in \(R^m\) has at most \(m\) cyclic factors, so the same survival upper bound holds. Once the length is entered, the expected clock at steps which end **without** leaving that length is at most \(q^{1-\ell/e}\). In detail, with cumulative clock increments \(u_i-u_{i-1}\) after entry, sum \(\sum_i (u_i-u_{i-1})\exp(-q^{\ell/e-1}u_i)\); it is at most the integral of the decreasing exponential. This conditional bound applies also at a random entry step by conditioning on the preceding chain.

A last step leaving \(\ell\) with \(m\ge r\) costs at most \(q^{-\ell/e}\). Sum these two bounds over visited lengths, each entered at most once. Last steps with \(m<r\) cannot be charged per length this way, but their widths are strictly decreasing along the trajectory: after any such step the generator rank is at most that step's width, and it cannot subsequently increase. Their total clock is at most \(\delta_*/(1-q^{-1})\) by a geometric sum, regardless of how many ordinary steps preceded them. This proves (4), including lists that end before the clock reaches a low state. In continuous time the total exit rate is \((q^{r}-1)/(q-1)\ge q^{\ell/e-1}\); summing the mean holding times gives the claimed analogue.

Consequently at any positive observed clock \(a\), the chance the length is still \(>B\) is at most the right side of (4) divided by the clock of the observation, by Markov's inequality. When the observation is specified between steps, the retained earlier endpoint is at least \(a-\delta_*\) whenever the list covers \(a\). This proves uniform tightness away from zero. In particular no condition such as initial dimension times \(\delta_*\to0\) is needed.

## 6. Entrance convergence and the extinction profile

Order types componentwise in \(\mathbf s\). One type is at most a second if and only if it embeds in it: in elementary-length notation this is the componentwise order of the sorted lengths padded by zero, and gives an explicit embedding block by block. A submodule has smaller type, since \((\varpi^{j-1}H)[\varpi]\) has dimension \(s_j\) and these spaces are nested under inclusions of modules. Each \(T_m\) is monotone under this order. Indeed embed the smaller starting module in the larger; restrict a uniform map of the larger to the smaller. The restriction is uniform, and the images are nested. The \(Q\)-semigroup is also monotone, by taking the bounded-state discretization limit in (3) for any two fixed initial types.

For fixed \(t>0\), the laws of the continuous chains started at \((b,\ldots,b)\) increase in the stochastic order as \(b\to\infty\), and are tight by the continuous version of (4). They therefore have a unique limit \(\mu_t\) on finite types, since probabilities of all upper orthants determine a law on nonnegative integer vectors. Convergence on this countable space is also in total variation. The semigroup identity \(\mu_{t+v}=\mu_t e^{vQ}\) follows by taking this TV limit as \(b\to\infty\). For continuity at any \(t>0\), start at \(t/2\), truncate its distribution to bounded length with arbitrarily small lost mass, and use continuity of the finite-state semigroup on the remaining part. This constructs the entrance law and its positive-time finite-dimensional distributions consistently.

We now compare an arbitrary triangular discrete chain to this entrance law. The lower bound on any upper-orthant event at terminal clock \(t_n\to t\) is obtained by starting instead from a fixed \(R^b\): it embeds in \(H_0\) for all sufficiently large arrays because \(s_e(H_0)\to\infty\). By (3) this smaller chain tends to the continuous law started at \((b,\ldots,b)\), and then \(b\to\infty\) gives \(\mu_t\).

For the upper bound, fix \(a\in(0,t)\) and an arbitrarily small \(\eta>0\). At the endpoint just before \(a\), (4) gives, with probability at least \(1-\eta\) in all sufficiently large arrays, a length bound \(B\) chosen depending on \(a,\eta\) but not the array. Such a type embeds in \(R^B\). On this good event use monotonicity and compare the remaining steps to the deterministic start \(R^B\) at that endpoint. The bounded-state limit over remaining clock \(t-a\) is stochastically at most \(\mu_{t-a}\). Thus the upper limit on the target orthant event is at most \(\eta+\mu_{t-a}\) of that event. Send \(\eta\to0\), then \(a\downarrow0\) using continuity. Tightness and the orthant bounds prove one-time convergence in TV to \(\mu_t\). Starting at the first positive observation, truncate its length, then use the finite-state semigroup approximation on each subsequent clock interval to get joint convergence; first remove the finite-length cutoff, using (4). This also allows terminal observations whose accumulated clocks merely converge to specified positive times.

At every positive time the limiting probability of zero is \(<1\), since a comparison from a single simple module has survival \(e^{-t}\). It is \(>0\): at time \(t/2\) a bounded finite set has positive probability, and each of those finite states has a positive probability of reaching zero in the remaining time, since there are only finitely many downward jumps and every nonzero state has positive total rate. The comparison from a simple module gives convergence to zero of the extinction probability as \(t\downarrow0\); the continuous (4) with \(B=0\) gives convergence to one as \(t\to\infty\). For \(e=1\), each exit from rank \(r\) goes to \(r-1\) and has an independent exponential holding time of the displayed rate. The sum from infinity is almost surely finite by summability of the means. This identifies the stated scalar profile.

The vanishing-mesh hypothesis is substantive. Over \(\mathbb F_2\) with an initial free rank tending to infinity, two steps of width \(1\) and four steps of width \(2\) both have total clock \(1\). In each case the first matrix has full row rank with probability tending to one. The first chain then survives its one remaining step with probability \(1/2\). In the second, the remaining three steps have limiting survival probability
\[
 (3/8)^3 + (9/16)\sum_{i=0}^2(3/8)^i(3/4)^{2-i}
              = 621/1024 .
\]
Here a uniform \(2\times 2\) binary map on rank two retains rank two with probability \(3/8\), loses exactly one rank with probability \(9/16\), and a width-two map on rank one retains it with probability \(3/4\). Thus a universal law depending only on the total clock cannot include arbitrary bounded widths.

For completeness the endpoint regimes of the discrete model are consistent with the profile. If total clock tends to zero, an embedded simple submodule survives the whole chain with probability \(\prod_i(1-q^{-m_i})\to1\). If total clock tends to infinity, (4) with \(B=0\) bounds nonextinction by \(O(1)\) divided by that clock.

## Comparison with the primary literature

- [Van Peski, Limits and fluctuations of p-adic random matrix products, Theorem 1.3](https://arxiv.org/abs/2011.09356) treats exact rectangular products and corners via Hall–Littlewood polynomials, and [Hall–Littlewood polynomials, boundaries, and p-adic random matrices](https://arxiv.org/abs/2112.02147) gives exact product laws for square additive-Haar chains (Theorem 1.4). Formula (1) is an elementary finite-chain-ring kernel; the exchangeability statement is expressed directly for any finite length and arbitrary output-width permutation, through transpose and uniform sampling, rather than claimed as a new general p-adic product formula.
- [Van Peski, Reflecting Poisson walks and dynamical universality, Theorem 1.5](https://arxiv.org/abs/2312.11702) gives an edge process for iid square matrices with a specified initial edge signature tending to infinity backwards. In this paper's valuation conventions the initial finite matrices are fully free in the main example (all starting singular exponents zero), and we take arbitrary deterministic rectangular widths rather than repeated copies of one matrix edge model. The reflected rates are related: the additional claims here are the finite-thickness entrance from diverging free rank and the heterogeneous-clock convergence via (4), not discovery of reflected Poisson dynamics themselves.
- [Nguyen–Van Peski, Rank fluctuations of matrix products and a moment method for growing groups](https://arxiv.org/abs/2409.03099) proves much broader entry-law universality in a different square-matrix regime. No such entry-law universality is asserted here. In the present clock limit \(e,q\) are fixed; the finite kernel and exchangeability do not need these to be fixed.

The companion exact-arithmetic checker uses two different presentations of small chain rings, including both \(\mathbb Z/4\mathbb Z\) and \(\mathbb F_2[T]/(T^2)\). It verifies the finite row formula by enumerating maps, the quotient-line rates by actual quotients, exchangeability on concrete generated subgroups, and the clock accounting on heterogeneous toy width lists. These finite checks do not replace the limiting proof.
