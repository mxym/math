# The four-dimensional clipped family is not a standard ball interface

This note audits the geometric inputs of the [four-dimensional clipped quadratic count identity](https://github.com/mxym/math/blob/b1a9a90f13dee2e969e80f75e74ae5a9862c0dde/research/euclidean-tensor-geometry/theoretical-cryptography/four-dimensional-unitary-divisor-count-identity.md). The new conclusion is a uniform arithmetic obstruction: **even before the box is applied, no nonempty positive-radius member of the family is a Euclidean ball in any rational affine coordinates**, even allowing an arbitrary overall change of radius. In the clipped case, active planar boundary pieces provide a separate real-affine obstruction. These are statements about a particular geometric interface, not lower bounds for any counting algorithm.

## 1. A square-class obstruction over the rationals

Keep $N\ge2$, $B=N^2+1$, $D=NB$, $T=4N^2$, and $S=8(T+1)^2$. After translation to the common centre, the homogeneous quadratic form is
$$
Q_N(x,y,u,w)=D(x^2+y^2+u^2)+Nxy+B(x+y)u+w^2/S .
$$
Write $A_N$ for the symmetric matrix of the form, so the cross terms $xy,xu,yu$ correspond to off-diagonal entries $N/2,B/2,B/2$. For any rational nonsingular matrix $L$ and positive rational scale $\lambda$, an identity $A_N=\lambda L^{\mathsf T}L$ implies that $\det A_N=\lambda^4(\det L)^2$ is a rational square. The same necessary condition holds even if the scalar is initially allowed to be real: comparison of a positive diagonal entry of $A_N$ with its counterpart in $L^{\mathsf T}L$ makes $\lambda$ rational.

In fact $\det A_N$ is **never** a square for $N\ge2$. To compute it, split the first two coordinates into their normalized sum and difference over $\mathbb R$. The antisymmetric coordinate has diagonal coefficient $D-N/2$ and decouples. The remaining block in the sum and $u$ has diagonal coefficients $D+N/2,D$ and off-diagonal entry $B/\sqrt2$. The last coordinate has coefficient $1/S$. Consequently
$$
\begin{aligned}
\det A_N&=\frac{(D-N/2)(D(D+N/2)-B^2/2)}{S}\\
 &= \frac{2NB\,U\,V}{(8(T+1))^2},\qquad
 U=2N^2+1,\quad V=2N^4+2N^2-1 .
\end{aligned}\tag{1}
$$
Note that $\gcd(2NB,UV)=1$, not that $U,V$ need be coprime to each other. In detail, $U\equiv1\bmod N$, $U=2B-1$, $V=2N^2B-1$, and both $U,V$ are odd. Thus a square in (1) forces $2N(N^2+1)=2NB$ itself to be an integer square.

If $N$ is even, $B$ is odd and coprime to $2N$, so $B$ would have to be a square. But $N^2<N^2+1<(N+1)^2$. If $N$ is odd, $\gcd(N,B/2)=1$; the square condition becomes that $N(B/2)$ is a square. Both factors would have to be squares, so $N=a^2$ and $a^4+1=2b^2$. The classical Fermat quartic implies $a=b=1$; see [Wachs 1938, Corollaire I](https://www.numdam.org/article/BSMF_1938__66__164_0.pdf). That gives $N=1$, excluded. This odd case uses the quartic theorem rather than asserting that local information at $2$ alone suffices.

For completeness, a real affine map carrying a full ellipsoid to a Euclidean ball must carry its centre to the ball centre by uniqueness of central symmetry. Its linear part then makes the two homogeneous forms proportional: the common boundary fixes the radial length in every direction. The displayed determinant test therefore excludes any rational affine map taking an uncut ellipsoid to a standard ball, for any translation and any output radius. In particular no change by a unimodular integer basis, or by a rational basis even without the unimodularity condition, does this. The obstruction concerns a **direct same-dimensional affine change of coordinates**; it does not rule out multi-query comparisons, nonlinear identities, or transforms to a different counting model.

## 2. Clipping and the lattice after a real spherical change of coordinates

In the range of the count identity, every point of the base box at height $t=T$ strictly satisfies each quadratic inequality. Indeed $P/D\le3N^2+2+2N$ throughout the base box, so
$$
G(x,y,u,T)\le -D(N^2-2N-2)+T^2/S<-1/2
$$
for $N\ge3$. When $R>2$, the top face thus contains a relatively open three-dimensional patch of boundary of each clipped body. An invertible real affine map preserves the presence of boundary segments, so even over $\mathbb R$ neither clipped body can be sent to a Euclidean ball. When $R=2$, the box is already lower dimensional and cannot be sent to a full four-ball either. This argument is independent of (1).

One can of course take a real square root of $A_N$ and use it to make the **uncut** shape Euclidean. The transformed points then lie in a lattice with Gram matrix $A_N$, not in the ordinary standard lattice, and the clipping hyperplanes must still be retained. This is a legitimate ball-with-metric-and-strips reformulation; it is not the fixed standard-lattice full-ball counting interface. Removing the clipping in either representation is also not justified: reflection about the integer centre shows the two uncut counts are both odd and their parity difference is zero, while the clipped difference need not be even.

## 3. What the checked counting and optimization theorems actually accept

* [Barvinok 1994](https://doi.org/10.1287/moor.19.4.769) counts integer points in bounded fixed-dimensional rational polyhedra. [Xin–Zhang, arXiv:2608.11709v2, §1 and conclusion](https://arxiv.org/html/2608.11709v2) give a different polynomial-time method via rational shifted simplicial cones and integer exponents. Neither input hypothesis includes a sublevel of a positive-definite quadratic form just because the coefficients are rational and the dimension fixed.
* [Khachiyan–Porkolab 2000, Theorem 1.2](https://www.math.ucdavis.edu/~deloera/MISC/LA-BIBLIO/trunk/Khachiyan/00230207.pdf#page=2) does accept fixed-dimensional convex semialgebraic feasibility and coordinate optimization in the binary model. This applies to each of the two clipped bodies individually, with constant dimension and degree and coefficient size $O(\log N)$. It does not return counts or low bits; the theorem likewise does not count the set difference. The source itself separates exact counting from feasibility using a two-dimensional hyperbola example on p. 210.
* [Barvinok, §6](https://sites.lsa.umich.edu/barvinok/wp-content/uploads/sites/1434/2025/05/lecture.pdf) discusses exact counts of standard-lattice four-balls and the Jacobi four-squares formula. That comparison uses the entire exact count; the single centred ball parity is already fixed by reflection. No claimed poly-bit parity theorem for these clipped metrics follows from the formula. Equation (1) specifically forbids replacing the metric by a standard scalar metric via a rational affine change.

The scope is a check against these explicit mathematical interfaces. This is neither a claim that no other counting theorem exists nor that a more elaborate comparison with standard balls is impossible. No parity solver or factor recovery procedure is proposed.

## 4. Fixed arithmetic checks

Independently evaluating the $4\times4$ determinant by its Leibniz formula on the following fixed synthetic range checks the exact normalization in (1), the separated square-class factors and the clipping margin. The finite check is not used in the uniform proof.

~~~~python
from fractions import Fraction as F
from itertools import permutations
from math import gcd, isqrt, prod

def det(A):
    return sum(
        (-1)**sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))
        * prod(A[i][p[i]] for i in range(4)) for p in permutations(range(4))
    )

for n in range(1,513):
    B=n*n+1; T=4*n*n; D=n*B; S=8*(T+1)**2
    U=2*n*n+1; V=2*n**4+2*n*n-1
    Q=((D,F(n,2),F(B,2),0),
       (F(n,2),D,F(B,2),0),
       (F(B,2),F(B,2),D,0),
       (0,0,0,F(1,S)))
    W=2*n*B*U*V
    assert det(Q)==F(W,64*(T+1)**2)
    assert gcd(2*n*B,U*V)==1
    assert (isqrt(W)**2==W)==(n==1)
    if n>=3:
        assert -D*(n*n-2*n-2)+F(T*T,S)<-F(1,2)
print("PASS: 512 fixed determinant/gcd identities and 510 clipping bounds")
~~~~
