# Exact Hausdorff and packing coefficients of repetitive symbolic spaces

## 1. Setting

Let \(d\ge1\), let \(\mathcal A\) be a finite alphabet, and let \(X\) be a nonempty closed shift-invariant subset of \(\mathcal A^{\mathbb Z^d}\). The shift is \((T_vx)(u)=x(u+v)\). Put
\[
 B_n=\{u\in\mathbb Z^d:\|u\|_\infty\le n\},\qquad
 C_n(x)=\{y\in X:y|_{B_n}=x|_{B_n}\}.
\]
Assume linear repetitivity: there is \(K\ge1\) such that for all \(n\ge1\), every legal \(B_n\)-pattern occurs with its center in \(B_{\lceil Kn\rceil}\) in every \(x\in X\). Applying this to translates gives the same condition about any center. Assume strong aperiodicity: \(T_vx\neq x\) for every \(x\in X\) and every \(0\neq v\in\mathbb Z^d\). In a minimal system it is enough to require that no nonzero \(v\) acts as the identity on \(X\), since its fixed set is closed and shift-invariant. The assumptions exclude lower-dimensional periodic directions.

Use the centered prefix ultrametric
\[
 \rho(x,y)=\big(1+\min\{\|u\|_\infty:x(u)\neq y(u)\}\big)^{-1},\quad x\neq y .
\]
Set \(\rho(x,x)=0\). The Hausdorff measure \(\mathcal H^d_\rho\) charges \((\operatorname{diam}_\rho E)^d\) for each set of a cover, without a normalizing factor. The centered packing measure \(\mathcal P^d_{\rho,\mathrm{rad}}\) charges \((2r)^d\) for an open metric ball of radius \(r\). In an ultrametric this nominal cost need not equal the \(d\)-th power of the ball's actual diameter. Specifically, first take the supremum over disjoint open balls centered in the set with radii tending uniformly to zero (the packing premeasure), then take the infimum of sums of premeasures over countable covers (the packing outer measure). We do not use a packing defined by the actual diameters of the open balls.

Let \(\mu\) be an invariant ergodic Borel probability measure on \(X\), and set
\[
 M=\limsup_{n\to\infty}\ \max_{C\text{ at level }n} n^d\mu(C),\qquad
 b=\liminf_{n\to\infty}\ \min_{C\text{ at level }n} n^d\mu(C).
\]
The maxima and minima are over the nonempty cylinders.

**Theorem.** The constants satisfy \(0<b\le M<\infty\), and for every Borel \(E\subseteq X\),
\[
             \mathcal H^d_\rho(E)=\mu(E)/M,\qquad
             \mathcal P^d_{\rho,\mathrm{rad}}(E)=2^d\mu(E)/b.              \tag{1}
\]
The underlying typical upper and lower limits are \(M\) and \(b\), respectively, for \(n^d\mu(C_n(x))\). In particular, the normalized Hausdorff law agrees with the invariant probability. Unique ergodicity itself is classical; we recover it as a consequence rather than use it in the proof.

The coefficients depend on *synchronized* extremal frequencies, not just on the Hausdorff or packing sizes of coordinate factors. Section 5 gives an exact example in \(\mathbb Z^2\) where two individually identical coefficients do not multiply.

## 2. Repulsion and typical extremal densities

First, no legal \(B_n\)-pattern can occur twice in one configuration at centers whose displacement \(v\neq0\) has \(\lceil K\|v\|_\infty\rceil\le n\). After one occurrence is shifted to the origin, repetition at \(v\) gives \(x(u)=x(u+v)\) for every \(u\in B_n\); the other site is in the translated patch, even if it is outside \(B_n\). By aperiodicity there exists a legal \(B_{\|v\|_\infty}\)-pattern that differs at 0 and \(v\). Linear repetitivity places this smaller pattern at a center \(u\in B_{\lceil K\|v\|_\infty\rceil}\), contradicting the equality. This is the repulsion estimate used below.

