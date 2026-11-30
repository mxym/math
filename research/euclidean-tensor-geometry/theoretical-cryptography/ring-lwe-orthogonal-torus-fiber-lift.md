# When a coarser Ring-LWE response torus can be lifted with its continuous noise

[Peikert–Pepin, Theorems 4.4 and 4.7](https://web.eecs.umich.edu/~cpeikert/pubs/structured-lwe.pdf) allow an exact projection to a coarser response torus with the same underlying error, and give a reversible case using a discrete error on the appropriate grid. For **continuous** diagonal Gaussian noise on an orthogonal fine lattice, there is a different classical reverse comparison. Uniform lifting on the finite fiber can be certified by a single sum over the affected axes, even if the fibers are very large or correlate all those axes. This gives both a sufficient and a necessary accuracy scale for a lift that retains the coarse point and preserves the full Haar null. Its bit implementation on a compatible mesh uses no shifted Gaussian evaluation or conditional lattice Gaussian sampler.

These are fully specified forward laws and a public coordinate operation. In particular they do not say that arbitrary coarsening can be reversed, supply any decision/search oracle, or remove a later quantum step.

## 1. The finite cover and the exact cost criterion

Let $\Lambda\subseteq\Lambda'$ be full lattices in $\mathbb R^n$ and give a basis of $\Lambda$ with mutually orthogonal vectors of lengths $\ell_i$. Normalize to these basis coordinates, so the fine torus is $\mathbb T^n$. The coarse projection $\pi:\mathbb R^n/\Lambda\to\mathbb R^n/\Lambda'$ has kernel
\[
                   H=\Lambda'/\Lambda\ \subseteq\ \mathbb T^n.
\]
It is a finite subgroup, not assumed diagonal in the orthogonal coordinates. Let $J$ be the axes on which its projection is nontrivial. Given a diagonal continuous noise with widths $s_i>0$ along those axes and all other axes, put
\[
                b_i=\exp(-\pi s_i^2/\ell_i^2),\qquad
                S=\sum_{i\in J}b_i^2 .
\]
Let $P_c$ be the law of the wrapped fine-torus noise with any stipulated shift $c$. The Gaussian density convention is $\exp(-\pi x_i^2/s_i^2)$, not variance $s_i^2$.

A lift will be called a **Haar-preserving section** if it returns a point in the input coarse fiber almost surely and sends the full coarse Haar law to the full fine Haar law. It is unique up to a Haar-null set: if the output is fine Haar, its joint law with the coarse input is determined by projecting that fine Haar variable, whose conditional law is uniform over the fiber. In particular the kernel $K$ simply adds a uniform element of $H$ to any lift of the given coarse point. Neither the choice of representative nor the law accesses $c$. For all $c$, the TV error
\[
                     D=\operatorname{TV}(P_c,K\pi_*P_c)
\]
is the same, and
\[
          \frac1{40}\min(1,\sqrt S)\ \le D\le\
                        \min(1,3\sqrt S).                    \tag{1}
\]
These inequalities are for any finite subgroup $H$, not just a product subgroup. They do not constrain kernels that are allowed to alter the coarse point or change the Haar reference. If $S=0$, the subgroup is trivial and $D=0$.

For the proof it suffices to take $c=0$, because the lift acts on densities by the translation average $A_H$ over $H$, commuting with any shift. The noise density in normalized coordinates is a product of the circle densities
\[
             p_i(x)=\sum_{a\in\mathbb Z} b_i^{a^2} e^{2\pi i a x}.
\tag{2}
\]
This is ordinary Gaussian Poisson summation. The inactive coordinates are identical independent factors in $P_0$ and in $A_H P_0$, so discard them. Let $U$ be Haar on the remaining axes. For $S\le 1/8$ the $\chi^2$ divergence of their product from $U$ satisfies
\[
 \begin{split}
 1+\chi^2 &=\prod_{i\in J}\left(1+2\sum_{a\ge1} b_i^{2a^2}\right),\\
 \chi^2&\le \exp((16/7)S)-1\le 4S .
 \end{split}
\]
The first upper bound uses $\sum_{a\ge1}b_i^{2a^2}\le b_i^2/(1-b_i^2)$, the second holds for $S\le1/8$. The triangle inequality and the contraction of $A_H$ (which fixes $U$) give $D\le2\operatorname{TV}(P_0,U)\le\sqrt{\chi^2}$. With $D\le1$ at larger $S$ this proves the upper bound in (1).

For the lower bound, the average over $f\in H$ of $|1-e^{2\pi i f_i}|^2$ is $2$ on a nontrivial coordinate. Therefore some $f$ satisfies
\[
 T:=\sum_{i\in J}\delta_i^2\ge S/2,\qquad
                        \delta_i=b_i |1-e^{2\pi i f_i}|/2.
\]
Since $A_H P_0$ is invariant under translation by $f$, the triangle inequality gives $\operatorname{TV}(P_0,\tau_f P_0)\le2D$. To bound that distance, one can test two **known** product distributions by the elementary moment comparison below. Independently in each coordinate use a binary experiment with conditional mean $\cos(2\pi x_i-\arg(1-e^{2\pi i f_i}))$ when $\delta_i>0$, and unbiased otherwise. Its expectations under the two laws are $+\delta_i$ and $-\delta_i$, by (2); the projection of the sum of the two complex means on their difference is zero. Thus it suffices by TV contraction to bound the distance between product signs of means $\pm\delta_i$.

Relative to independent fair signs $X_i$, the two product densities are $\prod_i(1\pm\delta_i X_i)$. Half their difference is its first linear part $\sum_i\delta_i X_i$ plus odd degrees at least three. The linear part has second moment $T$ and fourth moment at most $3T^2$, giving $L^1$ norm at least $\sqrt{T/3}$ by interpolation. By orthogonality of sign characters, the remainder has $L^2$ norm at most $\sqrt{\sum_{j\ge3}T^j/j!}\le T^{3/2}e^{T/2}$. Therefore for $T\le1/16$ the product-sign TV is at least $\frac12\sqrt T$. At larger $T$, either a single $\delta_i^2\ge1/32$ gives a constant lower bound, or a subset of the coordinates has squared sum in $[1/32,1/16]$ and gives that bound by the small case. In all cases the product-sign TV is at least $(1/12)\min(1,\sqrt T)$. The preceding factor two and $T\ge S/2$ establish (1).

## 2. Leading constant and why the group can matter at nonvanishing error

At $S\to0$, uniformly in the size and geometry of $H$, one has
\[
        D=\mathbb E\left|\sum_{i\in J}b_i\cos(2\pi U_i)\right|+O(S),
\tag{3}
\]
where the $U_i$ are independent uniform angles. Indeed the first harmonic sum of the product density minus one is $2\sum_{i\in J}b_i\cos(2\pi x_i)$. The projection $A_H$ annihilates each of those harmonics, by the nontrivial coordinate action. The Fourier tail after subtracting the first harmonic has $L^2$ norm $O(S)$: its square is the product expression for $\chi^2$ in Section 1 minus $2S$. Cross terms there contribute $O(S^2)$ and the single-coordinate harmonics of order at least two contribute $O(\sum_i b_i^8)$. Applying $1-A_H$ and taking $L^1$ gives (3). If $\max_{i\in J} b_i^2=o(S)$, the independent bounded cosine summands satisfy the triangular-array CLT after variance normalization, and their normalized absolute values are uniformly integrable by the bounded second moment. Consequently $D\sim \sqrt{S/\pi}$ in that regime. A single active axis instead has $D\sim (2/\pi)b_i$.

The total $S$ alone does not generally give the **exact** constant-distance limit. For example, suppose the finite group $H$ is fixed along a family of covers, with possibly different embeddings in each fine torus, $\max_{i\in J} b_i\to0$, and $S\to v>0$. Let $\chi_i(f)=e^{2\pi i f_i}$ be its coordinate characters. Assume
\[
               \sum_{i:\chi_i=\chi}b_i^2\ \longrightarrow\
                               v_\chi
\]
for every nontrivial character $\chi$. For a real centered Gaussian vector $G=(G_f)_{f\in H}$ define
\[
 \operatorname{Cov}(G_f,G_g)=2\sum_{\chi\ne1} v_\chi\,
                                       \Re\chi(f-g).
\]
Then
\[
          D\ \longrightarrow\
          \frac12\,\mathbb E\left|e^{G_0-v}
                       -\frac1{|H|}\sum_{f\in H}e^{G_f-v}\right| .
\tag{4}
\]
To verify this, evaluate all translated product densities at a Haar point. The logarithm of (2) at shifted angle is $2b_i\cos-2b_i^2\cos^2+O(b_i^3)$ uniformly in the angle for small $b_i$. The quadratic term summed over coordinates has mean $-S$ and fluctuations vanishing in $L^2$ because $\sum_i b_i^4\to0$. The linear term converges jointly by the CLT with precisely the displayed covariance, and $\sum_i b_i^3\to0$. Each translated density has uniformly bounded $L^2$ norm by (2) and bounded $S$, so the expectation in (4) follows by uniform integrability. This does not assert a fixed-group profile uniformly over growing groups. For the order-two diagonal flip on many active coordinates, $G_f=-G_0$ at the nonidentity element and (4) equals $\Phi(\sqrt{2v})-1/2$; thus even broadly noisy fibers can have nontrivial dependence at fixed $v$.

The whole-batch criterion follows directly without multiplying a per-row TV bound. For independent Gaussian row noises with fixed widths (and arbitrary fixed shifts), apply (1) on the product fine torus with subgroup $H$ in each row separately: the sum $S$ is replaced by $S_{\rm batch}=\sum_{\rm rows}S_{\rm row}$. In particular identical widths cost on the order of $\sqrt{\ell S}$ for $\ell$ rows in the vanishing regime, not $\ell\sqrt S$. If a shared width or other declared latent variable makes the rows independent **conditional** on it, the upper bound may be averaged over the latent variable, and the two-sided statement applies conditionally, or to the joint experiment with that variable retained. It is not a lower bound for all experiments in which it has been integrated out. No extra independent observation is created.

## 3. Given-data bit cost and the order interface

The axes in $J$ are recognized by testing which rows of the basis of $\Lambda'$ in $\Lambda$ coordinates have a nonintegral entry. For exact rational chart data and specified width squares, the sum in (1) is evaluated to absolute precision $2^{-P}$ in polynomial bit time: compute the rational squared-width ratios and approximate the bounded exponential (large exponents may be clipped at the requested error). Sampling a uniform element of $H$ uses the additive Smith quotient of the two supplied lattices, together with uniformly random integer indices in ranges of binary length $O(\log |H|)$, not enumeration of fibers. Thus it needs no conditional density or shifted discrete Gaussian. A fair-bit cap can give any requested failure budget, charged separately. The algebraic data and operations can be expressed in supplied quotient coordinates.

For an exact finite readout, take a common fine cell lattice $D=(1/M)\Lambda'$ with $M$ a positive integer, use the same fundamental cell shape on both tori, and retain its cell index. Both lattices and all fiber shifts lie in $D$. Thus recording these cells commutes with uniform fiber lifting: the finite fibers are translates of the same group $\Lambda'/\Lambda$. The lift sends uniform coarse cells to uniform **full** fine cells, not to a restricted signal-induced subset. If shifts lie in $(1/q)\Lambda$, take $q\mid M$ to commute with them too. The upper TV bounds transfer to this common readout by data processing; the continuous lower bounds need not persist after coarse readout. There is no claim about TV closeness of a discrete mesh distribution to an unquantized continuous variable.

For a concrete Ring-LWE comparison, fix a dyadic cyclotomic field and take the fine response lattice $\Lambda=R^\vee$ for its full integer ring $R$. The trace-dual power basis is orthogonal in the canonical norm (each squared length $1/[K:\mathbb Q]$). For any integer $c\ge2$ set $O=\mathbb Z+cR$; in those dual coordinates $O^\vee$ has integral first coordinate and all other coordinates in $c^{-1}\mathbb Z$. With $q$ coprime to $c$, this order change has the required coprime conductor condition: the conductor contains $cR$ and $c\mathbb Z+q\mathbb Z=\mathbb Z$. Thus the coarse response lattice $O^\vee$ occurs in the cited Peikert–Pepin framework, after the usual rescaling of the response by $1/q$. Even more generally, any supplied intermediate lattice
\[
                         R^\vee\subseteq B'\subseteq O^\vee
\]
is a fractional $O$-ideal: $cR$ maps $O^\vee$ into $R^\vee$ (equivalently, $O^\vee\subseteq c^{-1}R^\vee$), and integer multiplication preserves $B'$. This gives the cover in their changing-lattice interface, keeping the finite label modules compatible at the coprime modulus. The finite index is supported at primes of $c$; inclusions modulo $q$ are isomorphisms since multiplication by $q$ is invertible on the finite quotient. Any subgroup between the stated lattices, including a correlated subgroup in the last coordinates, can be given this way. The scalar criterion then depends on the axes actually affected by the cover, not on the product of *all* first harmonics or on the index. If some inactive axes are very narrow the fine response itself can be very far from Haar even when the lift error is negligible.

For spherical dyadic width $s$ and $j$ active axes, the single-row sum is exactly $j\exp(-2\pi [K:\mathbb Q]s^2)$. For a genuine nontrivial cover, (1) shows that a Haar-preserving right lift cannot generally be made negligible just by changing the representation while keeping a narrow width. Conversely when the explicit sum is sufficiently small, the same specified continuous noise can be compared in both charts by projection and the efficient lift, with the error in (1), and with the full null preserved exactly.

**Scope and overlap.** The exact projection, Haar disintegration, and standard Gaussian Poisson expansion (as in [Micciancio–Regev](https://cims.nyu.edu/~regev/papers/average.pdf)) are not new. The repository's CM half-response theorem already uses a known block smoothing certificate and a finite Haar lift for a particular relative-order setting; it does not supply this two-sided orthogonal-axis criterion or the product-batch and group-dependent profiles. The contribution here is the sharp order of the TV cost for the unique Haar-preserving section over arbitrary finite covers of an orthogonal fine response torus, and the compatible implementations. No assertion covers nonorthogonal fine lattices, arbitrary postprocessing kernels, an actual unknown label or system, or replacement of any decision/search or quantum oracle.
