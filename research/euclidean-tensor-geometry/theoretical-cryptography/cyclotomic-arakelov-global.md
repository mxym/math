# The Arakelov size maximum for all sufficiently large cyclotomic fields

Let \(K=\mathbb Q(\zeta_M)\) have degree \(d=\varphi(M)\ge64\), let \(O=O_K\), and write all \(d\) embeddings, including both members of a complex conjugate pair. For every nonzero fractional ideal \(I\) and weights \(w_j=w_{\bar j}>0\) with \(\prod_jw_j=N(I)^{-2}\), put
\[
 E_{I,w}(x)=d^{-1}\sum_j w_j|\sigma_j(x)|^2,\qquad
 \Theta(t;I,w)=\sum_{x\in I}e^{-t E_{I,w}(x)} .
\]

**Theorem.** For every such cyclotomic field and every \(t\ge3d\),
\[
                    \Theta(t;I,w)\le \Theta(t;O,\mathbf1).
\tag{1}
\]
Equality holds if and only if \(I=\alpha O\) and \(w_j=|\sigma_j(\alpha)|^{-2}\) for some \(\alpha\in K^\times\), that is, the degree-zero Arakelov class is trivial.

In particular the standard van der Geer–Schoof size function \(h^0=\log\Theta(\pi d;\cdot)\) has its unique maximum at the trivial class for every cyclotomic field of degree at least 64. This is a result on **all** ideal classes and **all** positive archimedean weights in these fields. The [preceding dyadic theorem](https://github.com/mxym/math/blob/bd5aec8147681af3aa0f63d4ecd1af3caa6c674e/research/euclidean-tensor-geometry/theoretical-cryptography/dyadic-arakelov-global.md) already covers the power-of-two conductors (at lower degrees as well, together with prior results). This note handles all the other conductors in the stated degree range, including arbitrary mixed ramification. It makes no claim about general Galois fields or the remaining small non-dyadic cyclotomic fields.

The new ingredients are a conductor-uniform control of small Euler factors, an elementary canonical energy gap, and a local Hessian comparison that does not use a cubic integral basis.

## 1. The common weighted shell bound

We use the general CM-field shell lemma from Section 1 of the [pinned dyadic theorem](https://github.com/mxym/math/blob/bd5aec8147681af3aa0f63d4ecd1af3caa6c674e/research/euclidean-tensor-geometry/theoretical-cryptography/dyadic-arakelov-global.md), not its dyadic-only local argument. Here are the needed parts.

For \(x\ne0\) in \(I\), the integral ideal \(J=(x)I^{-1}\) has norm \(j=N(J)\) and \(E_{I,w}(x)\ge j^{2/d}\). All elements belonging to this same \(J\) differ by units. Their distinct root-of-unity orbits give distinct totally positive units \(u_a=(x_a/x_1)\overline{(x_a/x_1)}\). In the weighted, normalized embedding arrays \(X_{i,a}=w_i|\sigma_i(x_a)|^2/j^{2/d}\), each column has product one, and for distinct columns
\[
                 \prod_i |X_{i,a}-X_{i,b}|
                           =|N(u_a-u_b)|\ge1.
\]
Applying the geometric-mean inequality to \((X_a+X_b)^2=(X_a-X_b)^2+4X_aX_b\) proves that in each ideal there is at most one root-of-unity orbit with \(E/j^{2/d}\le 11/10<\sqrt5/2\). For \(N\) distinct orbits, the positive-real Vandermonde maximum \(D_N\) at arithmetic mean one gives \(\max_a(E(x_a)/j^{2/d})\ge D_N^{-1/(N(N-1))}\). Its exact Laguerre product and rational certificates in the pinned note in particular show
\[
 \#\{E\le 3/2\text{ orbits in one }J\}\le63,\qquad
 \#\{E\le 41/25\text{ orbits in one }J\}\le2047.
\tag{2}
\]
These bounds hold uniformly in \(I,w\); the denominator \(j^{2/d}\ge1\) can only decrease the normalized cutoff. The argument is the Schur discriminant method applied to different elements in the *same* ideal and needs no enumeration of the ideals, units, or weights.

## 2. Euler factors in an arbitrary cyclotomic conductor

Let \(p\) be a rational prime and write \(M=p^b k\) with \(p\nmid k\). The residue degree is \(f=\operatorname{ord}_k(p)\) when \(k>1\) and \(f=1\) for \(k=1\); all prime ideals above \(p\) have norm \(U=p^f\). Their number is \(g=\varphi(k)/f\), so
\[
                           g\le k\le U,\qquad U\ge p .
\tag{3}
\]
This is the standard cyclotomic prime decomposition, and it follows directly by reduction: when \(b>0\),
\(\Phi_{p^bk}(X)=\Phi_k(X^{p^b})/\Phi_k(X^{p^{b-1}})\), whose reduction is \(\Phi_k(X)^{\varphi(p^b)}\). The prime-to-\(p\) primitive roots are separable and occur in Frobenius orbits of length \(f\). The case \(b=0\) is just the separable reduction. The count of primes then follows from \(O=\mathbb Z[\zeta_M]\). Inequality \(k\le U\) follows from \(k\mid U-1\), including \(k=1\).

Suppose first \(M\) is **not** a power of two. Then \(U=2\) is impossible, since it would force \(p=2,f=1,k=1\). Also there is at most one rational prime with \(U<8\) when \(M\ge64\). An unramified prime has \(U\ge M+1\). If two distinct primes \(p,q\) were exceptions, the prime-to-\(p\) and prime-to-\(q\) parts of \(M\) would each be \(<8\), but their product is at least \(M\). This would give \(M<64\). The possible small factor has logarithm \(<1/512\) at \(s=6\): for \(U=3\) the prime-to-\(p\) part divides 2, so \(g=1\); for \(U\ge4\) use \(g\le U\) and \(-\log(1-U^{-6})\le2U^{-6}\). Summing the remaining bounds \(2U^{-5}\le2\max(p,8)^{-5}\) over all integers \(p\ge2\) gives \((5/2)8^{-4}\). Therefore
\[
         \log\zeta_K(6) \le\frac{21}{8192},
            \qquad \zeta_K(6)<1.003 .
\tag{4}
\]
We used \(e^z\le(1-z)^{-1}\) for \(0\le z<1\). This bound is uniform over arbitrary mixed conductors, not just over prime-power ones. Also (3) gives the following uniform estimate for every cyclotomic \(K\):
\[
           \log\zeta_K(s)
                 \le 2\sum_{p\ge2}p^{1-s}\le\frac{2}{s-2},
                 \qquad s>2.
\tag{5}
\]
The sum may be taken over all integers, and the final bound is an integral test.

### Localization of any competing class

We now assume \(M\) is not a power of two; the remaining fields were already settled in the cited dyadic theorem. Let \(w(K)\) denote the size of the root-of-unity group, which is at least \(M\ge d\). The reference sum is at least \(1+w(K)e^{-t}\). In \(\Theta(t;I,w)\), split the orbits at actual energy \(3/2\). Below this cutoff, separate relative energy \(E/j^{2/d}\le11/10\) from the rest. The former has one orbit per ideal and contributes, from ideals with \(j\ne1\), at most \(\zeta_K(2t/d)-1\) in units of \(w(K)e^{-t}\). By (2) each ideal has at most 63 orbits in the second part. Their relative weights are at most \(e^{-t/10}j^{-2t/d}\), since \(E\ge(11/10)j^{2/d}\ge1+1/10+(2/d)\log j\). Thus their normalized contribution is at most \(63 e^{-t/10}\zeta_K(2t/d)\).

The upper part \(E>3/2\) is bounded by ordinary Euclidean packing. The lattice has minimum distance at least one by the norm inequality; the count up to energy \(u\) is at most \((1+2\sqrt u)^d\). Its logarithmic derivative per coordinate is at most \(1/3\) for \(u\ge1\). Integration of the count bound yields the upper mass \(\frac{t}{t-d/3}(1+2\sqrt{3/2})^d e^{-3t/2}\). Since \(\log(1+2\sqrt{3/2})<13/10\) and \(t\ge3d\), its normalized contribution is at most \((9/(8d))e^{-d/5}\).

Together, for \(d\ge64,\ t\ge3d\) and (4), these three error terms total less than \(1/250\). The only term not yet counted was a possible short orbit with \(j=1\). It follows that a competing class must have this orbit, and for an element \(\alpha\) in it, \(I=\alpha O\). Move the twist to \(O\) by this multiplication, writing \(b_j=w_j|\sigma_j(\alpha)|^2\), and put \(\mu=d^{-1}\sum b_j=E_{I,w}(\alpha)\). We obtain
\[
 e^{-t(\mu-1)}>1-\frac1{250},\qquad
 t(\mu-1)<\frac1{249},\qquad
 d(\mu-1)<\frac1{747}.
\tag{6}
\]
The second inequality uses \(-\log(1-z)\le z/(1-z)\). For \(h_j=\log b_j\), the determinant constraint is \(\sum h_j=0\), and
\[
                       \sum_j(e^{h_j}-1-h_j)=d(\mu-1).
\]
At \(h=-1/16\) the summand exceeds \(47/24576>1/747\), by the cubic Taylor lower bound, and at \(h=1/16\) it is larger still. The summand is nonnegative and strictly increases away from zero on either side. Hence every \(|h_j|<1/16\). This uniform localization, not an assumed weight band, forces all competing classes to be near the identity after an integral-lattice isomorphism.

## 3. A canonical shell gap

We will use \(E(x)=d^{-1}\sum_j|\sigma_j(x)|^2\) on the untwisted \(O\). If \(x\ne0\) is not a root of unity, \(y=x\bar x\) is totally positive with \(y\ne1\). Both \(N(y)\) and \(|N(y-1)|\) are nonzero integers. The elementary bound
\[
                u-\frac45\log u-\frac45\log|u-1|>\frac75
                    \qquad(0<u\ne1)
\tag{7}
\]
holds on both intervals. On \((0,1)\) the unique critical point is \(u_-=(13-\sqrt{89})/10>7/20\), and \(u(1-u)\le1/4\); use \(\log4>21/16\). On \((1,\infty)\) the critical point is \(u_+=(13+\sqrt{89})/10\), with \(56/25<u_+<9/4\) and \(u_+(u_+-1)=(8/5)u_+-4/5<14/5\); use \(\log(14/5)<21/20\). The functions diverge at the finite singular endpoints and at infinity where appropriate, so these are minima. Averaging (7) over the conjugates and using the two integer norms proves
\[
                            E(x)>7/5
                   \quad(x\ne0,\ x\notin\mu_K).
\tag{8}
\]
This modest, uniform trace gap has a short self-contained proof. It neither assumes a special cyclotomic power basis nor requires the optimal trace bound.

## 4. Local strictness without a cubic integral basis

Work in the real Euclidean Minkowski space whose normalized norm squared on \(O\) is \(E(x)\); the \(d\) diagonal embedding factors correspond to paired real dimensions with equal weights. Along \(Q_v=e^{vH}\), \(v\in[0,1]\), with diagonal entries of \(H\) the \(h_j\), the smallest eigenvalue of \(Q_v\) exceeds \(a=15/16\), and the largest is \(<7/5\). At the endpoints the roots of unity go from energy 1 to \(\mu\), with a total loss at least
\[
                w(K) e^{-t}\frac{a}{4d}\, t\|H\|_{\mathrm F}^2 .
\tag{9}
\]
This follows from \(\mu-1\ge a\|H\|_{\mathrm F}^2/(2d)\) and \(1-e^{-u}\ge u/2\) for \(u\) in (6).

The derivative at \(v=0\) of the tail over nonzero nonroots is zero, by Galois symmetry: all the coordinate sums of \(|\sigma_j(x)|^2e^{-tE(x)}\) over this tail are equal under permutation of embeddings, and \(\sum h_j=0\). Termwise differentiation is justified by the uniform \(aI\) bound. If \(B(v)\) denotes that tail, derivative bounds as in an ordinary Euclidean norm give
\[
 |B(1)-B(0)|\le \frac32 t^2\|H\|_{\mathrm F}^2 S,
  \qquad S=\sum_{x\ne0,\ x\notin\mu_K} E(x)^2 e^{-a t E(x)}.
\tag{10}
\]
Indeed the second derivative term is bounded by \(3t^2 E(x)^2\|H\|_{\mathrm F}^2e^{-a t E(x)}\) using \((7/5)^2+(7/5)/(tE)<3\), and the first derivative at zero vanishes.

Take \(b=41/25\). For the part of \(S\) with \(E\le b\), both (8) and \(E\ge j^{2/d}\) hold. Averaging these two bounds and using \(j^{2/d}\ge1+(2/d)\log j\) gives
\[
          aE-1 \ge \frac18+\frac{a}{d}\log j .
\]
There are at most \(2047\) root-of-unity orbits per ideal by (2), and \(at/d\ge45/16\). Equation (5) therefore yields
\[
                  S_{\rm mid}\le
    w(K)\,2047\,b^2\,e^{32/13-t/8} e^{-t} .
\tag{11}
\]
This is where a uniform trace gap across the untwisted field is useful; an AM–GM norm bound alone would not uniformly separate this part from the root shell.

For \(E>b\) use packing on the untwisted lattice, now also keeping the polynomial weight. With \(D=at-d/3\), integration of the decreasing function \(u^2e^{-at u}\) against the count, bounded by \((1+2\sqrt b)^d e^{d(u-b)/3}\) for \(u\ge b\), gives
\[
 S_{\rm hi}\le (1+2\sqrt b)^d e^{-atb}
        \,at\left(\frac{b^2}{D}+\frac{2b}{D^2}+\frac2{D^3}\right)
     \le 4e^{(51/40)d-atb}.
\tag{12}
\]
For the first inequality, use \(-\frac d{du}(u^2 e^{-at u})\le at\,u^2 e^{-at u}\). For the second, \(D\ge(a-1/9)t>100\), \(at/D\le a/(a-1/9)\) and \(\log(1+2\sqrt b)<51/40\). All bounds hold for \(t\ge3d,\ d\ge64\).

For \(H\ne0\), divide the two contributions in (10) by the lower bound (9), using \(w(K)\ge d\). The resulting two ratios are bounded by
\[
 \frac6a\,dt\,2047 b^2 e^{32/13-t/8},
       \qquad
 \frac{24}a\,t\,e^{(51/40)d-(ab-1)t},
\]
respectively. Both are \(<1/4\) uniformly on the range. For the first, \(t e^{-t/8}\) decreases from \(3d\), and \(d^2 e^{-3d/8}\) decreases from \(d=64\). For the second, \(t e^{-(ab-1)t}\) decreases from \(3d\), and the ratio at \(3d\) is \((72/a)d e^{-27d/80}\), also decreasing from 64. At the endpoint \(d=64,t=192\) the rational Taylor estimates in the script verify the two strict inequalities. This proves that the root-shell loss strictly dominates the entire nonroot-tail change if \(H\ne0\). Together with localization this proves (1), including the equality condition.

## Scope and reproducibility

[Van der Geer and Schoof](https://reneschoof.github.io/arakelov.pdf), Section 5, state the maximum conjecture for number fields Galois over \(\mathbb Q\) or an imaginary quadratic field. [Tran](https://www.numdam.org/item/JTNB_2017__29_1_243_0.pdf) and [Tran–Tian–Feaver](https://arxiv.org/abs/2302.05987) establish other specified low-degree families. Here Sections 2–4 provide a conductor-uniform theorem for cyclotomic fields, without a class number assumption. Large-field comparisons need neither a Galois-orthogonal integral basis nor a quantitative unit-regulator estimate. The earlier dyadic theorem remains stronger at \(d\ge64,\ 2d\le t<3d\) and covers lower dyadic degrees.

Run the accompanying exact checker for the remaining rational shell and trace constants, and the pinned dyadic checker for the two Laguerre-product cutoff inequalities in (2). The arithmetic source verification ranges over small synthetic conductor decompositions and the proof, not that finite range, establishes the uniform Euler estimates. No claim about cryptographic schemes or inference is made.
