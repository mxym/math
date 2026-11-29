# Deep congruence masses for a separable matrix equation

## 1. Statement

Let \(\mathcal O\) be a complete discrete valuation ring with finite residue field \(k\) of size \(q\), uniformizer \(\pi\), fraction field \(K\), and valuation \(v(\pi)=1\). Use its extension to algebraic elements. Let \(f\in\mathcal O[T]\) be monic, nonconstant and separable over \(K\), and put
\[
 D=\min\{j\ge0:\pi^j\in(f,f')\mathcal O[T]\},\qquad
 E=\min\{j\ge0:\pi^j\in(f,(f')^2)\mathcal O[T]\}.
\]
Write \(M=M_n(\mathcal O)\), with \(v\) on matrices the minimum entry valuation. Additive Haar measure gives \(M\) volume one. Fix \(n\ge1\).

The sum below is over the finitely many \(\mathrm{GL}_n(\mathcal O)\)-similarity classes of exact roots \(\tau\in M\), \(f(\tau)=0\). Let
\[
 C_\tau=C_{M_n(K)}(\tau),\qquad
 \mathfrak c_\tau=C_\tau\cap M,\qquad
 d_\tau=\dim_K C_\tau,\qquad
 \overline{\mathfrak c}_\tau=\mathfrak c_\tau/\pi\mathfrak c_\tau\subset M_n(k).
\]
Define
\[
 \ell_\tau=v\det\big(X\mapsto f'(\tau)X\mid C_\tau\big),\qquad
 \delta_\tau=v\det\big(\operatorname{ad}_\tau\mid M_n(K)/C_\tau\big).
\]
The determinant on a zero-dimensional space is one. Multiplication and commutator here are \(K\)-linear; in particular \(\delta_\tau\) is a quotient determinant, not an arbitrarily chosen commutator minor.

**Theorem A.** For every integer \(L>E\),
\[
 \#\{G\in M_n(\mathcal O/\pi^L):f(G)=0\}
 =
 \sum_{[\tau]}
 \frac{|\mathrm{GL}_n(k)|}{|\overline{\mathfrak c}_\tau^\times|}
 q^{(L-1)(n^2-d_\tau)+\ell_\tau-\delta_\tau}.
 \tag{1}
\]
The empty sum means zero. If \(\alpha_1,\ldots,\alpha_m\) are all the geometric roots of \(f\), with respective multiplicities \(r_i\) in \(\tau\), including \(r_i=0\) for missing roots, then
\[
 d_\tau=\sum_i r_i^2,\qquad
 \ell_\tau-\delta_\tau=\sum_{i<j}(r_i-r_j)^2v(\alpha_i-\alpha_j).
 \tag{2}
\]
Here \(D\le E\le\min(2D,v(\operatorname{disc} f))\). All data in (1) are determined by a finite computation at a precision depending only on \(D,n\), not on \(L\). The theorem does not require enumerating similarity classes of matrices modulo \(\pi^L\).

**Theorem B.** In (1) one can instead use the following cutoffs for the indicated \(f\).
* If \(f=T^N-1\), \(N\ge1\), in mixed characteristic \((0,p)\) with \(e=v(p)\), it is enough that \(L>v(N)+e/(p-1)\).
* For a separable monic quadratic \(f=T^2-sT+b\), the exponent in Theorem A is exactly \(E=v(\Delta)\) with \(\Delta=s^2-4b\ne0\). This cutoff is sharp uniformly over quadratic data, in arbitrary characteristic.

The quadratic class data in (1), in both the split and field case, have the explicit closed formulas of Section 6. Under either cutoff the formula has a distributional version: given a deep root's center class \([\tau]\), the Smith factors of \(f(G)\) for integral Haar \(G\) are those of an additive Haar element of \(\pi^L\mathfrak c_\tau\). More precisely, after undoing its chart conjugator the entire residual has that additive law. This is a conditional deep-event statement, not the unconditioned cokernel distribution for arbitrary \(G\).

## 2. Unique commuting centers

In \(A=\mathcal O[T]/f\), denote the class of \(T\) by \(t\). Both exponents in Section 1 are finite because \(f'(t)\) is invertible in \(A\otimes K\). The first two inequalities \(D\le E\le2D\) follow by divisibility of the two ideals and by squaring the inverse \(f'(t)^{-1}\) after clearing its denominator. In \(A[X]\), write \(f(X)=(X-t)Q_t(X)\) with monic \(Q_t\). The product rule for discriminants, or evaluation at every geometric root using separability, gives
\[
 \operatorname{disc}(f)=f'(t)^2\operatorname{disc}(Q_t).
\]
Use discriminant one for a constant monic quotient. Thus \(\pi^{v(\operatorname{disc} f)}\in(f')^2A\), proving the remaining bound. Computing with multiplication by \(f'\) and its square in \(A\) gives the two exponents by Smith form.

Fix \(a f+b_0(f')^2=\pi^E\) with \(a,b_0\in\mathcal O[T]\). Suppose \(G\in M\) has \(f(G)\in\pi^L M\) with \(L>E\), and write \(\rho=f'(G)\). Then \(\rho\) is invertible in \(K[G]\), and \(\pi^E\rho^{-2}\in M\): \(b_0(G)\rho^2=\pi^E(I-\pi^{-E}a(G)f(G))\), whose last factor is a unit with integral inverse. Inverses of invertible elements of \(K[G]\) lie there by the characteristic polynomial. Let \(f^{[i]}(T)\in\mathcal O[T]\) be the \(i\)-th Hasse derivative, the coefficient of \(Z^i\) in \(f(T+Z)\). On \(\pi^{L-E}M\) solve
\[
 0=\rho^{-2}f(G)+Y+\sum_{i\ge2} f^{[i]}(G)\rho^{i-2}Y^i .
 \tag{3a}
\]
The nonconstant terms beyond \(Y\) increase the depth of a difference by at least \(L-E>0\), by telescoping each power. The constant is deep enough, so this is a contraction equation with unique \(Y\) on that lattice. Iteration from zero stays in the closed algebra \(K[G]\), so \(\tau=G+\rho Y\) satisfies \(f(\tau)=0\) by Taylor expansion. In this commutative algebra the sum in (3a) is \(Y^2\) times an integral polynomial; hence \(\rho^2Y\in\pi^L M\). Also \(f'(\tau)=\rho(I+Y B)\) for an integral \(B\) from Taylor expansion. With \(X=G-\tau=-\rho Y\) this gives \(f'(\tau)X\in\pi^L M\), and \(X\) commutes with \(\tau\).

For an exact root \(\tau\), define the additive lattice
\[
 \mathcal N_{\tau,L}
  =\{X\in C_\tau:f'(\tau)X\in\pi^L\mathfrak c_\tau\}.
 \tag{3}
\]
It is integral. In fact, if \(W=f'(\tau)X\), then \(Y_0=f'(\tau)^{-1}X=f'(\tau)^{-2}W\) belongs to \(\pi^{L-E}\mathfrak c_\tau\) by the same squared-derivative identity. Here a centralizer element in \(\pi^j M\) belongs to \(\pi^j\mathfrak c_\tau\) by saturation. Write \(G=\tau+f'(\tau)Y_0\). Taylor gives
\[
 f(G)=W\left(I+\sum_{i\ge2} f^{[i]}(\tau)f'(\tau)^{i-2}Y_0^{i-1}\right),
 \qquad
 f'(G)=f'(\tau)(I+Y_0 B_0)
\]
for an integral \(B_0\) commuting with \(\tau,Y_0\). Therefore \(f(G)\) is deep and \(f'(G)^{-1}(\tau-G)\) lies in \(\pi^{L-E}M\) and satisfies (3a). The uniqueness of the contraction, on the whole additive lattice, proves that this \(\tau\) is exactly the center recovered from \(G\). The decomposition by (3) is therefore a bijection, and is equivariant under integral conjugation. It does not assert that arbitrary small noncommuting perturbations of a given exact root have the same center.

## 3. Orbit charts, volume and the residual law

First prove the formula whenever the following two facts hold: every deep \(G\) has a unique decomposition by (3), with (3) integral; and for \(X\) in (3) all its eigenvalues on a geometric \(\alpha_i\)-eigenspace of \(\tau\) have valuation strictly greater than every gap valuation between that eigenspace and another occurring eigenspace. Both hold in Section 2: the first was proved, and the squared-derivative Bézout identity at **every** root gives
\[
 0\le v(\alpha_i-\alpha_j)\le v(f'(\alpha_i))\le E/2 .
\]
Each root is integral, so all gap valuations are nonnegative. On the \(\alpha_i\)-eigenspace, \(f'(\alpha_i)X\) is a block of the deep integral matrix \(f'(\tau)X\). Its eigenvalues have valuation at least \(L\); hence those of \(X\) have valuation at least \(L-E/2>E/2\).

Since \(\mathfrak c_\tau\) is saturated, choose an \(\mathcal O\)-linear complement \(\mathfrak s\) in \(M\). Put \(J=I+\pi M\) and \(H=\mathfrak c_\tau^\times\subset\mathrm{GL}_n(\mathcal O)\). Each element of \(J\) has the unique factorization \((I+Y)(I+Z)\) with \(Y\in\pi\mathfrak s,\ Z\in\pi\mathfrak c_\tau\). Indeed in additive coordinates \(A=Y+Z\) the map is \(A\mapsto A+\operatorname{pr}_{\mathfrak s}(A)\operatorname{pr}_{\mathfrak c_\tau}(A)\). The nonlinear part on \(\pi M\) increases the valuation of differences by at least one, giving the inverse by contraction. The reduction \(H\to\overline{\mathfrak c}_\tau^\times\) is onto: any lift to \(\mathfrak c_\tau\) of an invertible residue has unit determinant and its inverse centralizes \(\tau\). Invertibility in the subalgebra and in \(M_n(k)\) is equivalent by the characteristic polynomial. As \(J\) is normal, the index of \(JH\) is \(|\mathrm{GL}_n(k)|/|\overline{\mathfrak c}_\tau^\times|\).

For one representative \(P\) of each left coset \(P JH\), the maps
\[
 (Y,X)\ \longmapsto\
 P(I+Y)(\tau+X)(I+Y)^{-1}P^{-1},
 \qquad Y\in\pi\mathfrak s,\quad X\in\mathcal N_{\tau,L}
 \tag{4}
\]
parametrize the stratum for \([\tau]\). The domain in \(X\) is stable under conjugation by \(H\). Uniqueness of centers and of the factorization of \(J\) shows that every chart is one-to-one and distinct charts and distinct center classes are disjoint.

Normalize the coordinate Haar measures by the free integral bases of \(\mathfrak s,\mathfrak c_\tau\), joined into an integral basis of \(M\). Undoing conjugation, whose determinant is a unit, the differential in \(X\) is the identity on \(C_\tau\); the differential in \(Y\) sends \(dY\) to
\[
 [(I+Y)^{-1}dY,\tau+X].
\]
On the quotient by \(C_\tau\), the first factor \(dY\mapsto (I+Y)^{-1}dY\bmod C_\tau\) is an integral isomorphism, being the splitting isomorphism modulo \(\pi\). The second factor preserves the quotient because \([\tau+X,C_\tau]\subset C_\tau\). Over a splitting field the quotient consists of all off-diagonal eigenspace homomorphisms. On the block from \(j\) to \(i\), the commutator eigenvalues are \(\alpha_i-\alpha_j+\xi-\xi'\) up to sign, where \(\xi,\xi'\) are eigenvalues of the two respective \(X\)-blocks; this follows by triangularizing those two blocks separately. By strict separation each valuation is the original gap valuation. Thus the Jacobian of (4) has absolute value \(q^{-\delta_\tau}\) everywhere.

For clarity the change-of-variables here can be proved on small integral coordinate balls. At any point with derivative \(T\) invertible over \(K\), after applying \(T^{-1}\) to the translated range, the linear part is the identity and the higher terms on sufficiently small balls increase difference valuation by at least one. The inverse of the resulting near-identity map on that ball is given by contraction; its image before applying \(T^{-1}\) has volume scaled by \(|\det T|\). The domains in (4) are compact open coordinate lattices. Cover by finitely many such balls and partition into disjoint smaller balls (nested balls have compatible volumes). The global injectivity of (4) allows volume addition. The analytic series used here are just the local matrix inverse and polynomial operations.

The two coordinate volumes are \(q^{-(n^2-d_\tau)}\) and \(q^{-Ld_\tau+\ell_\tau}\). Thus each chart volume is their product times \(q^{-\delta_\tau}\). Summing over charts and multiplying the total volume by \(q^{Ln^2}\) gives (1), since membership in the deep event is constant on residue balls modulo \(\pi^L\). On the geometric \((i,i)\)-block, \(f'(\tau)\) acts by \(f'(\alpha_i)\), which contributes \(\sum_i r_i^2\sum_{j\ne i}v(\alpha_i-\alpha_j)\) to \(\ell_\tau\). Off-diagonal blocks contribute \(2\sum_{i<j}r_i r_jv(\alpha_i-\alpha_j)\) to \(\delta_\tau\). This proves (2), including its nonnegativity and integrality. Grouping (1) by \(d_\tau\) gives an exact finite sum of geometric sequences for the deep tail, with positive coefficients. The generating series for all precision counts is therefore a rational function with only simple possible poles \(q^{-(n^2-d_\tau)}\); every distinct value coming from a nonempty class occurs as a pole. Only an initial polynomial can change when including the finitely many levels below the theorem's cutoff.

**Residual law.** On each chart, conditional normalized Haar of \(G\) is obtained by independent normalized Haar in \(Y,X\), since the Jacobian modulus is constant. The linear parameter \(U=f'(\tau)X\) is then uniform in \(\pi^L\mathfrak c_\tau\). In the generic regime the map
\[
 U\ \longmapsto\ f\big(\tau+f'(\tau)^{-1}U\big)
 \tag{5}
\]
is a measure-preserving bijection on this last lattice. Indeed the coefficient of \(U^i\), for \(i\ge2\), is
\[
 f^{[i]}(\tau) f'(\tau)^{i-2}\big(f'(\tau)^{-2}\big)^{i-1},
\]
whose denominator loses at most \((i-1)E\). Telescoping a difference of two \(i\)-th powers gains at least \((i-1)L\) from the other factors. Thus the nonlinear part increases difference valuation by at least \(L-E>0\), without any commutation between the two inputs. In particular it maps the lattice into itself, and the contraction inverse respects every finer congruence and hence Haar. The improved power cutoff has the same property, as shown in Section 5. Conjugation in (4) does not affect any Smith invariant factor. A class mixture with the weights of (1) therefore gives the conditional Smith law. Neither this mixture nor (1) asserts a classification of the finite-ring similarity classes of all deep roots.

## 4. Depth-bounded recovery of the mass parameters

In \(A=\mathcal O[T]/f\), take the Smith form of multiplication by \(f'\), injective over \(K\). The largest exponent is \(D\), since \(\pi^j\in f'A\) if and only if \(\pi^j\) annihilates \(A/f'A\). One can equivalently solve the linear equation for \(f'^{-1}\) over \(K\) and clear its largest denominator. This is the reduced Bézout exponent, not necessarily the valuation of the ordinary resultant.

To show finite similarity determination, let \(Q(S,T)=(f(S)-f(T))/(S-T)\in\mathcal O[S,T]\) and let \(\mathcal L_\tau,\mathcal R_{\upsilon}\) denote left multiplication by \(\tau\) and right multiplication by \(\upsilon\) on matrix space. They commute. If \(f(\tau)=f(\upsilon)=0\), then \(Q(\mathcal L_\tau,\mathcal R_{\upsilon})(I)\) is an intertwiner in the sense \(\tau A=A\upsilon\). If \(\tau\equiv\upsilon\bmod \pi^j,\ j>D\), it equals \(f'(\upsilon)\) modulo \(\pi^j\); multiply it on the right by \(f'(\upsilon)^{-1}\) to obtain an integral intertwiner congruent to \(I\bmod\pi^{j-D}\). Thus it is invertible. If the two reductions are similar rather than equal, first lift a modular conjugator, whose lift is integral invertible. Consequently enumerate the finite roots at depth \(2D+1\), reduce to depth \(D+1\), and take similarity orbits there. Keep, for every selected reduced representative, an original root of depth \(2D+1\) that reduces to it, and lift that original matrix integrally. At this deliberately conservative depth, ordinary commuting Newton supplies an exact center with the same reduction modulo \(\pi^{D+1}\). Indeed a Bézout identity \(a_1 f+b_1f'=\pi^D\) gives \(v(f'(G)^{-1})\ge-D\) for any residual depth \(r>D\) in exactly the unit-inverse argument of Section 2. The Newton update \(G-f'(G)^{-1}f(G)\) changes the input in depth at least \(r-D\), and its new residual depth is at least \(2(r-D)\) by Taylor. Starting at \(r=2D+1\) this converges in \(K[G]\) and preserves the residue at depth \(D+1\). Every exact root occurs, and the intertwiner argument prevents duplicates. This also proves finiteness in (1).

Here is a uniform finite precision bound for the remaining data. Keep \(a_1 f+b_1 f'=\pi^D\). With \(T=\mathcal L_\tau-\mathcal R_\tau\) and \(Q=Q(\mathcal L_\tau,\mathcal R_\tau)\) we have \(QT=0\) and \(Q-f'(\mathcal R_\tau)=TS\) for an integral endomorphism \(S\) commuting with \(T,Q,\mathcal R_\tau\). For any \(x\in\operatorname{im}T_K\cap M\), \(Qx=0\). Applying the Bézout relation at \(\mathcal R_\tau\) yields
\[
 \pi^D x=b_1(\mathcal R_\tau)f'(\mathcal R_\tau)x
     =-T b_1(\mathcal R_\tau)Sx\in T M.
\]
Every nonzero Smith exponent of \(T:M\to M\) is at most \(D\). Therefore for every positive integer \(h\) the kernel of \(T\) modulo \(\pi^{h+D}\), reduced to level \(h\), is **exactly** the reduction of \(\mathfrak c_\tau\), as is seen in a Smith basis. This computes the rank \(d_\tau\), the residue algebra and its unit count.

Put \(h=Dn^2+1\). The truncated kernel image at depth \(h\) is free of known rank over \(\mathcal O/\pi^h\) and with that basis one computes the determinant for \(\ell_\tau\) modulo \(\pi^h\). Its valuation is at most \(Dd_\tau\) by evaluating \(a_1 f+b_1f'=\pi^D\) on roots. The coefficient of \(z^{d_\tau}\) in \(\det(zI+T)\), computed modulo \(\pi^h\), is the nonzero quotient determinant for \(\delta_\tau\), whose valuation is at most \(D(n^2-d_\tau)\). This uses semisimplicity of \(\tau\) over a splitting field. The exact center representatives need only be approximated to depth \(h+D\). This can be done by the Newton iteration with finite guard precision: to carry out one correction to depth \(\pi^u\) it suffices to know its current input to depth \(\pi^{u+2D}\), by writing \(f'^{-1}=\pi^{-D} b_1(G)(I-\pi^{-D}a_1(G)f(G))^{-1}\). Taking sufficient finite precision for the finite number of iterations gives the desired approximations; if a computed residual already exceeds the needed guard bound one may stop. The required computations thus reduce to finite residue-ring operations and initial Bézout data. With coefficients supplied by their residue truncations, the discriminant valuation is found by increasing precision until its nonzero leading digit is known; the resulting bound permits the initial Smith computations at finite precision as well. This is not a polynomial-time assertion in the coefficient lengths when \(q,D,n\) vary.

## 5. The power refinement and quadratic sharpness

### Powers in mixed characteristic

Let \(f=T^N-1\) in mixed characteristic, \(d_N=v(N)\), \(e=v(p)\), and \(j=L-d_N>e/(p-1)\). Every \(G\) in the deep event is invertible over \(\mathcal O\), because its residue has \(N\)-th power one. Define
\[
 \tau=G\exp\big(-N^{-1}\log(G^N)\big).
 \tag{6}
\]
On matrices of depth greater than \(e/(p-1)\), the exponential and logarithm are mutually inverse, and their deviations from their identity linear terms have strictly greater depth. This follows termwise from \(v(i!)\le e(i-1)/(p-1)\), \(v(i)\le e(i-1)/(p-1)\); formal identities of the commuting series then apply by convergence. Both series in (6) belong to \(K[G]\); the exponential factor differs from one by depth at least \(j\). Thus \(\tau^N=I\), and \(G-\tau\) belongs to \(\pi^j\mathfrak c_\tau\), which is exactly (3) because \(f'(\tau)=N\tau^{-1}\). Conversely for an exact \(\tau\) and \(X\in\pi^j\mathfrak c_\tau\), \(G=\tau+X=\tau(I+\tau^{-1}X)\) is invertible and \(\log(G^N)=N\log(I+\tau^{-1}X)\) has depth at least \(L\). Formula (6) recovers \(\tau\), proving uniqueness.

All nonzero geometric root-gap valuations are at most \(e/(p-1)\). In fact a root-of-unity ratio near one has \(p\)-power order: the reduction is injective on prime-to-\(p\) roots, as follows by dividing \(z^m-1\) by \(z-1\). A primitive \(p\)-th root has \(v(z-1)=e/(p-1)\): in the expanded divided polynomial the constant \(p\) and the leading term must have the same valuation, since all intermediate binomial coefficients are divisible by \(p\). Passing from a primitive \(p^a\)-th root to its power of order \(p\) can only increase \(v(z-1)\). The eigenvalues of \(X\) are therefore strictly deeper than all gaps. Section 3 applies. In the parameter \(U=N\tau^{-1}X\), (5) is \((I+U/N)^N-I\). For a term of degree \(i\ge2\), relative to the linear difference, the valuation gain is at least
\[
 (i-1)j-v(i)>0,
\]
using \(\binom Ni/N=\binom{N-1}{i-1}/i\) and telescoping powers. It is consequently measure preserving exactly as in Section 3. In equal characteristic if \(T^N-1\) is separable then \(p\nmid N\), \(D=0\) and Theorem A applies.

### Quadratics in arbitrary characteristic

For \(f=T^2-sT+b\) the identity \((2t-s)^2=\Delta\) holds in \(A\), also when the fraction field has characteristic two. Since \(\Delta A\cap\mathcal O=\Delta\mathcal O\) using the free basis \(1,t\), \(E=v(\Delta)\). Theorem A gives the claim without a choice of roots or any division by two.

For sharpness, take any \(c\ge1\), \(n=1\), \(f=T(T-\pi^c)\) and \(L=2c=v(\Delta)\). Every solution must be divisible by \(\pi^c\), because otherwise both factors have the same valuation below \(c\). All multiples of \(\pi^c\) do solve the congruence, so the count is \(q^c\). Formula (1) would give \(2q^c\) from the two centers. This is a sharpness example for a uniform statement, not a claim about the earliest level for each fixed quadratic.

## 6. Explicit quadratic mass parameters

A matrix solution over \(\mathcal O\) is equivalent to a free \(\mathcal O\)-lattice with the action of \(A=\mathcal O[T]/f\). Its exact similarity class is its \(A\)-lattice isomorphism class. The simple lattice decompositions below are special cases of the classical Bass-order framework; include the direct arguments to make the mass formula independent of a representation-type classification. Write \(g_m(Q)=|\mathrm{GL}_m(\mathbf F_Q)|\), with \(g_0(Q)=1\).

### Split roots

Suppose \(\alpha,\beta\in\mathcal O\) and \(\alpha-\beta=\pi^c u\), \(u\) a unit. Write \(r,s\ge0\) for the two geometric multiplicities, \(r+s=n\). For each pair \(r,s\), classes are indexed by nonnegative integers \(u_1,\ldots,u_c\) with \(t=\sum_i u_i\le\min(r,s)\). For this class use
\[
 \begin{split}
 d&=r^2+s^2,\qquad \ell-\delta=c(r-s)^2,\\
 H&=(r-t)^2+(s-t)^2+\sum_{i=1}^c u_i^2,\\
 |\overline{\mathfrak c}^{\,\times}|
   &=q^{d-H}g_{r-t}(q)g_{s-t}(q)\prod_{i=1}^c g_{u_i}(q).
 \end{split}
 \tag{8}
\]
Empty lists are allowed, including \(c=0\) and a zero eigenspace.

To prove the classification, normalize the two projection lattices of an \(A\)-stable lattice in \(K^r\oplus K^s\) to \(\mathcal O^r,\mathcal O^s\). Its intersection sublattices \(K_+,K_-\) in the two projections give canonically identified quotients \(\mathcal O^r/K_+\simeq \mathcal O^s/K_-\): two preimages in the lattice with equal first coordinates differ by an element of \(K_-\). It is exactly the fiber product of the two quotient maps. Multiplication by \(\alpha,\beta\) on the two sides preserves the fiber product if and only if the common module \(Q\) is killed by \(\pi^c\). This proves necessity and sufficiency. The isomorphism class depends just on \(Q\), because any two surjections from a fixed free rank onto \(Q\) differ by a source automorphism. Indeed choose an invertible residue change matching the maps into \(Q/\pi Q\); then adjust each lifted column by a column in \(\pi\mathcal O^r\) to correct the difference in \(\pi Q\), using surjectivity. Such an adjustment leaves the source change invertible. Smith form of \(Q\) yields \(u_i\) copies of \(\mathcal O/\pi^i\). The lattice decomposes into \(r-t,s-t\) unglued lines, and \(u_i\) copies of the paired lattice
\[
 B_i=\{(x,y)\in\mathcal O^2:x\equiv y\bmod\pi^i\}.
\]
The end rings of the unglued lines are \(\mathcal O\); the end ring of \(B_i\) is \(B_i\) with coordinatewise multiplication, because an \(A\)-map commutes with the separable action, hence is diagonal on the rational lines, and preserves \(B_i\) exactly when its diagonal pair is in \(B_i\). All these end rings are local with residue \(k\), so these summands are indecomposable. Distinct types are not isomorphic by their rational ranks and their quotient glue length. The radical square of each end ring is contained in its own \(\pi\) multiple. In a paired ring use coordinates \((a,a+\pi^i b)\): its radical has \(a\in\pi\mathcal O\) and the product of two such pairs has both normalized coordinates divisible by \(\pi\), since \(i\ge1\).

### Nonsplit roots

Let \(E=K[T]/f\) be a field with integers \(B=\mathcal O_E\) and residue degree \(f_E\in\{1,2\}\). Write \(A=\mathcal O+\pi^cB\) for the order exponent \(c\ge0\), which is the \(\mathcal O\)-length of \(B/A\). (In general this is not \(v(\Delta)/2\).) There are no exact roots when \(n\) is odd and no deep roots at the asserted quadratic precision. For \(n=2s\), classes are indexed by \(m_0,\ldots,m_c\ge0\) with \(\sum m_j=s\). In (1) use
\[
 d=2s^2,\quad \ell-\delta=0,\quad
 H=f_E m_0^2+\sum_{j=1}^c m_j^2,\qquad
 |\overline{\mathfrak c}^{\,\times}|
   =q^{d-H}g_{m_0}(q^{f_E})\prod_{j=1}^c g_{m_j}(q).
 \tag{9}
\]
Indeed \(B\) is free over \(\mathcal O\) on \(1,\omega\), since \(1\) is primitive. Writing a root in this basis shows its generated order is \(\mathcal O+\pi^cB\). For a stable lattice \(\Lambda\subset E^s\), choose a \(B\)-basis of \(B\Lambda\) in \(\Lambda\), by reducing generators modulo the maximal ideal of \(B\) and taking an independent subset. In this basis
\[
 \mathcal O^s+\pi^cB^s\subset\Lambda\subset B^s.
\]
The left-hand inclusion holds because \(\pi^cB\) acts on \(\Lambda\). Subtracting the \(\mathcal O^s\) coordinate part from any element gives \(\Lambda=\mathcal O^s+\omega V\) for a sublattice \(\pi^c\mathcal O^s\subset V\subset\mathcal O^s\). Smith form of \(V\) yields \(m_j\) copies of \(B_j=\mathcal O+\pi^jB\). These multiplicities are intrinsic from \(B\Lambda/\Lambda\) together with \(s\). Their end rings are themselves because an \(E\)-linear scalar preserving \(B_j\) must send 1 into \(B_j\), and every such scalar preserves it. For \(j=0\) the maximal order has residue cardinal \(q^{f_E}\) and radical square in \(\pi B\), since its ramification index is at most two. For \(j>0\) the radical is \(\pi\mathcal O+\pi^j\omega\mathcal O\) with residue \(k\); multiplying using the integral quadratic equation of \(\omega\) shows that its square is in \(\pi B_j\). This also establishes indecomposability of these different types. Both geometric multiplicities are \(s\).

### Unit count used in (8) and (9)

For either decomposition, take the end ring of the entire lattice and reduce modulo \(\pi\). Project to the diagonal isotype blocks and reduce entries modulo the radical of each indecomposable end ring. This is a surjective algebra homomorphism onto the product of the corresponding full matrix algebras over their residue fields. To see multiplicativity, a composition returning to a summand type via a different indecomposable type cannot be invertible: otherwise the first map splits and makes the first summand a nonzero direct summand of the other, giving an isomorphism. For the same reason any longer composition leaving its starting type and returning is a nonunit, by splitting its first step after identifying copies of the same type.

The kernel is nilpotent modulo \(\pi\). Expand a product of kernel matrices as sums over paths of summand types. Consecutive visits to the same type give a radical map: a single step inside that type is already radical, and a return via different types gives a nonunit as above. A sufficiently long path has a type visited at least three times, producing two successive radical factors in that type. Their product belongs to \(\pi\) times its end ring, and the path vanishes modulo \(\pi\). The radical square property used here is specific to these quadratic summands. For a nilpotent kernel of size \(q^{d-H}\), the unit group has size \(q^{d-H}\) times the unit group of the quotient. This is because each unit of the quotient lifts to a unit (invert \(I+\) a nilpotent error) and the kernel on units is \(I+\ker\). The formula follows.

### Comparison points

If \(D=0\), then \(A\) is finite étale and decomposes by the distinct irreducible factors of \(\bar f\) into unramified integer rings. Lattices are free over each component, with multiplicities \(m_i\) satisfying \(\sum_i m_i\deg(\bar f_i)=n\). The gaps are all units, \(d=\sum_i \deg(\bar f_i)m_i^2\), and the residual unit factor is \(\prod_i g_{m_i}(q^{\deg(\bar f_i)})\). Substitution in (1) agrees with the good-reduction orbit count. The endpoint \(L=1\) is included.

For \(T^2-1\) over \(\mathbb Z_2\), the split gap exponent is \(c=1\). Setting \(a=r-t,\ b=s-t\) in the single paired type, the summand in (1) is \(g_n(2)/(g_a(2)g_b(2)g_t(2))\) times \(2\) raised to
\[
 (2L-3)t^2+(2L-4)ab+(2L-4)t(a+b)+a^2+b^2 .
\]
This is the exponent in Brawley and Gamble's Theorem 4.2, equation (4.7), on expansion with their equation (4.6), for the shared range \(L\ge3\). Their finite-ring similarity analysis is finer than the exact-center partition used here. See UPSTREAM.md for further scope and sources.
