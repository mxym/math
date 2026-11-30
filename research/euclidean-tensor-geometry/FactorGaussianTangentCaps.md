# Rational tangent caps for a thin Gaussian-norm promise

This note gives a deterministic bit bound on a specified, sparse family of products of two separated primes. The input is \(N\) alone. The classical part is Euler's extraction of an ordinary factor from two inequivalent sum-of-two-squares representations. The point here is a countable promise on which both representations lie in short, exactly searchable integer-projection windows, even when neither factor is near an ordinary square.

## 1. Promise and bound

Write \(n(z)=|z|^2\) for the norm on \(\mathbb Z[i]\). Fix a rational parameter \(0\le \rho<27/2000\), and put
\[
 \sigma=\frac{381}{2000},\qquad \gamma=\frac{119}{1000}
       =\frac12-2\sigma,\qquad R=\max(4,\lfloor N^\rho\rfloor).
\]
Let \(\mathcal D_R\) consist of the \(u+iv\) with \(1\le u,v\le R\) and \(\gcd(u,v)=1\). The promise is:

* \(N=pq\) for distinct odd primes with \(1/8\le p/q\le 1/2\).
* There are Gaussian integers \(z_1,z_2\) of norms \(p,q\) and \(w_1,w_2\in\mathcal D_R\) with
  \[
    \left|\frac{z_j}{|z_j|}-\frac{w_j}{|w_j|}\right|\le 2N^{-\sigma}
    \quad (j=1,2).
  \]

