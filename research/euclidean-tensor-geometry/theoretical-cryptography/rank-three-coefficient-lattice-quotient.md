# A planar quotient for rank-three coefficient lattices

A standard rank-three lattice of quadratic coefficients has a distinguished linear vector. To obtain a short vector with nonzero quadratic coefficient, one need not first show that this linear vector is the shortest in the lattice. An explicit planar quotient gives the exact projected minimum and a short lift. The planar Hermite constant is asymptotically sharp within these coefficient lattices, not just among unrestricted plane lattices.

This note treats only the coefficient-lattice question. It does not construct an integer divisor, choose a distinguished residue class, or improve the bit-complexity bound for general integer factorization.

## 1. Exact quotient and constructive bound

Let \(N\ge 2\) and \(m,X\ge1\) be integers, with \(\gcd(m,N)=1\). Take \(j\in\mathbb Z\). Cancel \(\gcd(j,m)\) from \(j/m\), retaining \(X\); use the resulting \(j,m\) throughout. Thus \(\gcd(j,m)=1\), including \(j=0,m=1\). Define
\[
 \Lambda=\{(c,bX,aX^2):a,b,c\in\mathbb Z,\quad
              m^2c-jmb+j^2a\equiv 0\pmod N\}.
\]
If \(t\equiv j/m\pmod N\), this is the same lattice as the coefficient vectors of the integer span of \(N,x+t,(x+t)^2\) with degree weights \(1,X,X^2\): both are exactly the quadratic polynomials that vanish at \(-t\) modulo \(N\). Conversely, expanding any such polynomial in the basis \(1,x+t,(x+t)^2\) shows that its constant term in that basis is divisible by \(N\).

Put
\[
 w=(j,mX,0),\quad W=\|w\|,\quad d=X^2,\quad D=\frac{NX}{W},
 \quad h\equiv j^2N^{-1}\pmod m,\quad 0\le h<m,
 \quad s=\frac{Nh-j^2}{m}.
\]
For \(m=1\) use \(h=0\). In orthonormal coordinates along the third coordinate axis and along \((mX,-j,0)/W\), the orthogonal projection of \(\Lambda\) onto \(w^\perp\) is
\[
 Q=\{(da,D(u+(s/N)a)):a,u\in\mathbb Z\}.                     \tag{1}
\]
Its covolume is \(dD\). Let \(\rho\) be the minimum norm among the vectors of \(Q\) with first coordinate nonzero. Let \(\mu\) be the minimum norm among vectors of \(\Lambda\) with third coordinate nonzero. There is a deterministic bit-polynomial computation of \(\rho^2\) and of a vector \(v\in\Lambda\) with nonzero third coordinate such that
\[
           \rho^2\le\mu^2\le\|v\|^2\le \rho^2+\frac{W^2}{4}.             \tag{2}
\]
In particular, if \(d/D<\sqrt 3/2\), then
\[
                       \|v\|^2\le \frac{2}{\sqrt 3}\,dD+\frac{W^2}{4}. \tag{3}
\]
No shortest-vector assumption on \(w\) enters these statements. For arbitrary \(d,D>0\) in (1) one always has the alternative bound \(\rho^2\le d^2+D^2/4\).

**Derivation.** For \((c,bX,aX^2)\in\Lambda\), write \(Nk=m^2c-jmb+j^2a\). Reduction modulo \(m\) shows that \(k=ha+mu\). The projection coordinates are
\[
  \left(X^2 a,\ \frac{X}{W}(mc-jb)\right),\qquad
  mc-jb = (Nk-j^2a)/m=Nu+sa.
\]
Conversely \(mc-jb=y\) is soluble for every integer \(y\), by \(\gcd(j,m)=1\). Its lifts differ precisely by integer multiples of \(w\). This proves (1) and identifies the projection kernel as \(\mathbb Z w\). Orthogonality gives the lower bound in (2). After lifting a shortest permitted projected vector, choose the nearest translate by \(\mathbb Z w\), leaving a parallel component at most \(W/2\). This proves the upper bound in (2).

