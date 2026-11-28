# Degree transfer for bounded-height multiples under a separated dilation

For a nonzero integer polynomial \(P\) and an integer height bound
\(h\ge1\), let
\[
 d_h(P)=\min\{\deg F:0\ne F\in P\mathbb Z[X],\
                      \|F\|_\infty\le h\},
 \qquad \min\varnothing=+\infty .
\]
Here \(\|F\|_\infty\) is the largest absolute coefficient. We use
actual degree and divisibility in \(\mathbb Z[X]\) throughout.
This distinguishes the least degree at a prescribed height from
the least attainable height with no degree bound.

## 1. The composition law

Let \(Q,C\) be nonzero integer polynomials, \(d=\deg Q\), and assume
\(d_h(Q)<\infty\). Put \(r=r_Q(h)=d_h(Q)-d\). Thus \(r\) is the least
degree of a nonzero multiplier of \(Q\) whose product has height at
most \(h\). Assume an integer \(K\ge1\) bounds the coefficient height
of **every** multiplier \(A\in\mathbb Z[X]\) with
\(\|QA\|_\infty\le h\). For example, a uniform division estimate
\(\|QA\|_\infty\ge\kappa\|A\|_\infty\), with \(\kappa>0\), allows
\(K=\lfloor h/\kappa\rfloor\).

**Theorem 1.** For every integer \(m>d+r\),
\[
 d+r+m\,d_K(C)
   \ \le\ d_h\big(Q(X)C(X^m)\big)\
   \le\ d+r+m\,d_1(C).                          \tag{1}
\]
In particular if \(K=1\), or if \(d_K(C)=d_1(C)\), the two sides
give the exact degree. If \(d_K(C)=+\infty\), no nonzero product
is possible at height \(h\), even without the separation condition
on \(m\). If \(d_h(Q)=+\infty\), no product is possible either.

*Proof.* In the upper bound there is nothing to prove when
\(d_1(C)=+\infty\). Otherwise choose \(A_0\) of degree \(r\) with
\(\|QA_0\|_\infty\le h\), and a nonzero height-one multiple \(E\) of
\(C\) of degree \(d_1(C)\). The shifted copies of \(QA_0\) in
\[
 F=(QA_0)(X)\,E(X^m)
\]
are disjoint because the spacing \(m\) exceeds \(\deg(QA_0)=d+r\).
Thus \(\|F\|_\infty\le h\), it is divisible by \(Q(X)C(X^m)\), and
its degree is \(d+r+m\,d_1(C)\).

For the lower bound, cancel \(Q\) in any candidate \(F=QA\).
The condition is exactly \(C(X^m)\mid A\); there is no coprimality
assumption on \(Q\) and \(C(X^m)\). Write the unique decomposition
\[
 A(X)=\sum_{s=0}^{m-1}X^s A_s(X^m).
\]
The ring \(\mathbb Z[X]\) is free over \(\mathbb Z[X^m]\)
on \(1,X,\ldots,X^{m-1}\), so \(C(X^m)\mid A\) holds if and only if
\(C(T)\mid A_s(T)\) in \(\mathbb Z[T]\) for every \(s\). Any nonzero
column \(A_s\) has height at most \(K\), hence degree at least
\(n=d_K(C)\). If \(n=+\infty\) this is impossible.

If \(r=0\), even a single nonzero column forces
\(\deg A\ge mn\), as desired. For \(r>0\), suppose instead
\(\deg A<mn+r\). Since \(m>r\), every nonzero column has degree exactly
\(n\) and \(s<r\). Regroup the same coefficients into rows:
\[
 A=\sum_{j=0}^n X^{mj} B_j(X),\qquad \deg B_j<r.
\]
All the blocks \(X^{mj}QB_j(X)\) then have disjoint supports,
because \(d+r-1<m\). Every nonzero \(B_j\) would itself give a
multiplier of degree less than \(r\) with \(\|QB_j\|_\infty\le h\),
which contradicts the definition of \(r\). Therefore
\(\deg F=d+\deg A\ge d+r+mn\), completing the proof.

This proof does not discard powers of \(X\) in a column known to
be divisible by \(C\), since \(C\) may require those powers.
Equivalently, if \(Q=X^vQ_0\) and \(C=T^u C_0\), the answer shifts
by \(v+mu\), the minimum multiplier degree \(r\) is unchanged,
and \(d_j(C)=u+d_j(C_0)\) for every height bound \(j\).
No primitivity or nonzero constant term is required.

The condition \(K=1\) can be certified directly, without computing
a general reduced height. In particular \(h/\kappa<2\) suffices
under the displayed division estimate. There are also integer
certificates: if, after a sign change, a centered polynomial has
coefficient \(c>0\) at its center and skew-symmetric off-center
coefficients, then
\[
 \sum_i a_i(QA)_{i+\text{center}}=c\sum_i a_i^2.
\]
At height \(h=c\) the left side is at most
\(c\sum_i|a_i|\), hence all integer \(a_i\) are in \(\{-1,0,1\}\).
The equality in (1) therefore applies to such a height when
there exists a nonzero feasible multiplier.

## 2. All shortest witnesses in the matching case