For a fixed legal \(B_n\)-cylinder \(C\), linear repetitivity implies \(X=\bigcup_{v\in B_{\lceil Kn\rceil}}T_v C\), because that ball is symmetric. Thus invariant probability gives \(\mu(C)\ge c n^{-d}\) with \(c>0\) independent of \(C,n\). By repulsion the sets \(T_v C\), \(v\in B_{\lfloor\epsilon n\rfloor}\), are disjoint for all large \(n\) whenever \(0<\epsilon<1/(3K)\). Indeed membership of one \(x\) in two such translates creates two occurrences at centers of distance at most \(2\epsilon n\). Thus \(\mu(C)\le C' n^{-d}\), uniformly, increasing the constant for finitely many small \(n\). Consequently \(0<b\le M<\infty\), and \(\mu\) is nonatomic with full support.

Write \(G^+(x)=\limsup_n n^d\mu(C_n(x))\) and \(G^-(x)=\liminf_n n^d\mu(C_n(x))\). For \(h=\|v\|_\infty\) and \(n\ge h\) we have the two inclusions
\[
             C_{n+h}(T_vx)\subseteq T_vC_n(x)\subseteq C_{n-h}(T_vx).     \tag{2}
\]
For example, knowing the coordinates of \(T_vx\) on \(B_{n+h}\) includes all the coordinates needed to know \(x|_{B_n}\), while agreement of two configurations on \(B_n\) implies agreement of their translates on \(B_{n-h}\). Taking invariant masses and using \((n\pm h)^d/n^d\to1\) shows that both \(G^\pm\) are invariant under \(T_v\). They are almost everywhere constant by ergodicity, with \(G^+\le M\) and \(G^-\ge b\).

Choose a subsequence of depths with a maximizing cylinder \(C\) such that \(n^d\mu(C)\to M\). For \(v\in B_{\lfloor\epsilon n\rfloor}\) and \(y\in T_vC\), the last containment in (2) gives
\(\mu(C_{n-\lfloor\epsilon n\rfloor}(y))\ge\mu(C)\).
The union of these disjoint translates has mass at least a fixed positive constant depending on \(\epsilon\), from the uniform lower mass bound and the \(\asymp(\epsilon n)^d\) translates. Its limsup along the chosen depths has at least that mass (every tail union contains its members). On the limsup \(G^+(y)\ge(1-\epsilon)^d M\). The almost everywhere invariant constant therefore has that lower bound, and \(\epsilon\downarrow0\) proves \(G^+=M\) almost everywhere.

Choose in the same way a subsequence of minimizing cylinders with \(n^d\mu(C)\to b\). For every \(y\in T_vC\) with \(v\) in the same small ball of translations, the first containment in (2) gives \(\mu(C_{n+\lfloor\epsilon n\rfloor}(y))\le\mu(C)\). The same disjoint-union argument produces a positive-measure set with \(G^-\le(1+\epsilon)^d b\). Thus \(G^-=b\) almost everywhere. The two directions use different depth shifts, so the min calculation does not rely on replacing a cylinder by its forward suffix with the wrong inequality.

## 3. From the upper density to exact Hausdorff measure

Any set \(E\subseteq X\) of positive \(\rho\)-diameter \(1/(m+1)\) has all its points agreeing on \(B_{m-1}\), and some pair disagrees at radius \(m\). The least disagreement radius among pairs exists, since all radii are nonnegative integers. Thus it is contained in a level-\((m-1)\) cylinder of **exactly** that diameter. Cases \(m=0\) occur only at coarse scales and can be ignored for the limiting measure. When a cylinder stays the same for multiple levels, its first splitting radius is the radius determining its diameter, not its originally assigned level.

Consequently for any cover of \(E\) by sets of sufficiently small diameter, enlarge every nonsingleton to a cylinder at the level immediately before its first split, preserving each diameter. The global upper bound defining \(M\) gives the mass of such a cylinder at most \((M+o(1))(\operatorname{diam}_\rho C)^d\): the effective level is \(m-1\) whereas the diameter is \(1/(m+1)\), an asymptotically immaterial shift. Singletons have zero \(\mu\)-mass. Sum over the cover to obtain \(\mathcal H^d_\rho(E)\ge\mu(E)/M\).

We also have \(\mathcal H^d_\rho\ll\mu\). A \(\mu\)-null set has an open neighborhood of arbitrarily small mass. Cover this neighborhood by all its maximal contained cylinders at levels above an arbitrary fixed cutoff. They exist and cover since the cylinders form a clopen basis; distinct maximal cylinders are disjoint because prefix cylinders nest or are disjoint. At level \(n\) the diameter is at most \(1/(n+2)\) and the mass is at least \(c n^{-d}\), so the sum of diameter costs is at most \(c^{-1}\) times the total mass of the neighborhood. Let the depth cutoff tend to infinity and the neighborhood mass to zero.

Conversely, for a \(\mu\)-full set of points \(x\), there are arbitrarily deep \(C_n(x)\) with \(n^d\mu(C_n(x))\ge M-\varepsilon\), by Section 2. Each of these qualifies for \(\mu(C)\ge(M-\varepsilon)(\operatorname{diam}_\rho C)^d\). For a Borel \(E\) choose an open neighborhood \(U\) of nearly its mass; the maximal qualifying cylinders in \(U\) above any cutoff cover all these points of \(E\) and are disjoint. Their summed cost is at most \(\mu(U)/(M-\varepsilon)\). The exceptional null set is \(\mathcal H^d_\rho\)-null by the preceding paragraph. Let the cutoff increase, the neighborhood decrease in mass to \(\mu(E)\), and \(\varepsilon\downarrow0\). This finishes the first equality of (1) for all Borel sets.

In particular the theorem gives the same normalized Hausdorff probability for any ergodic invariant probability measure. Such measures exist by averaging over cubes and ergodic decomposition; since every ergodic invariant probability is the same, the action is uniquely ergodic. The usual strict uniform frequencies conclusions for linearly repetitive symbolic or tiling spaces have a large prior literature; the new assertion here concerns the exact Hausdorff normalization.

## 4. From the lower density to exact centered packing

For clarity, first define a packing at depth cutoff \(N\) to be a disjoint collection of cylinders at depths \(n\ge N\), each meeting the packed set, with cost \(n^{-d}\) per cylinder. If a cylinder stays unchanged at several depths, its labeled depth in the pack is the one used. The depth premeasure is the limit of the suprema as \(N\to\infty\); the depth outer measure is obtained by countable covers. For any \(x\), if \(1/(n+2)<r\le1/(n+1)\), its open ball of radius \(r\) is precisely \(C_n(x)\). Every sufficiently small ball corresponds to a depth in this way, with \(n^d(2r)^d\to2^d\) uniformly; vice versa choose \(r=1/(n+1)\) and any center in the packed set inside the cylinder. Thus both premeasures and the resulting outer measures differ by the exact factor \(2^d\). This use of a radius is why singleton or plateau cylinders do not introduce a redefinition by diameter.

For large \(n\) every level-\(n\) cylinder has mass at least \((b-\varepsilon)n^{-d}\). In any fixed cylinder \(C_0\), a sufficiently deep cylinder meeting \(C_0\) is contained in it. A disjoint depth packing of \(C_0\) therefore has cost at most \(\mu(C_0)/(b-\varepsilon)\) once its cutoff is large. Cover an open neighborhood of a Borel \(E\) by the disjoint maximal contained cylinders and apply this estimate to the premeasure of each. Taking the countable-cover infimum and the mass outer regularity of \(\mu\) gives an upper depth outer bound of \(\mu(E)/(b-\varepsilon)\).

For a lower bound, the almost everywhere lower density from Section 2 means that there are arbitrarily deep \(C_n(x)\) with \(n^d\mu(C_n(x))\le b+\varepsilon\) at each point of a full set. For an arbitrary subset \(A\), choose the maximal qualifying cylinders meeting its good points above any fixed cutoff. They are disjoint, and their union covers \(A\) except for a \(\mu\)-null set. Each can be packed with a center from \(A\), and their total cost is at least \(\mu^*(A)/(b+\varepsilon)\), where \(\mu^*\) is the outer measure of \(\mu\). This remains true of the depth premeasure for each \(A\). Summing this lower bound over any countable cover of \(E\) proves the corresponding bound for the depth outer measure. Let \(\varepsilon\downarrow0\) and convert to nominal-radius costs to prove the second equality in (1). These arguments establish the statement about the resulting measure, not just the value of a packing premeasure on \(X\).

## 5. Explicit failure of multiplicativity

Let \(\varphi=(1+\sqrt5)/2\), and form two Sturmian shifts from the slopes
\[
             \alpha_1=[0;1,1,1,\ldots],\qquad
             \alpha_2=[0;3,1,1,\ldots].
\]
Use the finite-block coding \(w_i(t)=\lfloor t+(i+1)\alpha\rfloor-\lfloor t+i\alpha\rfloor\) and take the two-sided shift closure of the codings. A word of length \(\ell\) corresponds to one of the angular intervals cut by \(0,-\alpha,\ldots,-\ell\alpha\): after shifting the intercept to the start of the word, its first \(j\) letters have sum \(\lfloor t+j\alpha\rfloor-\lfloor t\rfloor\), \(1\le j\le\ell\). Each changes at a different angular cut as \(t\) runs in \([0,1)\); the vectors of sums on different cells are different. Points at cuts do not introduce another legal finite word by taking closure, and they have zero angular mass. Thus word masses are the lengths of these gaps, with the same extremes as for the reflection to the forward cuts \(0,\alpha,\ldots,\ell\alpha\).

Both one-dimensional shifts are linearly repetitive and strongly aperiodic. The usual bounded-type gap bounds give constants \(c,C>0\) such that all angular cells with \(N\) cuts have length between \(c/N\) and \(C/N\). They follow by comparing the first convergent block to its rational mesh and by best approximation. An orbit block of sufficiently many times \(N\) has mesh less than \(c/N\), so it hits the interior of every depth-\(N\) cell for every intercept; the finite union of the corresponding clopen shift events then covers the shift closure as well. This proves linear repetitivity. A block of length \(\ell\) in every configuration has number of 1's within one of \(\ell\alpha\), even on closure, so every configuration has irrational limiting symbol frequency and is aperiodic.

Let \(X_i\) be these two shifts. Define \(X\subseteq(\{0,1\}^2)^{\mathbb Z^2}\) by the arrays whose entry at \((i,j)\) is \((x_i,y_j)\) with \(x\in X_1,y\in X_2\). The square-prefix metric is exactly the maximum of the two axis-prefix metrics on this product: the first difference along one axis can be seen at its own coordinate and zero in the other. Linear repetitivity follows by selecting occurrence centers in both axes independently within their linear radius bounds. A period vector would give a period in each axis for its respective component, so strong aperiodicity also holds. The product of the two angular laws is invariant and by the theorem it is the unique invariant law. An \(n\)-radius square cylinder has probability equal to the product of the probabilities of its two coordinate words of length \(2n+1\). Hence its maximum and minimum probabilities are products at exactly the **same** \(n\).

Here are the exact resulting coefficients. Let \(D=\varphi^3/\sqrt5\), \(b_0=1/\sqrt5\), and \(a=\sqrt5/\varphi\). Then \(1<a<\varphi\), and
\[
 M_1=M_2=D/2,\quad b_1=b_2=b_0/2,\qquad
 M_X=(D/2)^2\max(1/a,a/\varphi),\quad
 b_X=(b_0/2)^2\min(a,\varphi/a).                                          \tag{3}
\]
In particular \(M_X<M_1M_2\) and \(b_X>b_1b_2\). By (1), the Hausdorff measure of the product is strictly greater than the product of the respective Hausdorff measures, and the nominal-radius packing measure is strictly smaller than the product of the packing measures. All these comparisons use the stated cube-prefix metrics on the axes and the product.

To verify (3), denote by \(L_N\) and \(l_N\) the longest and shortest gaps from \(N\) angular cuts, including zero, for a single slope. Write \(q_k\) for its convergent denominators and \(\varepsilon_k=|q_k\alpha-p_k|\). With all sufficiently late partial quotients one, the classical three-gap block formula implies \(L_N=\varepsilon_{k-2}\) for \(q_k\le N<q_{k+1}\): at \(N=q_k\) the preceding longer gap disappears. Best approximation gives \(l_N=\varepsilon_k\) for \(q_k<N\le q_{k+1}\); at \(N=q_k\) the new short pair is not yet available. Also \(q_{k+1}/q_k\to\varphi\) and \(q_k\varepsilon_k\to b_0\). Therefore \(NL_N\) rises proportionally to \(N\) in each block and has asymptotic peaks \(D\) just **before** the denominator cutoffs, while \(Nl_N\) has asymptotic troughs \(b_0\) just **after** them. This also identifies the one-axis constants, since a radius-\(n\) cylinder has word length \(2n+1\) and angular cut count \(N=2n+2\), with \(n/N\to1/2\).

For the synchronization, let \(U_k=q_k^{(1)}\) and \(V_k=q_{k-1}^{(2)}\). The formula \(q_k^{(j)}=A_j F_k+F_{k-1}\) for leading digit \(A_j=1,3\), respectively, gives \(q_k^{(2)}/q_k^{(1)}\to\sqrt5\), where \(F_k\) are the Fibonacci numbers. Thus \(V_k/U_k\to a\) and eventually
\[
                         U_k<V_k<U_{k+1}.
\]
The product \(N^2 L_N^{(1)}L_N^{(2)}\) grows within each interval between resets of either factor. Immediately before \(U_k\) the first factor is at its peak \(D\) while the second is a proportion \(1/a\) of its peak (its next reset is \(V_k\)); immediately before \(V_k\) the second is at its peak and the first is a proportion \(a/\varphi\) of its peak. These exhaust possible asymptotic maxima. For the short gaps, their product minimum is attained at the starts of the intervals of increase. Just after \(U_k\) the first is at \(b_0\) and the other is a factor \(\varphi/a\) above its prior trough at \(V_{k-1}\); just after \(V_k\) the roles reverse with the factor \(a\). These exhaust the possible asymptotic minima. Restricting \(N\) to the even cut counts \(2n+2\) does not affect these values: one may approach each reset from the indicated side within two integer positions, and adjacent resets have a distance of order \(U_k\). Multiplying the constants by \((n/N)^2\to1/4\) proves (3).

The three-gap formula, the repulsion of aperiodic linearly repetitive systems and unique ergodicity are established ingredients. The applications here are the extremal-frequency identification of **both** exact metric measures and the concrete product inequality despite equal one-axis constants. No equality is claimed for other metrics on the same shifts, such as exponential or spectral metrics.
