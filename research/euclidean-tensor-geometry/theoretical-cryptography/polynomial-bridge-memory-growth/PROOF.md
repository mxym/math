# When exact finite-memory languages stay uniformly small under a polynomial bridge

## 1. Statement

Fix $A,B\in\operatorname{GL}_d(\mathbb Q)$, both with no complex eigenvalue of modulus one. All spectral decompositions in this section are at the ordinary real place (grouping complex conjugates). Let $C_A$ be the projection to the strictly contracting subspace of $A$ along its expanding subspace. Let $C_{B^{-1}}$ be the projection to the strictly contracting subspace of $B^{-1}$ along its expanding subspace, so its kernel is the strictly contracting subspace of $B$. Assume that these two projections are rational matrices. This allows real irreducible factors of degree greater than one within a spectral group; it does not require simultaneous diagonalization or commutation.

Let $S_A$ be the set of primes dividing the reduced denominators of entries of $A$, and $S_{B^{-1}}$ the analogous set for $B^{-1}$. Assume
\[
                         S_A\cap S_{B^{-1}}=\varnothing.               \tag{1}
\]
Fix an integer polynomial matrix $P(T)\in\operatorname{GL}_d(\mathbb Z[T])$ (its determinant is $\pm1$). Define the polynomial matrix and its polynomial solution space
\[
 \Phi(T)=\begin{pmatrix}C_A\\ C_{B^{-1}}P(T)\end{pmatrix},\qquad
 \mathcal V=\{z(T)\in\mathbb Q[T]^d:\Phi(T)z(T)\text{ is constant}\}.     \tag{2}
\]
Assume $\Phi(T)$ has column rank $d$ over $\mathbb Q(T)$. Let
\[
 \delta_*=\max\left(\{0\}\cup
       \{\deg z,\ \deg(Pz):z\in\mathcal V\setminus\{0\}\}\right).        \tag{3}
\]
The degree of a vector is the maximum of its coordinate polynomial degrees. We prove that $\mathcal V$ is finite dimensional and that $\delta_*$ is effectively computable.

For a positive integer $t$, take the finite-word schedule $A^*\ \text{bridge}\ B^*$, with bridge matrix $P(t)$, where each step with label $T_0$ updates the vector by $x\mapsto T_0 x+d$ for an independently chosen digit $d$ in a fixed finite alphabet $D\subseteq\mathbb Z^d$. An edge type is recorded on every letter. Start at zero and accept exactly when the entire final vector is zero. An extra fixed finite path is not part of this model. Let $L_D(t)$ be the accepted language. For an accepted word, call its bridge pair the states just before and just after the bridge; define $H_D(t)$ as the maximum of $1$ and the real coordinate norms of these states over all accepted words, or $1$ if there are none. Let $s_D(t)$ denote the number of states in a minimal complete DFA, when defined.

**Theorem.** For all sufficiently large integer parameters $t$:

* Each $L_D(t)$ is regular. For every fixed $D$, the number of possible productive bridge pairs is uniformly bounded in $t$, their magnitude satisfies $H_D(t)=O_D((1+t)^{\delta_*})$, and $s_D(t)=O_D(1+\log(2+t))$.
* If $\delta_*=0$, each fixed-alphabet language $L_D(t)$ is **eventually constant**, hence its minimal state number is eventually constant.
* If $\delta_*>0$, there is a fixed finite integral alphabet $D_0$ containing zero such that, for every fixed finite $D\supseteq D_0$,
\[
         H_D(t)=\Theta_D((1+t)^{\delta_*}),\qquad
         s_D(t)=\Theta_D(1+\log(2+t)).
\]
Thus a growing number of states can be necessary even when every individual bridge is transverse at every place. The exceptional finite parameters are not claimed regular.

Given the originally fixed data including $D$, an exact DFA for sufficiently large binary $t$ can be constructed in bit time polynomial in $\log(2+t)$, with constants depending on the fixed data. This is **not** a uniform complexity claim for varying $A,B,P,D$ or dimension. One may compile the fixed spectral and local arithmetic constants once. The dichotomy concerns equality of full vectors, with independently selectable digits and an already specified single bridge.

## 2. The bounded integer interface