Suppose \(n=d_K(C)=d_1(C)<\infty\). The coefficient matrix of any
shortest multiplier \(A\) is supported on the rectangle
\(0\le j\le n,\ 0\le s\le r\), where entry \(a_{j,s}\) appears at
position \(mj+s\). Each column, if nonzero, is a degree-\(n\)
multiple of \(C\) of height at most \(K\). Each row, if nonzero,
is a degree-\(r\) multiplier of \(Q\) at the height bound \(h\).
Conversely every nonzero matrix with these properties is a
shortest witness. For necessity, the same degree argument as in
Section 1 puts every nonzero column in this rectangle and at
its exact degree bound; since \(m>d+r\), its rows give separate
products by \(Q\). For sufficiency, divisibility is columnwise
and height is tested in the disjoint row products. At least one
nonzero column has its highest coefficient at \(j=n\); that row
is therefore nonzero and has degree \(r\). This forces the exact
degree \(mn+r\) for \(A\).

When \(K=1\) and the degree-\(r\) multipliers of \(Q\) at height
\(h\) consist of just \(A_0,-A_0\), there is a simpler exact
bijection:
\[
 E(T)\ \longmapsto\ Q(X)A_0(X)E(X^m)
\]
between the degree-\(n\) ternary multiples of \(C\) and all
shortest bounded-height multiples of \(Q(X)C(X^m)\).
Indeed every nonzero row is a signed copy of \(A_0\).
One nonzero coefficient of \(A_0\) is \(1\) or \(-1\), so its
column forces \(C\mid E\). Conversely any such \(E\) gives the
matrix, and multiplication by the nonzero \(QA_0\) is injective.

As a benchmark take \(Q=(X-b)(bX-1)\), \(b\ge3\), and
\(h=b^2-b+1\). The product of the two linear division gaps is
\((b-1)^2\), so \(K=1\) at this height. Here \(r=1\):
\(Q\) itself has height \(b^2+1\) and \(Q(1+X)\) has height \(h\).
The only degree-one multipliers allowed in the ternary box are
\(1+X\) and its negative: one nonzero coefficient would have
the height of \(Q\), and opposite signs add rather than
cancel in a middle coefficient. For \(C(T)=(T-1)^k\) and
\(m>3\), the exact degree is
\[
 3+m\,d_1((T-1)^k)
\]
and the bijection applies. The term \(d_1((T-1)^k)\) is the
classical height-one prescribed-vanishing problem of
Borwein–Mossinghoff and earlier authors, not solved here.
Known bounds there transfer to these simultaneous constraints.
This quantifies the distinction between a root-of-unity
constraint that cannot increase the unrestricted minimum height
and the degree delay required to attain that height.

## 3. Why the matching hypothesis cannot be dropped

Take \(Q=2X^2-5X+2\), \(C(T)=(T+1)^2\), and \(h=4\).
Here \(d=2,r=1\), since \(Q\) has height 5 and \(Q(1+X)\)
has height 3. The linear factors of \(Q\) give division
bound \(\kappa=1\), hence \(K=4\). One has \(d_1(C)=3\):
degree 2 multiples are nonzero integer constants times \(C\)
and have height at least 2, while \((1-T)C\) has height 1.
In this case the upper bound \(3m+3\) is not exact.
In fact, for every \(m\ge3\) the exact degree is \(3m+1\).

For the upper bound take \(B(X)=1+X+\cdots+X^{m-1}\) and
\(F=(QB)(X) C(X^m)\). The coefficients of \(P=QB\) at indices
\(0,1,2,\ldots,m-1,m,m+1\) are \(2,-3,-1,\ldots,-1,-3,2\).
Consequently the first two residue columns of \(F\) are
\(C(T)(2-3T)\) and \(C(T)(-3+2T)\), each of height 4.
The remaining columns are \(-C(T)\), of height 2.
The degree is \(3m+1\).

For the lower bound, if \(F=QA\) has degree less than \(3m+1\),
then \(\deg A\le3m-2\). Since \(C(X^m)\mid A\), all its residue
columns have degree at most 2 and are scalar multiples of \(C(T)\).
Equivalently \(A=C(X^m)B(X)\) with \(\deg B\le m-2\).
The bound \(\|A\|_\infty\le4\) from \(\kappa=1\) gives
\(|b_i|\le2\), because the middle block of \(A\) is \(2B\)
and these blocks do not overlap. Because \(C(0)=1\), we may
remove a common initial power of \(X\) from \(B\), preserving
the height and only reducing the degree, and change sign to
ensure \(b_0>0\). Now \(\deg (QB)\le m\), so residue positions
1 and 2 of \(QB\) do not wrap and their products with \(C(T)\)
have height twice the absolute value of the corresponding
coefficient. The height bound first requires
\(|2b_1-5b_0|\le2\), forcing \(b_0=1,b_1=2\).
At position 2 the requirement is then \(|2b_2-8|\le2\),
impossible for \(|b_2|\le2\). This also treats \(m=3\),
where missing coefficients are zero. The short exception
arises from overlap across a residue boundary, not from a failure
of columnwise divisibility.

## 4. Scope

The theorem is an extremal degree identity and a witness
description under its stated hypotheses. In the matching case
it transfers an available value of \(d_1(C)\); it does not
provide a uniform efficient method for computing \(d_1(C)\)
for arbitrary \(C\), or a small dense witness when the binary
encoding of \(m\) is much shorter than the degree of the result.
In applications to polynomial observation boxes, a difference
of coefficient height at most \(h\) and degree below the stated
minimum cannot be a nonzero multiple of the divisor. Sharpness
of the full observation threshold should not be conflated with
sharpness after imposing a smaller symmetry subspace.
