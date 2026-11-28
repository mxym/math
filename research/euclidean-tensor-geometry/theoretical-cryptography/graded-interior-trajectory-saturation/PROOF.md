# A saturated interior and an exact growth constant for quasi-unipotent alphabet sums

Continuous images of positive-time finite alphabets may contain lattice points that have no word representation. For a fixed quasi-unipotent action, the missing points are confined to a shrinking boundary layer in graded coordinates. In particular the volume of the continuous limit body gives the exact leading term for the number of discrete observations.

## 1. Statement

Let \(T\) be a fixed rational linear map, and let \(A\) be a fixed finite alphabet of rational vectors containing \(0\). Define the visible rational space and the attained set by
\[
 V=\operatorname{span}_{\mathbb Q}\{T^j a:a\in A,\ j\ge0\},\qquad
 \mathcal S_n=\sum_{j=0}^{n-1}T^j A.
\]
Assume \(V\ne0\) and that every eigenvalue of \(T|_V\) is a root of unity; in particular this restriction is invertible. For an alphabet not containing zero, first subtract one fixed letter from each symbol and translate the output by the resulting common offset. All assumptions then concern only the visible span of the differences.

Put \(\Lambda=\sum_{j\ge0}\sum_{a\in A}\mathbb ZT^j a\). It is a full lattice in \(V_\mathbb R=V\otimes_{\mathbb Q}\mathbb R\), and \(T\Lambda=\Lambda\): on \(V\) the monic minimal polynomial is a product of cyclotomic polynomials, with integer coefficients and constant term \(\pm1\). It reduces all forward powers to finitely many and expresses \(T^{-1}\) by an integer polynomial in \(T\).

Choose \(M\ge1\) so \(N=T^M-I\) is nilpotent on \(V\). Let \(e\ge1\) be its nilpotency index, taking \(e=1\) if \(N=0\). Set \(W_k=N^k V\), choose rational complements \(V_k\) of \(W_{k+1}\) in \(W_k\), and let \(\pi_k\) be projection to \(V_k\) in the resulting direct sum. Work in a fixed real Euclidean norm, with unit ball \(\mathbb B\), on these coordinates. Define
\[
 L_n=\sum_{k<e}n^{-(k+1)}\pi_k,\qquad
 J=\sum_{k<e}(k+1)\dim V_k,\qquad
 p_{a,c}(t)=\sum_{k<e}\frac{t^k}{k!}\pi_k N^k T^c a .
\]
The index \(e\) is the largest Jordan size. Define \(K\) to be the compact convex body with support function
\[
       h_K(w)=\sum_{c=0}^{M-1}\int_0^{1/M}
                         \max_{a\in A}\langle w,p_{a,c}(t)\rangle\,dt .
       \tag{1}
\]
Write \(K_{-\delta}=\{x:x+\delta\mathbb B\subset K\}\).

**Theorem.** \(K\) is full dimensional. There is a constant \(C\) depending only on the fixed data, including the choice of grading coordinates, such that for all sufficiently large \(n\),
\[
   (L_n\Lambda)\cap K_{-Cn^{-1/e}}
          \ \subseteq\ L_n\mathcal S_n\
          \subseteq\ (L_n\Lambda)\cap (K+Cn^{-1}\mathbb B).
   \tag{2}
\]
Consequently
\[
             |\mathcal S_n|
               =\frac{\operatorname{vol}K}{\operatorname{covol}\Lambda}\,n^J
                      +O_{T,A}(n^{J-1/e}).
   \tag{3}
\]
Use the same volume in the numerator and denominator. These are fixed-data estimates; no uniformity in the field, orders or dimensions is asserted. The boundary thickness is not claimed optimal. Zero eigenvalues and general expanding or contracting spectra are not part of this theorem.

## 2. The real body and its coordinates

For \(j=Ml+c\), \(0\le c<M\), expanding \(T^j=(I+N)^lT^c\) gives
\[
       nL_n T^{Ml+c}a=p_{a,c}(l/n)+O_{T,A}(1/n),\qquad 0\le j<n .
       \tag{4}
\]
For level \(k\) the terms with nilpotent power larger than \(k\) vanish, terms of power below \(k\) contribute \(O(1/n)\), and the remaining one uses \(n^{-k}\binom lk=(l/n)^k/k!+O(1/n)\). In particular the original level-\(k\) generators have size \(O((j+1)^k)\).

For the body \(K_n=L_n\sum_{j<n}T^j\operatorname{conv}(A)\), the support functions are sums of the maxima of the corresponding generator pairings. Taking the maximum over a finite set preserves a uniform error and a uniform Lipschitz bound. Thus applying (4) and Riemann sums to each residue of \(j\) proves
\[
              \sup_{\|w\|=1}|h_{K_n}(w)-h_K(w)|=O_{T,A}(1/n).
       \tag{5}
\]
The Riemann sum error here is \(O(1/n)\), since vector polynomials, their derivatives, and the number of end cells are uniformly bounded. The limit is a finite continuous sublinear homogeneous function, hence a support function, or equivalently it is the Hausdorff limit of the \(K_n\).