At any finite prime not in $S_A$, $A$ is integral, so its eigenvalues are finite-place nonexpanding. At any finite prime not in $S_{B^{-1}}$, $B^{-1}$ is integral. As a result (1) rules out all finite-place two-stage intersection obstructions. The interface has a more useful property than this qualitative fact. For any accepted word let $z$ and $w=P(t)z+d$ be the pre- and post-bridge states ($d\in D$ is the bridge digit). Since $z$ is reached by $A$ from zero, $z\in\mathbb Z[S_A^{-1}]^d$. Since $w$ is reached by $B^{-1}$ from zero with digits $-B^{-1}d'$, $w\in\mathbb Z[S_{B^{-1}}^{-1}]^d$. The same holds for $z=P(t)^{-1}(w-d)$ on the latter side, because $P(t)^{-1}$ is integral. Hence
\[
                               z,w\in\mathbb Z^d .                    \tag{4}
\]
No finite-place classification of the bridge eigenvalues, or factoring depending on $t$, is used.

The real components $C_A z$ and $C_{B^{-1}}w$ are uniformly bounded for all accepted words and all $t$ by forward and backward summable powers on those contracting blocks, respectively. The bridge digit adds only a bounded offset to the second projection. It follows that all the right-hand sides $y=\Phi(t)z$ belong to one explicit finite set $\mathcal Y_D\subseteq\mathbb Q^{2d}$ independent of $t$: their sup norms are bounded, and their denominators divide a single fixed integer clearing $C_A$ and $C_{B^{-1}}$, since $z,P(t)z$ are integral. This observation is essential. A real slab alone could contain a growing number of possible right-hand sides; imposing the exact rational structure makes them finite.

A fixed nonzero $d$-row minor of $\Phi(T)$ is invertible outside finitely many $t$. At each such $t$ and for each right-hand side $y\in\mathcal Y_D$, there is at most one $z$. The possible pairs are then at most $|\mathcal Y_D||D|$, uniformly in $t$. We may include nonproductive candidates in this list, provided the candidate equations and integrality are checked. The condition of (2) is classical two-stage real transversality, but here the **size** of the possible integer carries is in issue.

## 3. Rational functions, integral specialization, and the growth degree

Choose a nonsingular polynomial $d$-row submatrix $M(T)$ of $\Phi(T)$; for $y\in\mathbb Q^{2d}$ let $y_M$ be its subvector in those rows. Over $\mathbb Q(T)$ the unique candidate for $\Phi(T)z=y$ is $z(T)=M(T)^{-1}y_M$. If any remaining row identity fails identically, it can hold only at finitely many integer parameters, since a nonzero rational function has finitely many zeros. We can remove those parameters from further asymptotic consideration for the finitely many right-hand sides associated to each $D$.

The following elementary fact is what excludes new polynomial degrees on a sparse sequence of parameters. If $r(T)\in\mathbb Q(T)$ has integer values at arbitrarily large positive integers at which it is defined, then $r(T)\in\mathbb Q[T]$. Indeed divide to write $r=f+e$ with $f\in\mathbb Q[T]$ and $e$ proper rational, so $e(t)\to0$. For integer $t$ all $f(t)$ belong to a fixed grid $q^{-1}\mathbb Z$. If $e$ is nonzero, then eventually $0<|e(t)|<1/q$, which makes $f(t)+e(t)$ nonintegral. This is about integer values of a rational function on integer arguments; it is not an assertion that the polynomial must itself have integer coefficients. Every coordinate of a putative $z$ must pass this test.

Consequently, for each fixed $D$ and all sufficiently large $t$, every actual bridge interface $z$ is $z_y(t)$ for a member $z_y(T)\in\mathcal V$ coming from one $y\in\mathcal Y_D$. The corresponding post-bridge state is $P(t)z_y(t)+d$, also polynomial with rational coefficients as a function of $t$ on this finite list of candidate expressions. This proves the magnitude upper bound once (3) is defined. If $\delta_*=0$, both of these expressions are constant vectors for each surviving candidate and bridge digit. The actual accepted language is then exactly the union over this fixed list of the concatenations of an $A$-word reaching that pre-bridge vector, the given bridge digit, and a $B$-word returning the resulting constant post-bridge vector to zero. Candidate tuples not reachable or not erasable contribute no word; this issue is independent of $t$ when the vectors are constant. In particular bounded state number has been strengthened to eventual constancy of the whole language.

