# Zero second last-coordinate coefficient

Use the notation, hypotheses and equation numbers of README.md. Assume β=0, with α≠0. We will normalize the two quadratics without shifting the principal position, then use two different restrictions of (5).

## 1. Linear normalization

The restriction of the linear part of R to ⟨x,z⟩, the radical of yt in the first four variables, is nonzero. Otherwise R would be a nonsingular quadratic in y,t alone and could not be balanced. Change basis on (x,z) and take the inverse transpose on (y,t) to make that restriction z. This preserves xy+zt. It preserves the quadratic part of yt as well, since the determinant of the two-bit map is one; linear terms may change. Thus R now has the form yt+z+γy+δt+r₀. Replace z by z+γy+δt and x by x+γt as new coordinates. The new xy+zt differs from the old by δt, and R becomes yt+z+r₀.

Take α as b and any independent second coordinate c, and absorb the remaining linear part of A on x,y,z,t into b. In these coordinates

    A=xy+zt+b+a₀,          R=yt+z+r₀.

All changes are linear and the two constants are retained.

## 2. A common sign polynomial

On a fixed fiber (A,R)=(i,j) one has

    z=j+r₀+yt,       b=i+a₀+xy+(j+r₀)t+yt.

The free variables are x,y,t,c. An affine function vanishing on this fiber has zero c coefficient. In the substituted expression the coefficient of xy forces its b coefficient to vanish, and yt then forces its z coefficient to vanish. All remaining terms are affine on the free variables, so the entire function is zero.

Use the common exponent

    η=xt+yc.

In the sum (4) over the fiber, summing over c selects exactly one value of y, with factor two. At fixed y the displayed z and b are affine in x,t; the remaining sum is the Walsh transform of xt up to affine terms, of magnitude two. This gives (4), and the affine freedom argument proves (5).

## 3. Two incompatible consequences of the same identity

First take the coefficient of bc in (5). For V this is the projection parity to x,y,z,t. The contribution of U is affine. All f_d are independent of c, and each has b coefficient R or 1+R. The coefficient of b in F=A+R+AR is 1+R. We therefore have, for some affine function L on x,y,z,t and some constant k,

    [bc] V = y(1+R) + L + kR.

It vanishes wherever R=1, since V is supported in the simultaneous zero fiber. Thus L+k vanishes on all of R=1. This set affinely spans the four-space: substituting z=1+r₀+yt into an affine relation first kills the coefficient of z by the term yt, and then all remaining coefficients. Hence L=k and

    [bc] V = (y+k)(1+R).                                                (6)

This projection has exactly four ones: y=1+k, z=yt+r₀, x and t free. Each requires at least one point of V above it. Since wt(V)≤4, **all** points of V have y=1+k.

Now fix any y and c. As a polynomial on x,z,t,b each f_d has degree at most two. Indeed A has only the quadratic term zt, R is affine and zt times its linear part yt+z still has degree at most two after fixing y and reducing squares. Thus U and every ℓ_d f_d have degree at most three on this slice. The coefficient of bz in F is one from AR, for every fixed y,c. Multiplication by η=xt+yc therefore gives coefficient one at xztb. Equation (5) forces V to have this same coefficient, which is the parity of V on that four-variable slice (every proper monomial sums to zero). Each slice must contain an odd number of points, even when y=k. This contradicts (6) and excludes β=0.