If \(h_K(w)+h_K(-w)=0\), all scalar polynomial pairings \(\langle w,p_{a,c}(t)\rangle\) vanish: their maxima and minima agree almost everywhere, one of them is the zero polynomial from \(a=0\), and they are continuous. The images of \(T^c a\) for \(0\le c<M\) span \(V/NV\), because powers with the same residue agree there and their entire orbits span \(V\). Applying \(N^k\) maps this space onto \(W_k/W_{k+1}\). Thus vanishing of the coefficient of \(t^k\) for every \(a,c\) says that \(w\) vanishes on \(V_k\). This proves \(w=0\), and \(K\) has interior. Equation (5) already gives the upper inclusion in (2).

We will also use a centrally symmetric version of the same calculation. For a finite generator list \(B\) whose orbits span its visible rational space, the scaled zonotope on columns \(T^j b\), \(b\in B\), with a fixed finite prefix of times removed, has support functions converging uniformly to
\[
        \tfrac12 \sum_{b,c}\int_0^{1/M}|\langle w,p_{b,c}(t)\rangle|\,dt .
       \tag{6}
\]
Its positive minimum on the unit sphere follows from the same span proof. Thus these scaled zonotopes contain a fixed-radius centered ball for all large lengths. The proof applies also on an individual cyclic subspace with its own filtration.

## 3. A reserve that can correct a whole graded lattice ball

Write \(B=A\setminus\{0\}\). For a large fixed even integer \(H\) let \(A_H\) be the independent-coefficient alphabet \(\{\sum_b t_b b:0\le t_b\le H,\ t_b\in\mathbb Z\}\). The following finite-block construction is useful because it uses no extra letters.

Take \(r=H|B|\), and partition indices \(0,\ldots,r^e-1\) by base-\(r\) digit sum modulo \(r\); denote their generating polynomials by \(P_0(Y),\ldots,P_{r-1}(Y)\). The Prouhet property is \(P_c-P_0\in (Y-1)^e\mathbb Z[Y]\). Indeed, for each nontrivial character \(z^c\) on the colour group, the weighted sum of the \(P_c\) factors as \(\prod_{i=0}^{e-1}\sum_{j=0}^{r-1}z^jY^{jr^i}\). Each factor vanishes at 1; Fourier inversion proves the claim. All \(P_c(1)=r^{e-1}>0\). Thus the disjoint supported blocks \(P_c(X^M)\) act by the same invertible \(U=P_0(T^M)\), a nonzero scalar plus a nilpotent. Assign \(H\) colours to each \(b\). To emit an \(A_H\) letter, fill its prescribed number of colours per \(b\) with that \(b\), all others with zero, using blocks of length \(m=Mr^e+1\). Put \(S=T^m\), so for \(\ell\) wide slots the output of the original-alphabet encoding is \(U\) times the stepped observation \(\sum_{j<\ell}S^j a_j\).

Because \(m\equiv1\pmod M\), substitution \(X\mapsto X^m\) is an automorphism of the rational quotient by the minimal polynomial of \(T\); over each complex eigenvalue jet the constant maps to itself and the successive terms have nonzero diagonal Taylor coefficients. This applies to each cyclic minimal polynomial as well. Consequently for each \(b\), its cyclic annihilator \(Q_b\) and its cyclic space are the same for \(S\) and \(T\). Choose \(H\ge 2\) even and \(H\ge1+\max_b\|Q_b\|_1\) using \(T\) alone before doing the encoding. Also \((S^M-I)=(I+N)^m-I=N\) times an invertible polynomial in \(N\); thus its filtration and the scaling \(L_n\) are unchanged.

Write \(V_b^{\mathrm{cyc}}=\mathbb Q[S]b\). Let \(d_b=\deg Q_b\) and \(\Lambda_b=\sum_{j<d_b}\mathbb Z S^j b\) in the cyclic space. It contains every later \(S^j b\) by the monic integral recurrence. Set
\[
 \theta_{b,\ell}=\frac H2\sum_{j<\ell}S^j b,\qquad
 Z_{b,\ell}=\sum_{d_b\le j<\ell}
     \left[-\frac{H-\|Q_b\|_1}{2},\frac{H-\|Q_b\|_1}{2}\right]S^j b .
\]
Every point of \((\theta_{b,\ell}+Z_{b,\ell})\cap\Lambda_b\) is attainable by wide coefficients for this \(b\). The displayed body fixes the first \(d_b\) parameters at \(H/2\), with the other parameters at least \(\|Q_b\|_1/2\) away from the full box faces. Subtract an integral lift of the same point in the first \(d_b\) basis columns. The difference is \(Q_b R\) in coefficient coordinates. Round each coefficient of \(R\) to the nearest integer. This changes each coordinate of the lift by at most \(\|Q_b\|_1/2\), stays within the degree and all bounds, and keeps the observation.