There is an effective finite-dimensional computation of (3). Write each column of $\operatorname{adj}(M(T))/\det(M(T))$ as a polynomial plus a proper rational remainder by polynomial division. For $y_M\in\mathbb Q^d$, requiring the combination of all remainders to vanish is a finite set of rational linear equations in $y_M$. The candidate polynomial part is linear in this vector. Requiring that the remaining rows of $\Phi(T)$ applied to that part be constant gives more rational linear equations, one per positive coefficient. Thus $\mathcal V$ is an image of a computed linear subspace of $\mathbb Q^d$. In a finite basis, take the largest coordinate degree of the basis vectors and their products by $P(T)$. All other members are constant scalar combinations, so no higher degree can occur. This yields exactly (3), including the zero-space convention. No evaluation of an infinite family of integer parameters is involved.

## 4. From interface magnitude to logarithmic state count

We give an actual productive-state argument, not just a radius bound in a large box. For a fixed $D$ there is a single integer $m_0\ge1$, independent of $t$, such that **every** intermediate state in any accepted word lies in $m_0^{-1}\mathbb Z^d$. To show this, at each finite prime split an individual phase matrix by eigenvalue moduli $>1$ and $\le1$, with the same definitions as in the two-phase transversality theorem. Forward projection on the latter subspace uses uniformly bounded powers and the ultrametric inequality. Backward projection on the other subspace uses contracting inverse powers, also with bounded sums. The two endpoints of each phase are integral by (4), so their norms at that prime are at most one. The bounded digits complete the induction at both ends. Only finitely many primes need examination, since outside the denominators of the labels of a phase and its digits, forward iteration from an integral initial state is integral. The local splitting and all needed bounds are over fixed data; neutral finite eigenvalues produce at most bounded powers (binomial coefficients are integral). Taking a fixed common denominator from these finitely many local coordinate bounds proves the assertion.

At the real place, a state in the first phase with $m$ steps remaining to its pre-bridge endpoint $z$ lies in a fixed-radius box about
\[
                           A^{-m}(I-C_A)z .                           \tag{5}
\]
Indeed its contracting part is bounded forward from zero, and its expanding part follows the backwards formula with a uniformly summable forced error and center (5). The radius is independent of $z,m,t$. The centers lie in a fixed bounded box once $m\ge C\log(2+\|z\|)$, since $A^{-1}$ contracts its expanding subspace. Before this threshold there are only $O(1+\log(2+\|z\|))$ different possible centers. Each fixed-radius box in $m_0^{-1}\mathbb Z^d$ contains a uniformly bounded number of lattice points. Thus the number of all productive states in the first phase associated to this endpoint is $O_D(1+\log(2+\|z\|))$. The second phase is analogous: for $m$ elapsed steps from its initial state $w$, use the center
\[
                           B^{m}(I-C_{B^{-1}})w                       \tag{6}
\]
and the backwards zero final condition to bound its expanding projection. The fixed projections in (5)–(6) are rational, and all centers can be computed by exact arithmetic.

Track the phase and carry in a deterministic automaton, recording all productive states and sending nonproductive or malformed transitions to a rejecting sink. Such a restriction is exact: all prefixes of accepting words remain present and every accepting computation in the restricted evaluator is genuine. Summing the preceding bounds over the uniformly finite interface list gives an upper bound $O_D(1+\log(2+H_D(t)))$ on its state count even if productive auxiliary states from different interface pairs overlap. In particular it proves the logarithmic bound of the theorem.

To construct a DFA without knowing which candidates are productive, enumerate $\mathcal Y_D$ and for each $y$ solve the finite rational linear system at $t$, discarding failures or nonintegral pre-bridge states. Form all post-bridge candidates for the fixed digits. Enumerate lattice points in boxes of the fixed radius around their centers in (5)–(6) only up to the stated logarithmic thresholds, with one additional fixed box to cover all later centers. Even though a center may be large, the number of grid points per box is constant because the mesh is fixed. Use all those states (and initial zero), and retain only exact evaluator edges within the enumerated sets and correct structural phases. Reject invalid transitions. Every accepted word stays in the candidate sets, and a word accepted in this enlarged but exact evaluator is a true zero word, so additional candidate states do not cause false positives. Bounds with rational constants can be precomputed using geometric power bounds and the finitely many local data. The parameter-dependent part uses $O(\log(2+t))$ positions, with rational coordinates of bit length $O(\log(2+t))$ (up to fixed coefficients), because powers in (5)–(6) have exponents at most $O(\log(2+t))$. Exact transition formation and optional minimization have polynomial bit complexity in that length for the fixed data. The eventual nonsingularity of the chosen minor and all stated asymptotic thresholds can be precomputed.

