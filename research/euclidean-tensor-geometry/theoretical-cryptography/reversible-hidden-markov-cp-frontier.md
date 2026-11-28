# Exact one-time reversible lifts and the completely positive cone

Given a finite stochastic matrix, can it be obtained at a single positive time from a reversible continuous-time Markov chain on an enlarged state space, with the hidden state initially independent and in a fixed equilibrium law? This is a one-time forward representation problem. It is different from embedding the visible transition matrix into a semigroup on the visible states, and from reproducing a prescribed law at all times.

Let \(V\) be a finite visible state space of size \(n\), \(P\) a stochastic matrix, and \(\pi\) a prescribed strictly positive probability vector. We require the existence of a finite hidden set \(H\), a strictly positive probability \(w\) on it, and a time-homogeneous finite rate matrix \(Q\) on \(V\times H\), reversible with respect to \(\pi\otimes w\). At time zero, given visible \(x\), the hidden state is drawn independently from \(w\); at time one read only the visible state. A positive time other than one can be absorbed into \(Q\). Thus the required matrix is \(P=J^*e^QJ\), where \(Jf(x,h)=f(x)\) is the isometric embedding from \(L^2(\pi)\) into \(L^2(\pi\otimes w)\), and \(J^*\) averages over \(w\). There is no reset during the run.

Write \(D_\pi=\operatorname{diag}\pi\), \(K=D_\pi P\), and let \(\mathrm{CP}_n\) be the cone of symmetric matrices \(\sum_\ell b_\ell b_\ell^{\mathsf T}\) with \(b_\ell\ge0\). Its interior is in the space of all symmetric matrices. No relation to completely positive maps on matrix algebras is meant.

**Classification.**
1. If the hidden generator may be reducible, such a lift exists if and only if \(K-cD_\pi\in\mathrm{CP}_n\) for some \(c>0\).
2. If the hidden generator must be irreducible, such a lift exists if and only if \(K\in\operatorname{int}\mathrm{CP}_n\).
3. If a fixed reversible lift has visible transitions \(P\) at time one and \(P^2\) at time two, then the hidden layer is unnecessary: \(P\) is itself reversibly embeddable on \(V\). More generally, for this lift write \(\Delta=\|J^*e^{2Q}J-P^2\|\) in \(L^2(\pi)\) and \(\tau=\lambda_{\min}(e^Q)\). There is a reversible visible generator \(Q_0\) with
   \[
                              \|P-e^{Q_0}\|\le \Delta/(2\tau^2).
   \]
4. Every specified finite wrapped Gaussian heat matrix, normalized as below, has such an irreducible lift. For a cyclic convolution on \(q\) sites there is a translation-invariant lift with at most \(q(\lfloor q/2\rfloor+1)\) hidden states per visible site. This holds also for the wrapped Gaussian channels that are not embeddable on the original finite space. Conversely, there is a five-state positive, symmetric stochastic, positive definite and completely positive matrix that admits no reversible lift at all.

The conditions in 1–2 imply detailed balance for \(P\). The general construction uses at most \(1+n(r-1)\) hidden states per site if the completely positive residual used in the proof has a factorization with \(r\) nonzero columns. One can always take \(r\le n(n+1)/2\). These are cardinality bounds, not an efficient algorithm to decide completely positive membership or to find an exact factorization.