There is also joint saturation for sufficiently large \(\ell\) using half of these centered bodies. Write \(\Lambda_S=\sum_b\Lambda_b\) and \(\theta_\ell=\sum_b\theta_{b,\ell}\in\Lambda_S\) (here use \(H\) even). Suppose \(x\in \Lambda_S\cap\sum_b \frac12 Z_{b,\ell}\). Choose a real decomposition \(x=\sum_b z_b\) with \(z_b\in\frac12Z_{b,\ell}\), and an arbitrary integral decomposition in \(\oplus_b\Lambda_b\) with the same sum. The real and integral decompositions differ in the kernel of the fixed rational addition map \(\oplus_b V_b^{\mathrm{cyc}}\longrightarrow V\); its intersection with \(\oplus_b\Lambda_b\) spans this real kernel. Round the difference in a fixed lattice basis of that kernel. It gives an integral decomposition \(x=\sum_b z_b'\) with bounded changes \(\|z_b'-z_b\|\le C_0\), independent of \(x,\ell\). The individual \(\frac12 Z_{b,\ell}\) contain ordinary balls in their respective cyclic spaces of radius at least \(c_b\ell\): by (6) they contain a ball after their own graded scaling, whose inverse stretches in every direction by at least a constant times \(\ell\). Thus for large \(\ell\) all \(z_b'\in Z_{b,\ell}\). Lift \(\theta_{b,\ell}+z'_b\) independently by the preceding rounding. Their sum is in the wide trajectory. This argument does not require a simultaneous convolution kernel for overlapping cyclic spaces.

The global scaling \(L_\ell\) sends \(\sum_b\frac12 Z_{b,\ell}\) to a body containing a fixed-radius ball, by (6) for all the generators with \(S\) and with the common prefix \(\max_b d_b\) removed. In particular there is a fixed \(\rho_0>0\) such that the stepped wide trajectory contains
\[
    \theta_\ell+\bigl(\Lambda_S\cap L_\ell^{-1}(\rho_0\mathbb B)\bigr)
       \quad(\ell\ \text{sufficiently large}).
       \tag{7}
\]
The source lattice \(\Lambda_S\) is a full sublattice of \(\Lambda\). The image \(U\Lambda_S\) also lies in \(\Lambda\) and has finite index. Fix a positive integer \(q\) such that \(q\Lambda\subset U\Lambda_S\).

A first fixed number of time slots can realize every class of \(\Lambda/q\Lambda\) with original letters. Choose a finite generating list \(g_\nu=T^{j_\nu}b_\nu\) for \(\Lambda\). On the finite quotient \(T\) is a permutation of finite order \(p\). For each generator choose \(q-1\) distinct nonnegative times congruent to \(j_\nu\pmod p\), disjoint over all chosen positions, and use the symbol \(b_\nu\) at any desired number of its positions. Because every integer coefficient may be reduced modulo \(q\), this represents every class. Pick \(r_0\) beyond these times and let all unused slots be zero. If \(q=1\) there is only the zero class and no slots are required. This fixed prefix can be regarded as a finite table of representatives \(w_\gamma\in\Lambda\), all of bounded norm.

Start the Prouhet reserve immediately after that prefix, at time \(r_0\). Its center is \(z_\ell=T^{r_0}U\theta_\ell\), and its reachable corrections include every vector \(v\in q\Lambda\cap L_\ell^{-1}(\rho\mathbb B)\) for some fixed \(\rho>0\) and all large \(\ell\). To see this, \(q\Lambda\subset T^{r_0}U\Lambda_S\) because \(T\Lambda=\Lambda\). The invertible map \(T^{r_0}U\) and its inverse preserve all \(W_k\). In these graded coordinates the matrix of either map has no entries from a deeper input layer to a shallower output layer, so \(L_\ell(T^{r_0}U)^{\pm1}L_\ell^{-1}\) have uniformly bounded operator norm: an entry from depth \(i\) to depth \(k\ge i\) is multiplied by \(\ell^{i-k}\). Now apply (7) through the encoding. The center is itself a word observation in the reserved slots, by taking the integer coefficients \(H/2\).

## 4. Filling the interior with an exact word