## 5. A fixed rich alphabet attains the maximum degree

Assume $\delta_*>0$ and choose a vector $z_*(T)\in\mathcal V$ attaining (3). Multiplying it by a fixed nonzero integer, arrange $z_*(T)\in\mathbb Z[T]^d$; then $P(T)z_*(T)$ is integral as well. The real contracting part of $z_*(t)$ for $A$ is constant: $C_A z_*(T)$ is constant by definition. Likewise the real contracting part of $P(t)z_*(t)$ for $B^{-1}$ is constant.

The real-place strip construction from the two-phase transversality note now applies separately to each matrix with the **same respective bounds for all $t$**. In brief, for a fixed matrix $T_0$ with a real expanding block, an integral target whose complementary real projection is bounded can be reached from zero by a fixed finite integral digit alphabet: choose a fixed iterate $T_0^{-k}$ contracting the expanding block and a denominator-clearing integral ideal. In each inverse step round inside the required congruence class to a target that agrees with the bounded complement and is zero on the expanding block. The inverse step keeps the complement bounded and contracts the large coordinate by a fixed factor outside a bounded box. Terminal lattice points in that box are finite. The same lemma is trivial if there is no expanding block, since then every possible integral target is bounded. There are no other Archimedean places here. Thus there is one finite set of digits generating all $z_*(t)$ by $A$, and one finite set generating all $P(t)z_*(t)$ by $B^{-1}$. Reversing the latter words uses the digits transformed by $-B$. Multiply both finite sets and all carries by one more fixed common integer denominator to get a common integral alphabet, and include zero for the bridge. This scaling preserves the polynomial degrees and every exact zero equation. It gives an accepted word with a bridge endpoint of magnitude $\gg t^{\delta_*}$ for each sufficiently large $t$, under a single alphabet $D_0$ or any enlargement.

Finally, suppose one of these endpoints has size $\gg t^{\delta_*}$. If it is the first, choose a shortest $A$-word among those reaching that particular endpoint from zero with the fixed digit alphabet. Its length is at least $c\log(2+t)$ for some $c>0$: at each update the size can increase by at most a bounded constant factor after adding a fixed offset, so the total norm is bounded above by a fixed exponential in the number of updates. No state repeats in a shortest such word, since deleting the intervening cycle would produce a shorter word with the same endpoint. Complete it with the bridge and one actual successful $B$-suffix. All these states occur as live first-phase prefixes. They have pairwise different right languages: the suffix for one state acts by an invertible affine map on any first-phase carry, so cannot return a different one to zero. If instead the second endpoint is the large one, choose a shortest $B$-word taking it to zero. Read backward to bound the number of needed steps by the same logarithmic argument from below using $B^{-1}$. No state repeats, and its successive prefixes after the chosen actual bridge give pairwise distinct right languages. These arguments also hold for any enlarged fixed digit alphabet (only the constants change). This proves the matching $\Omega_D(\log(2+t))$ state lower bound.

## 6. A simple shear exhibiting the gap

Take
\[
 A=\begin{pmatrix}1/2&0\\0&2\end{pmatrix},\quad
 B=\begin{pmatrix}1/3&0\\0&3\end{pmatrix},\quad
 P(T)=\begin{pmatrix}1&0\\T^r&1\end{pmatrix},\qquad r\ge1.
\]
The denominator sets in (1) are $\{2\}$ and $\{3\}$. The two relevant bounded projections choose the first pre-bridge coordinate and the second post-bridge coordinate. For every $t$ the stacked independent rows have determinant one. The full space of solutions with constant bounded projections has form
\[
               z(T)=(a,b-aT^r),\qquad P(T)z(T)=(a,b).
\]
Thus $\delta_*=r$, and for a fixed rich digit set each interface has only finitely many candidates uniformly, yet some pre-bridge carry has magnitude $\Theta(t^r)$ and the exact language has $\Theta(\log t)$ states. A constant bridge does not show this effect. The theorem does not extend simply to nonintegral or nonunimodular polynomial bridges, overlapping finite denominator supports, irrational real spectral projections, or multiple unbounded switches. Those changes remove one or more of the finite interface, rational specialization, and one-phase center controls that the proof uses.