For same-state reversible embeddability see [Jia](https://arxiv.org/abs/1605.03502) and [Baake–Baake–Sumner](https://arxiv.org/abs/2511.22800). For complete positivity as a necessary mirrored-law condition see [Petkov, §§2–3](https://hexagonmath.org/pdf/2611.00658v1); that work concerns full stationary observed laws and explicitly finds further compatibility obstructions. A single two-time joint distribution, with no other lag prescribed, has the different exact frontier here. The results on hidden states under time-inhomogeneous approximate implementations in [Owen–Kolchinsky–Wolpert](https://artemyk.github.io/assets/pdf/papers/Owen%20et%20al_2018_Number%20of%20hidden%20states%20needed%20to%20physically%20implement%20a%20given%20conditional.pdf) are also a different model.

## 1. Necessity from the equilibrium half step

Set \(S=D_\pi^{1/2}PD_\pi^{-1/2}\), and use all the Hilbert spaces in Euclidean coordinates by multiplying by the positive square roots of the equilibrium probabilities. The isometry \(J\) becomes the matrix \(C\) whose row \((x,h)\) has \(\sqrt{w_h}\) in column \(x\) only. Reversibility makes the enlarged rate matrix self-adjoint in these coordinates, and its exponential \(T\) is symmetric positive definite and entrywise nonnegative. Now
\[
                    S=C^{\mathsf T}TC=(T^{1/2}C)^{\mathsf T}(T^{1/2}C).
\]
Here \(T^{1/2}\) is the Markov half step in Euclidean coordinates, with the same nonnegative entries up to positive similarity scaling. This proves complete positivity, not just positive definiteness.

For a communication component \(B\) of the enlarged chain, let \(V_B\) be the set of visible labels appearing in \(B\). Reversibility with positive stationary probabilities makes these components closed. Within \(B\) the half step is entrywise strictly positive, since each path of positive rates can occur at a positive time. It is also invertible. Therefore the restriction of \(T^{1/2}C\) to those rows and to columns \(V_B\) is strictly positive and has full column rank: before the invertible half step its columns have disjoint, nonempty supports. Its Gram \(S_B\) belongs to \(\operatorname{int}\mathrm{CP}_{|V_B|}\). For completeness, a finite Gram of strictly positive vectors with full span is interior: if \(M=BB^{\mathsf T}\) for a strictly positive rectangular \(B\) of full row rank, perturb to \(M+E\succ0\) via
\[
             B'=(M+E)^{1/2} M^{-1/2} B .
\]
For small \(E\) all entries remain positive, and \(B'B'^{\mathsf T}=M+E\). This is a special case of the known interior criteria, e.g. [Dür–Still](https://emis.de/ft/34465).

If the hidden chain is irreducible, there is one component and \(S\) itself is interior. Otherwise write \(S\) as the sum of the \(S_B\)'s on their visible supports. For each \(B\), subtract a sufficiently small \(c_B I_{V_B}\), still inside its completely positive cone. Summing gives a completely positive matrix after a positive diagonal has been subtracted from \(S\). Since every visible label appears, the subtracted diagonal dominates \(cI\) for some \(c>0\), and any nonnegative leftover diagonal can be added back. Thus \(S-cI\in\mathrm{CP}_n\). Positive diagonal congruence maps the cone and its interior bijectively to themselves, turning the preceding conditions on \(S\) into those on \(K\).

## 2. Sufficiency with a deterministic hidden label and two refresh rates

Suppose first that a matrix \(B\) is completely positive and has row sums \(\pi\), and express it as
\[
             B=\sum_{\ell=1}^r b_\ell b_\ell^{\mathsf T},
       \qquad s_\ell=\sum_x b_\ell(x)>0 .
\]
The numbers \(w_\ell(x)=s_\ell b_\ell(x)/\pi(x)\) sum to one for each \(x\). There is a single common finite probability space \(H\) with a deterministic label function \(\ell(x,h)\) having these conditional probabilities when \(h\sim w\): partition \([0,1]\) into the successive intervals of lengths \(w_\ell(x)\) for each \(x\), then take the common refinement over \(x\). Use the lengths of its nonempty atoms as the probabilities \(w_h\). There are at most \(1+n(r-1)\) atoms.

Under the equilibrium \(\pi\otimes w\), the mass of label \(\ell\) is \(s_\ell^2\) and the conditional law of the visible state given that label is \(b_\ell(x)/s_\ell\). Let \(\Pi\) be the stochastic matrix on \(V\times H\) that refreshes the whole state from equilibrium conditioned on its current label. It is the orthogonal projection onto functions of that label, as well as a reversible stochastic matrix, and
\[
                           J^*\Pi J=D_\pi^{-1}B .                        \tag{1}
\]
Indeed the two visible-label weights in its joint law multiply to \(b_\ell(x)b_\ell(y)\). Let \(U\) be global refresh from \(\pi\otimes w\), the orthogonal projection onto constants. Then \(\Pi U=U\Pi=U\). For \(a,b\ge0\),
\[
 Q=a(\Pi-I)+b(U-I),\qquad
 e^Q=cI+(1-c-d)\Pi+dU,\qquad
 c=e^{-(a+b)},\quad d=1-e^{-b}.                                        \tag{2}
\]
This follows by writing the three simultaneous projections on constants, functions of the label of mean zero, and the orthogonal complement. \(Q\) is a reversible rate matrix, and is irreducible if \(b>0\).

For the reducible assertion take \(0<c<1\) with \(K-cD_\pi\in\mathrm{CP}_n\), which can always be arranged by decreasing \(c\), set \(d=0\), and put \(B=(K-cD_\pi)/(1-c)\). It has the required row sums. For the irreducible assertion take sufficiently small \(c,d>0\), \(c+d<1\), such that \(K-cD_\pi-d\pi\pi^{\mathsf T}\) is still completely positive; the interior condition allows it. Set \(B=(K-cD_\pi-d\pi\pi^{\mathsf T})/(1-c-d)\). In both cases choose \(a=\log((1-d)/c)>0\), \(b=-\log(1-d)\). Equations (1)–(2) give exactly the prescribed \(P\). Conic Carathéodory in the symmetric matrix space gives the claimed bound on \(r\).

In the translation-invariant case \(V=G\) for a finite abelian group, \(\pi\) is uniform and the residual can be chosen translation invariant. The cone of invariant completely positive matrices is generated by the translation averages of \(b b^{\mathsf T}\), \(b\ge0\), since averaging any finite decomposition does not change the matrix. One can restrict to at most \(r\) such orbits of columns, where \(r\) is the dimension of the real symmetric invariant matrix space; on a cyclic \(q\)-group \(r=\lfloor q/2\rfloor+1\) by symmetry under inversion. Write
\[
        B=\frac{1}{|G|}\sum_{\ell=1}^r\sum_{g\in G}
                     (T_g b_\ell)(T_g b_\ell)^{\mathsf T},
       \qquad (T_g b_\ell)(x)=b_\ell(x-g).
\]
The labels are now \((\ell,g)\). Instead of a common interval refinement, use hidden states \((\ell,z)\) of mass \(s_\ell b_\ell(-z)\) (omit zeros), and let their label at visible \(x\) be \((\ell,x+z)\). The hidden masses sum to \(\sum_\ell s_\ell^2=\sum_{x,y}B_{xy}=1\). This realizes the correct conditional label weights from the averaged factors, since the visible marginal is uniform. Translations of the visible coordinate add the same shift to the label's second coordinate, so both refresh matrices commute with them. This gives the \(q r\) bound.

## 3. Two lags detect the non-Markovian compression

In the relevant Hilbert spaces let \(T=e^Q\) and write the orthogonal splitting \(\operatorname{im}J\oplus(\operatorname{im}J)^\perp\) as
\[
             T=\begin{pmatrix}A&B^*\\B&D\end{pmatrix},
        \quad A=P,\quad J^*T^2J-A^2=B^*B .                              \tag{3}
\]
The identity identifies \(A\) with the operator on \(L^2(\pi)\). Thus two matching lags imply \(B=0\), and \(\operatorname{im}J\) is invariant under both \(T\) and \(\log T=Q\). The compression \(Q_0=J^*QJ\) is always a reversible rate matrix: for \(x\ne y\) its entry is the \(w\)-average of the total rate to the visible fiber \(y\), so nonnegative, and the rows sum to zero. In the invariant case \(e^{Q_0}=P\).

For the quantitative estimate write \(\tau=\lambda_{\min}(T)>0\). For \(t\ge0\) the difference of the compressed inverse of \(T+tI\) and \((A+tI)^{-1}\) is positive semidefinite, and the Schur complement and resolvent identity give
\[
\begin{split}
 J^*(T+tI)^{-1}J-(A+tI)^{-1}
   &=J^*(T+tI)^{-1}J\,B^*(D+tI)^{-1}B\,(A+tI)^{-1},\\
 \left\|J^*(T+tI)^{-1}J-(A+tI)^{-1}\right\|
   &\le \frac{\|B\|^2}{(\tau+t)^3}.
\end{split}
\]
Here the notation places \(\operatorname{im}J\) and its complement in Euclidean isometric coordinates, and all inverse factors have norm at most \(1/(\tau+t)\). Integrating the resolvent formula for logarithms gives
\(\|\log A-Q_0\|\le \|B\|^2/(2\tau^2)\). Both generators \(\log A\) and \(Q_0\) are self-adjoint nonpositive, so the exponential difference has norm at most the generator difference, by integrating \(e^{(1-s)\log A}(\log A-Q_0)e^{sQ_0}\). Use (3) to conclude. In particular, if \(\|Q\|\le R\), the two-lag discrepancy is at least \(2e^{-2R}\) times the distance from \(P\) to the set of reversibly embeddable visible matrices in this norm.

## 4. Heat and a strict finite obstruction

On a flat torus with normalized Haar measure, let \(p_t\) be the ordinary heat density with Fourier coefficients \(e^{-\pi t|k|^2}\), \(t>0\). Take any finite distinct sample sites \(x_i\) and any strictly positive site weights \(u_i\). The stochastic matrix
\[
    P_{ij}=\frac{p_t(x_i-x_j)u_j}{\sum_k p_t(x_i-x_k)u_k}
\]
is reversible with \(\pi_i\) proportional to \(u_i\sum_k p_t(x_i-x_k)u_k\). Thus \(K\) is a positive scalar times a diagonal congruence of the Gram of \(p_{t/2}(x_i-z)\) over the Haar coordinate \(z\). These feature vectors are uniformly strictly positive and bounded on the compact torus. The Gram is positive definite: its quadratic form is a sum of positive Fourier weights times the squared Fourier coefficients of the signed measure supported on the distinct sites. If all those coefficients vanish the measure is zero, by uniqueness of Fourier coefficients on the torus. The Gram is interior CP: integrals of nonnegative rank-one forms are completely positive (approximate by finite sums and use closedness of the cone), and the same near-identity square-root perturbation as in Section 1 preserves positivity uniformly for all these features. Therefore the theorem gives the exact irreducible lift.

For equally weighted sites on a finite cyclic grid this includes the usual discrete Gaussian summed over all integers in each residue class, and the construction is translation invariant. In particular the contrast with the fixed [same-state nonembedding theorem](finite-gaussian-markov-embedding.md) is not a contradiction. For cyclic modulus at least four, that theorem rules out a Markov generator on the visible space even without reversibility; the exact hidden lift here matches one lag and **cannot** at a second lag match the square of the first.

To see why complete positivity without diagonal slack is insufficient, on \(V=\mathbb Z/5\) take the symmetric circulant matrix whose first row is \((6,4,1,1,4)/16\). It is stochastic, positive definite and completely positive: it is \(1/16\) times the Gram convolution of the shifts of the nonnegative vector \(v=(1,2,1,0,0)\), whose Fourier values \((1+\zeta)^2\) for fifth roots \(\zeta\) are all nonzero. But the Horn matrix \(H=\mathbf1\mathbf1^{\mathsf T}-2A(C_5)\) is copositive, and \(v^{\mathsf T}Hv=0\), as for every shift. To see copositivity, on the probability simplex the maximum of \(\sum_{ij\in E(C_5)}x_i x_j\) is at most \(1/4\): choose a maximizer with smallest support, and for any two nonadjacent positive coordinates, consolidate their mass in one of them without decreasing the objective (it is affine along that transfer). The support must thus be a clique of size at most two. Consequently \(x^{\mathsf T}Hx\ge0\) for every nonnegative \(x\). Its pairing with this stochastic matrix is zero, whereas \(\operatorname{tr}H=5>0\); subtracting any positive multiple of the identity yields a negative pairing, impossible for a completely positive matrix. This disproves existence even for a reducible hidden chain with equilibrium initialization. For the general history of this copositive witness compare [Hall–Newman](https://doi.org/10.1017/S0305004100036951).

All statements concern completely specified finite forward matrices, one fixed physical time, independent equilibrium initialization of the hidden component, and the named conditions on reversibility. They do not provide an inference procedure from data, an evaluation of any implementation, or a cryptographic conclusion.