Fix a sufficiently large real constant \(D_0>0\), to be chosen from the estimates below. In a final length \(n\), reserve first \(r_0\) slots for the fixed representatives and then \(m\ell\) for the correction code, where
\[
            \ell=\lceil D_0n^{\,1-1/e}\rceil,\qquad R=r_0+m\ell .
\]
Here \(R<n\) for large \(n\), and \(e=1\) means a sufficiently large fixed reserve. Denote the continuous image from the remaining slots by \(K_{n,R}=L_n\sum_{R\le j<n}T^j\operatorname{conv}(A)\). Equation (4) shows that removing \(R\) slots changes each unit support value of \(K_n\) by at most \(O(R/n)\). Also \(\|L_n z_\ell\|=O(R/n)\) because this center is an actual observation of letters in the reserved slots. By (5), if \(y\in\Lambda\) and \(L_n y\in K_{-\delta}\) for \(\delta\ge C_1(1+R)/n\) with \(C_1\) fixed and sufficiently large, then
\[
                      L_n(y-z_\ell)\in K_{n,R}.
       \tag{8}
\]
Indeed the inward distance means a support slack of at least \(\delta\) in every unit direction; the removed support and center shift consume at most \(C_1(1+R)/n\). This proves (8) without having to approximate the boundary by particular facets.

Use a vertex of the bounded fibre of a continuous lift in (8), writing one simplex of alphabet probabilities for each remaining time. At most \(\dim V\) times have more than one positive probability. Otherwise take at each of those times a nonzero small transfer of mass between two positive slots. These directions are independent in the parameter space, but their observation changes are dependent in \(V\); a joint nonzero perturbation would stay feasible in both directions, contradicting the vertex property. Round each of the at most \(\dim V\) exceptional simplex choices to one of its allowed letters. With \(y_{\mathrm{main}}\) the resulting word observation, the residual
\[
          \eta=y-z_\ell-y_{\mathrm{main}}\in\Lambda,\qquad
          \|\pi_k\eta\|=O_{T,A}(n^k)\quad(0\le k<e)
       \tag{9}
\]
follows from the level-\(k\) generator bound. There is no cumulative rounding error across the other slots.

Take the prefix representative \(w_\gamma\) for the class of \(\eta\) modulo \(q\Lambda\). The remaining residual \(v=\eta-w_\gamma\) belongs to \(q\Lambda\) and still obeys (9). For each \(k<e\),
\[
       \frac{n^k}{\ell^{k+1}}
         \ \le\ D_0^{-(k+1)}\,n^{(k+1)/e-1}
         \ \le\ D_0^{-(k+1)} .
\]
Choose \(D_0\) large enough to make \(\|L_\ell v\|\le\rho\), and also to exceed the fixed lower length required in (7) when \(e=1\). Thus the correction reserve realizes \(z_\ell+v\). That word, the fixed-prefix representative, and the rounded main word use disjoint slots. Their combined observation is exactly \(y\). Finally \((1+R)/n=O(n^{-1/e})\) for fixed data. This proves the inner inclusion in (2).

All lifts in this argument can be taken rational before rounding (the coefficient simplex and zonotope constraints are rational). The proof is not a claim of a polynomial-time membership test for arbitrary boundary targets, nor does it optimize the length or the construction constants.

## 5. Counting and a two-dimensional calibration

A fundamental parallelepiped of \(L_n\Lambda\) has diameter \(O(1/n)\) and volume \(n^{-J}\operatorname{covol}\Lambda\). Putting one such tile at each attained value in the scaled coordinates shows that their union volume is at most that of \(K+O(1/n)\mathbb B\). Conversely, (2) ensures that these tiles cover \(K_{-O(n^{-1/e})}\): a point in this inner body has its tile representative still in the inner body from (2) after losing at most another \(O(1/n)\). For a fixed convex body with interior, the inner and outer volume changes at thickness \(\delta\) are \(O_K(\delta)\). For example, inscribe a ball of radius \(r>0\) and sandwich the parallel bodies by homothetic copies of ratios \(1\pm\delta/r\) centered there. Dividing the resulting volume bounds by the tile volume proves (3).

In the size-two unipotent Jordan example with alphabet \(0,e_2\), take coordinates (number of ones, sum of their indices). The normalized body has first coordinate \(s\in[0,1]\) and second coordinate between \(s^2/2\) and \(s-s^2/2\) (fill the earliest or latest indices first). Thus \(J=3\), the lattice covolume is one, and the leading constant is \(\int_0^1s(1-s)\,ds=1/6\). This example has exact size \(n+1+(n-1)n(n+1)/6\). Other higher-order examples can have genuine finite boundary holes: with the binary \((X-1)^3\) observation in binomial-jet coordinates \((\sum a_j,\sum j a_j,\sum\binom j2 a_j)\), the length-five lattice point \((1,2,2)\) has the fractional lift \(a_1=2/3,\ a_4=1/3\), but no binary lift. The only index allowed by its first two coordinates in a binary word is 2, which gives third coordinate 1. Full continuous feasibility is not the conclusion of (2).