**Constructing the projected minimum.** Gauss reduction in the plane gives a basis \(e_1,e_2\) with
\[
   \|e_1\|\le \|e_2\|,\qquad
   |e_1\cdot e_2|\le\|e_1\|^2/2.
\]
For \(x e_1+y e_2\) with \(|y|=1\), minimizing over \(x\in\mathbb Z\) gives a vector of length \(\|e_2\|\). For \(|y|\ge2\), its perpendicular component relative to \(e_1\) already has length at least
\(2(\|e_2\|^2-\|e_1\|^2/4)^{1/2}\ge\sqrt3\|e_2\|\).
Thus \(e_1\) is shortest nonzero, and \(e_2\) is shortest among vectors not on the line of \(e_1\). Take \(e_1\) if its first coordinate is nonzero; otherwise the excluded line is that of \(e_1\) itself, and take \(e_2\).

No rounding of real lengths is needed. Multiplying the squared norm in (1) by \(W^2\) gives the integer binary form
\[
             W^2X^4a^2+X^2(Nu+sa)^2 .                                 \tag{4}
\]
Its coefficients have \(O(B)\) bits for total input bit length \(B\). Exact reduction of a positive-definite integral binary form, including its integral change of basis, is bit-polynomial. One can use ordinary Gauss reduction or [Schönhage's fast binary-form reduction](https://doi.org/10.1145/120694.120711). The remaining operations are extended gcd, exact rational comparisons and nearest-integer rounding. Lift sizes have polynomial bit length, since the reduced form yields vectors no longer than the longer initial basis vector of (4), which bounds \(|a|\) and \(|Nu+sa|\), hence \(|u|\). The lift computes one vector with the bound (2); it does not assert that this nearest lift is necessarily the exact minimizer in \(\Lambda\).

Finally \(dD=\|e_1\|\|e_2^\perp\|\ge(\sqrt3/2)\|e_1\|^2\). When \(d/D<\sqrt3/2\), this puts a shortest vector strictly below \(D\), the minimum nonzero length on the excluded vertical line. Thus \(\rho=\|e_1\|\) and (3) follows. Setting \(a=1\) and rounding \(u\) directly gives the alternative bound.

### An enlarged coefficient range

For \(0\le j<m\), \(m\ge2\), \(1\le X\le\sqrt{N}/m\), one has
\[
 \frac{d}{D}\le\frac{\sqrt2}{m}<\frac{\sqrt3}{2},\qquad
 \frac{W^2}{dD}=\frac{W^3}{NX^3}\le 2^{3/2}\frac{m^3}{N}.
\]
Consequently the construction yields \(\|v\|=O(X\sqrt{N/m})\), for example throughout \(m^3\le N\). This includes \(X=\lfloor\sqrt N/m\rfloor\) and values of \(m\) substantially larger than \(N^{1/4}\) while \(m\le N^{1/3}\). The conclusion is about a single displayed lattice, not the cost of a search over residues.

The designated vector can actually fail to be shortest in that range. Take \(j=1\), \(N=m^3\lfloor\sqrt m\rfloor+1\), \(X=\lfloor\sqrt N/m\rfloor\), and let \(m\) grow. Then \(h=1\), and \((a,u)=(1,0)\) in (1) has norm \(O(N/m^2)=o(W)\). Its nearest lift has length at most \((o(W^2)+W^2/4)^{1/2}<W\). Hence the result is not just an assertion that the old shortest-vector assumption follows automatically.

## 2. Sharpness within the same coefficient lattices

Let \(\gamma_2=2/\sqrt3\). There is an explicit family with \(j=1\), \(X=\lfloor\sqrt N/m\rfloor\), \(m\to\infty\) and \(m^3=o(N)\), for which
\[
                  \frac{\rho^2}{dD}\longrightarrow \gamma_2,\qquad
                  \frac{\mu^2}{dD}\longrightarrow \gamma_2.              \tag{5}
\]
Thus even the best possible choice of a nonlinear coefficient vector cannot uniformly improve the main scale or the constant of (3) in the regime where \(W^2=o(dD)\).

For an integer \(k\to\infty\), take \(h=4\lfloor k/(2\sqrt3)\rfloor\), set \(m=(k+1/2)h+1\), and take \(N=m^5+r\) with \(0<r<m\) representing \(h^{-1}\bmod m\). This is possible: writing \(h=4b\) gives \(m=4bk+2b+1\), and any common divisor of \(4b\) and \(2b+1\) divides 2 and is odd. Thus \(h\) is the chosen residue in (1) and \(s/N=(h-1/N)/m\). Write \(\alpha=s/N\), \(\eta=d/D\). We have \(\eta\sim 1/m\) and \(W^2/(dD)\to0\).

Use the quotient basis with integer labels \((a,u)=(1,0),(k,-1)\); its change-of-basis determinant has absolute value 1. Upon division by \(\sqrt{dD}\), these vectors are
\[
   (\sqrt\eta,\alpha/\sqrt\eta),\qquad
   (k\sqrt\eta,(k\alpha-1)/\sqrt\eta).
\]
Since \(h/k\to 2/\sqrt3\) and \(k\alpha-1=(-h/2-1-k/N)/m\), the vectors converge to
\[
              (0,\sqrt{\gamma_2}),\qquad
              (\sqrt{\gamma_2}\sqrt3/2,-\sqrt{\gamma_2}/2).
\]
This is a basis of the unit-covolume hexagonal lattice. Its shortest squared length is \(\gamma_2\), since the corresponding quadratic form is \(\gamma_2(x^2-xy+y^2)\). Shortest lengths converge with the bases: invertibility of the limit gives a uniform positive lower bound on the least singular value nearby, so only a fixed finite set of integer labels can compete with the length of the first basis vector. Meanwhile the length of the excluded vertical primitive vector divided by \(\sqrt{dD}\) is \(1/\sqrt\eta\to\infty\). This proves the first limit in (5). Equation (2) gives the second.

## 3. Checks and relation to prior work

The direct comparison is [Gao, Feng, Hu and Pan, arXiv:2512.19076v1, §4.1, Eq. (4.1) and Lemma 4.4](https://arxiv.org/html/2512.19076v1#S4.SS1). Their basis is precisely the weighted coefficient span above. Their lemma shows that the distinguished linear vector is shortest in its stated parameter range, then uses a second reduced vector. The increment here is the exact quotient normal form (1), the constructive bound without that prerequisite, the larger displayed coefficient range, and the sharpness within the arithmetically constrained family. Orthogonal projection, Gauss reduction, and the planar Hermite constant are classical. No general priority claim or modification to the full algorithm in that paper is made.

Independent ways to check the finite formulas, using only small abstract lattices:

1. Use \(N=2,\dots,46\), original \(m=1,\dots,13\) with \(\gcd(N,m)=1\), \(0\le j<m\), and \(X=1,\dots,5\). Reduce \(j/m\). For each tuple, compare the Gauss result for (4) with a direct minimum over positive \(a\), choosing \(u\) nearest to \(-sa/N\). Writing \(C_1\) for the value of (4) at \(a=1\) with its nearest choice of \(u\), a valid finite upper endpoint for \(a\) is \(\lfloor\sqrt{C_1/(W^2X^4)}\rfloor\). Negative \(a\) gives the same lengths by sign. There are 12,925 comparisons in this grid.
2. For its subgrid \(N\le17,\ X\le3\), enumerate integer triples in the ellipsoid \(c^2+X^2b^2+X^4a^2\le\|v\|^2,\ a>0\) from the nearest-lift ceiling. Apply the defining congruence directly, without the quotient. All 2,799 minima fall between \(\rho^2\) and the ceiling; the grid visits 174,899 coefficient triples using exact integer square-root bounds.
3. For \(k=16,64,256,1024,4096\) in the sharpness family, the squared projected ratios \(\rho^2/(dD)\), rounded, are respectively \(0.970207,\ 1.116257,\ 1.138400,\ 1.151781,\ 1.154156\), to compare with \(2/\sqrt3=1.154701\ldots\). The norm of the nearest lift differs by less than \(W^2/4\) in squared length, as required by (2). The values are checks of the formula, not the proof of (5).