There is a deterministic finite recovery from \(N\) on this promise, with bit complexity \(N^{\gamma+6\rho}\operatorname{poly}(\log N)\). The exponent is below the traditional published \(1/5\) deterministic general-input benchmark of [Harvey–Hittmeir](https://doi.org/10.1090/mcom/3708), **only on this promise**. It is not a general-input improvement.

For every sufficiently large \(X\), the promise contains
\[
 \gg_\rho \frac{X^{1.238+8\rho}}{(\log X)^2}
 \tag{1}
\]
distinct products in \([X^2,4X^2)\). They can be taken with \(p\in[X/2,X)\) and \(q\in[2X,4X)\), so \(p,q\asymp \sqrt N\) and their difference has order \(\sqrt N\). The bound concerns this thin angular family and does not give a positive-density result.

## 2. Exact tangent projection

The two Gaussian products \(Z_+=z_1z_2\), \(Z_-=z_1\overline{z_2}\) both have norm \(N\). Their normalized directions have chord distance at most \(4N^{-\sigma}\) from \(W_+=w_1w_2\) and \(W_-=w_1\overline{w_2}\), respectively. This is the triangle inequality for a difference of products of unit complex numbers.

For any candidate direction \(W=U+iV\ne0\), set \(D=U^2+V^2\). At an integer point \(Z=x+iy\) of norm \(N\), its integer projection \(m=Ux+Vy\) and transverse coordinate \(t=-Vx+Uy\) satisfy
\[
  m^2+t^2=DN.
\]
If \(Z\) is within the asserted chord cap for \(W\), then
\[
 \sqrt{DN}-m
 =\frac{\sqrt{DN}}2
       \left|\frac{Z}{\sqrt N}-\frac{W}{\sqrt D}\right|^2
 \le 8\sqrt D\,N^\gamma.
 \tag{2}
\]
Thus a finite integer window below \(\lfloor\sqrt{DN}\rfloor\) of length at most \(8\lceil\sqrt D\rceil\lceil N^\gamma\rceil+1\) suffices. For each projection in this window, the transverse coordinate can occur only if \(DN-m^2\) is an exact integer square. The two signs of its square root supply the only possible \(t\). The inverse coordinates are \((Um-Vt)/D\) and \((Vm+Ut)/D\); they count only if integral. All window bounds can be obtained by integer roots and integer arithmetic.

Enumerating the two product directions per ordered pair in \(\mathcal D_R^2\) examines \(O(R^4)\) directions, with or without deduplication. Each has \(\sqrt D\le 2R^2\). Thus the bound on the number of integer projections is \(O(R^6N^\gamma)\). Operands have \(O(\log N)\) bits, and the cost per projection is polynomial in \(\log N\).

The two representations supplied by the promise are inequivalent under rotation by a Gaussian unit and conjugation. In the unique factorization of the Gaussian products, units change neither Gaussian prime choice, and conjugation changes both. Replacing \(z_2\) by \(\overline{z_2}\) changes only the second prime choice. Any norm-\(N\) representations in different classes therefore have those two choices, up to units and conjugation. To see the resulting split, observe
\[
  Z_+ Z_-=qz_1^2,\qquad
  Z_+\overline{Z_-}=pz_2^2.
\]
The norm-\(p\) integer \(z_1\) has coordinates \(a,b\ne0\); \(p\) divides neither \(2ab\) nor \(a^2-b^2\) because \(p=a^2+b^2\) is an odd prime and \(0<|a|,|b|<p\). Likewise for \(z_2\) and \(q\). Therefore gcds with the real and imaginary coordinates of the two products yield the proper factors, irrespective of unit or conjugation choices. It suffices to keep the first representation and the first one inequivalent to it. Any recovered factor is checked by exact division and, if certifying the prime pair, deterministic primality testing.

No directions, angles, or representations are supplied as additional input. If desired, the stated promise itself can also be certified or rejected within the same asymptotic bound. Fewer than two inequivalent representations in the prescribed windows, or failure of a valid prime split from the first two, rules it out by the proof. After a valid prime split, Gaussian gcds of the two representations, with and without conjugating one, give the norm-\(p\) and norm-\(q\) Gaussian primes up to units and conjugation. Testing their finite associates and conjugates against \(\mathcal D_R\) takes \(O(R^2)\) comparisons of real algebraic numbers of fixed degree: square the chord condition and use rational powers of fixed denominator. The ratio of the ordinary factors is checked separately. Without these optional checks, failure to recover factors is only failure on the limited scan, not a primality certificate.

## 3. Uniform supply of separated prime pairs

We use the dyadic lower bound in the proof of [Harman–Lewis, *Gaussian primes in narrow sectors*, Theorem 2](https://doi.org/10.1112/S0025579300014388). Their §2 defines the sieve sets on the norm shell \([Y/2,Y)\), and the conclusion on p. 134 bounds the prime count in that shell below by a fixed positive multiple of the angular proportion times the unrestricted prime count. In particular, a sector of aperture \(Y^{-0.381}\) in the first quadrant contains \(\gg Y^{0.619}/\log Y\) Gaussian primes of norm in \([Y/2,Y)\), uniformly in the sector's initial angle. We use angles in a fixed compact subinterval of \((0,\pi/4)\), so these are off-axis Gaussian primes with rational prime norms. Each such prime norm is counted once: its Gaussian conjugate has, after a unit rotation into the first quadrant, the complementary angle in \((\pi/4,\pi/2)\).

For (1), restrict the directions to primitive lattice points in a fixed proportion-sized rectangle with \(u\) between \(R_0/2\) and \(R_0\) and \(v\) between \(R_0/8\) and \(R_0/4\), where \(R_0=\max(4,\lfloor X^{2\rho}\rfloor)\). For unbounded \(R_0\) the count is \(\gg R_0^2\): inclusion-exclusion by the gcd gives a main term of rectangle area times \(\sum_{d\ge1}\mu(d)/d^2=1/\zeta(2)>0\), with error \(O(R_0\log R_0)\). For \(R_0=4\) one can just take \(2+i\). Distinct primitive directions have angular spacing at least \(1/(2R_0^2)\), by taking the determinant of their two coordinate vectors. For the displayed range of \(\rho\), this dominates \(X^{-0.381}\).

Apply the dyadic lower bound at \(Y=X\) for the first factor and \(Y=4X\) for the second, in sectors beginning at the chosen angles. Their sectors are pairwise disjoint at each scale. Each factor list has \(\gg R_0^2 X^{0.619}/\log X\) primes, and the lists belong to disjoint norm windows. All pairs give distinct products by ordinary unique factorization. Since \(X^2\le N<4X^2\), \(R_0\le R\) and \(X^{-0.381}\le 2N^{-\sigma}\); an angular distance at most this aperture also bounds the chord distance. This proves (1) with parameters chosen consistently from \(N\) in the recovery.

## 4. Nonaxis family and exclusions

The same fixed-angle argument with \(w=2+i\) for both factors proves the lower bound \(\gg X^{1.238}/\log^2 X\) even after the following exclusions: either prime is within \(X^\eta\) of an ordinary square, for any fixed \(0<\eta<1/2\); or \(|q-\lambda p|\le X^\delta\), for any one of a fixed finite list of positive \(\lambda\) and any fixed \(0<\delta<1\). These exclusions show that bare near-square factors and fixed ratios are not required by this family.

Indeed, for a Gaussian integer in the thin sector at the scale in question, its projection and transverse coordinates with respect to \(w\) satisfy \(m^2+t^2=5p\), \(m\asymp\sqrt X\), and \(|t|=O(X^{0.119})\). If \(|p-s^2|\le X^\eta\), then
\[
 |m-\sqrt5\,s|=O\!\left(X^{\max(\eta,0.238)-1/2}\right).
\]
The numbers \(\sqrt5\,s\bmod 1\) for the possible \(s=O(\sqrt X)\) are separated by \(\gg X^{-1/2}\). This follows from \(|5h^2-j^2|\ge1\) when \(h\ne0\), applied to a nearest \(j\) to \(\sqrt5\,h\). It leaves \(O(X^{\max(\eta,0.238)})\) choices for \(s\), at most one \(m\) for each for large \(X\), and \(O(X^{0.119})\) choices of \(t\). Their total is \(o(X^{0.619}/\log X)\).

For the ratio exclusion, in any radial norm interval of length \(O(X^\delta)\) at scale \(X\), the possible \(m\)'s are within \(O(X^{-0.262})\) of the square roots of five times that interval, since \(t^2=O(X^{0.238})\). There are at most \(O(1+X^{\delta-1/2})\) such integers \(m\), and \(O(X^{0.119})\) choices for \(t\). This is \(o(X^{0.619}/\log X)\) second factors per first factor, uniformly over the fixed list. Combining the removals therefore preserves the order of the stated lower bound.

## Context and checks

The double-representation identities and factor extraction are classical Euler methods; see [McKee (1996)](https://doi.org/10.1112/blms/28.4.351), which extends Euler's idea to a general \(O(N^{1/3+\epsilon})\) method by varying the quadratic form and searching representations of multiples. [Overmars–Venkatraman (2019), §§3–4](https://doi.org/10.3390/mca24020062) explicitly uses the two Gaussian-product representations and general coordinate searches. The closely related short-arc literature includes [Cilleruelo–Granville](https://doi.org/10.4153/CJM-2009-057-2). We did not find this same thin Gaussian-prime promise and quantitative rational-direction coverage/cost bound in the works directly compared; this is not a priority claim.

Exact arithmetic checks verified the cap bound and inverse projection on 750 constructed Gaussian witnesses and the inequivalence and coordinate gcd identities on 1,953 pairs of small distinct prime norms. The argument and prime count do not rely on these finite checks.
