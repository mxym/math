# Sharp metric distortion bounds for a specified dyadic cyclotomic action

Fix a single integral cyclotomic rotation and an arbitrary positive lattice metric. How much can the metric have to change before that action becomes isometric? The answer depends sharply on whether one controls the generator, its inverse, or all its powers. In particular controlling every power by \(M\) does not give a linear-in-\(M\) bound with a dimension-independent constant. Even a fixed signed cycle in rank one over the cyclotomic ring needs a quadratic loss in one regime, and has a dimension-dependent transition at \(M\) of order \(\sqrt r\).

This concerns only quadratic forms on a given additive lattice and a fully specified integral action. It is not a reduction between lattice search problems or a statement about a noise distribution or particular construction.

## 1. Statement

Let \(r\ge2\) be a power of two and \(T\) the signed cycle on \(\mathbb Z^r\):
\[
 T e_i=e_{i+1}\ (0\le i<r-1),\qquad T e_{r-1}=-e_0 .
\]
Thus \(T^r=-I\) and its minimal polynomial is \(X^r+1=\Phi_{2r}(X)\). Write \(\|A\|_D\) for the operator norm using a specified positive quadratic form \(D\) as squared length. Define
\[
 s(D)=\inf_{Q(Tx)=Q(x)}\left(
       \frac{\sup_{x\ne0}Q(x)/D(x)}
            {\inf_{x\ne0}Q(x)/D(x)}
                           \right)^{1/2}.
\]
This is the minimum product of the length-distortion constants in two directions, and is unchanged by rescaling either metric. It is equivalently the least condition number of a similarity unitarizing \(T\) in the norm \(D\).

**Theorem.** For \(M\ge1\) the following extremal laws hold.

1. Over \(D\) with \(\|T\|_D\le M\), the maximum of \(s(D)\) is exactly \(M^{r-1}\).
2. Over \(D\) with \(\|T\|_D,\|T^{-1}\|_D\le M\), the maximum is exactly \(M^{r/2}\).
3. Put \(F_r(M)=\sup\{s(D):\max_{0\le k<r}\|T^k\|_D\le M\}\). Uniformly,
\[
 \frac1{64}\min(M^2,M\sqrt r)\ \le\ F_r(M)\ \le\
       \left(\frac{1+(r-1)M^2}{1+(r-1)M^{-2}}\right)^{1/2}
       \ \le\ \min(M^2,M\sqrt r).
\tag{1}
\]
The lower bound still holds with constant \(1/100\) if the metric is required to have an integral Gram matrix. The construction uses Gram entries of \(O(\log(r+1)+\log(M+1))\) bits after an allowed common rescaling. Moreover, as \(M\to\infty\) and \(M/\sqrt r\to0\), one has \(F_r(M)/M^2\to1\).

For \(r=2\) the actual all-power bound is \(F_2(M)=M\). For the lower bound and the asymptotic constant in part 3 at growing rank we use a pair of orthogonal, flat-coordinate vectors with small orbit cross-correlations. This is different from optimizing over the integral action itself.

## 2. Exact single-generator and two-sided laws

For any \(D\), the average
\[
                     Q(x)=\frac1r\sum_{k=0}^{r-1}D(T^k x)
\tag{2}
\]
is positive and \(T\)-invariant, because \(D(T^r x)=D(x)\). If only \(\|T\|_D\le M\) is given, \(\|T^k\|_D\le M^k\). For \(1\le k<r\), \(T^{r-k}T^k=-I\) gives the lower bound \(\|T^k x\|_D\ge M^{-(r-k)}\|x\|_D\). In (2) the upper sum \(\sum_{k=0}^{r-1}M^{2k}\) and the lower sum \(\sum_{k=0}^{r-1}M^{-2k}\) have ratio \(M^{2(r-1)}\). This proves the upper bound in part 1.

If the inverse generator is also bounded by \(M\), use \(d_k=\min(k,r-k)\). Both \(\|T^k\|_D\) and \(\|T^{-k}\|_D\) are at most \(M^{d_k}\). For even \(r\), \(d_{k+r/2\bmod r}=r/2-d_k\). Thus \(\sum M^{2d_k}/\sum M^{-2d_k}=M^r\), giving part 2's upper bound.

For a diagonal \(D\) in the integral basis \((e_i)\), all invariant \(Q\)'s have equal diagonal entries, since \(T\) permutes the basis up to sign. Testing \(Q/D\) on each \(e_i\), while the identity is admissible, shows exactly
\[
             s(D)=\sqrt{\max_i D(e_i)/\min_i D(e_i)} .
\tag{3}
\]
Use \(D(e_i)=M^{2i}\) in part 1 and \(D(e_i)=M^{2\min(i,r-i)}\) in part 2. For the first choice no forward ratio \(D(Te_i)/D(e_i)\) exceeds \(M^2\) (the wrap step decreases); for the second no forward or backward ratio exceeds \(M^2\). Equation (3) attains the claimed values. At \(r=2\) the second case already gives the stated exact all-power bound.

## 3. Upper bound from the whole orbit

For nonzero powers modulo \(r\) both their norm and the norm of their inverses are at most \(M\), while the zero power has norm one and no distortion. Hence (2) lies between
\[
    \frac{1+(r-1)M^{-2}}r D\quad\text{and}\quad
    \frac{1+(r-1)M^2}r D.
\]
This gives the first upper bound in (1). Replacing the denominator respectively by \(rM^{-2}\) or by 1, and the numerator by \(rM^2\), gives the next bound. For any single metric, conversely, \(\|T^k\|_D\le s(D)\): an invariant \(Q\) with \(cD\le Q\le CD\) yields \(\|T^k x\|_D^2\le(C/c)\|x\|_D^2\).

The basic quadratic upper bound is the finite form of the Day–Dixmier averaging argument; the point here is sharpness for this one multiplicity-free integral action and the rank transition, not unitarizability of finite groups.

## 4. Two flat directions force the optimal distortion

Use the unitary eigenbasis for the Euclidean form on \(\mathbb C^r\) in which \(T\) has eigenvalues \(\exp(\pi i(2j+1)/r)\), \(0\le j<r\). The eigenvectors can be chosen in conjugate pairs, with conjugation sending coefficient \(j\) to \(\bar x_{r-1-j}\). The real space is the fixed space of that conjugation. Every invariant quadratic form, extended to its Hermitian form in these coordinates, is diagonal because the eigenvalues are distinct.

Let \(u,v\) be orthogonal unit vectors in that real space, both with every coordinate of magnitude \(1/\sqrt r\). Define
\[
                  D=I+(S-1)uu^*+(S^{-1}-1)vv^*,\qquad S\ge1 .
\tag{4}
\]
This matrix in eigen-coordinates restricts to a real positive quadratic form. For every invariant \(Q\), \(Q(u)=Q(v)\) by the equal coordinate magnitudes. Since \(D(u)=S,\ D(v)=S^{-1}\), their two relative ratios differ by \(S^2\). The identity form meets this bound, so
\[
                             s(D)=S.
\tag{5}
\]
Put \(\mu=\max_k |u^*T^k v|\). The Euclidean operator corresponding to the \(D\)-norm of \(T^k\) is \(D^{1/2}T^kD^{-1/2}\). Split it into three-by-three blocks on \(u,v,\{u,v\}^\perp\). The only block with scaling factor \(S\) is from \(v\) to \(u\); its norm is at most \(S\mu\). All other blocks have norm at most \(\sqrt S\). Bounding the resulting block matrix by its scalar row and column sums gives
\[
                    \max_k\|T^k\|_D\le3\sqrt S+S\mu .
\tag{6}
\]
There is also a more precise bound useful in the large-rank regime:
\[
                    \max_k\|T^k\|_D\le\sqrt S+S\mu+6 .
\tag{7}
\]
The two blocks with scaling factor \(\sqrt S\) have pairwise orthogonal source spaces and pairwise orthogonal target spaces (the maps from the complement to \(u\) and from \(v\) to the complement). Their combined norm is therefore at most \(\sqrt S\). The six remaining blocks each have norm at most one.

## 5. A real flat pair with a small full orbit correlation

For \(r\ge4\) dyadic, put \(l=r/4\). Start with the standard Rudin–Shapiro pair \(P_1=R_1=1\), and for dyadic lengths double by \(P_{2l}=P_l+z^lR_l,\ R_{2l}=P_l-z^lR_l\). At each step both polynomials have coefficients in \(\{1,-1\}\) and \(|P_l(z)|^2+|R_l(z)|^2=2l\) for \(|z|=1\), by cancellation of the cross terms. Form first \(A(z)=(1-z^l)P_l(z)\) of coefficient length \(2l\), then
\[
                  B(z)= A(z)+z^{r-1}A(z^{-1}) .
\]
Its coefficients \(\epsilon_j\in\{1,-1\}\) are palindromic, sum to zero, and the two summands occupy disjoint halves of the coefficient range. On the unit circle \(|B(z)|\le4\sqrt{2l}=2\sqrt{2r}\).

Take \(u_j=1/\sqrt r,\ v_j=\epsilon_j/\sqrt r\). These are real vectors in the specified real form by palindromic symmetry, orthogonal because the signs sum to zero. The correlation for the \(k\)-th power is \(r^{-1}e^{\pi i k/r}B(e^{2\pi i k/r})\), so \(\mu\le2\sqrt2/\sqrt r\). Parseval also shows \(\mu\ge1/\sqrt{r-1}\) for any such orthogonal flat pair, so order \(1/\sqrt r\) cannot be improved for this certificate.

Let \(H=\min(M^2,M\sqrt r)\). If \(H/64\le1\), use the identity metric. Otherwise use (4) with \(S=H/64\), so by (6) the power bound is at most \((3/8+2\sqrt2/64)M<M\), while (5) is exact. The case \(r=2\) follows from \(F_2=M\). If \(M\to\infty\) and \(M/\sqrt r\to0\), instead use
\[
                 S=\big(M-2\sqrt2\,M^2/\sqrt r-6\big)^2 .
\]
It is positive and at least 1 for sufficiently large parameters along that limit, and (7) gives the required bound by \(M\). Then \(S/M^2\to1\), matching (1). No leading constant is asserted at the transition or when \(M/\sqrt r\) grows.

For the integral Gram restriction, work in the original coefficient basis and round every entry of (4) symmetrically to the nearest multiple of \(1/L\) for an integer \(L\ge4rS\) of size \(O(rS)\). The entrywise error is at most \(1/(2L)\); the operator-norm error is at most \(r/(2L)\), relative to a smallest eigenvalue \(1/S\). In particular the rounded form \(D'\) lies between \((3/4)D\) and \((5/4)D\). The power upper bound in the construction using \(H/64\) stays below \(M\) after multiplying by \(\sqrt{5/3}\). Every relative metric condition number changes by at most \(5/3\), so \(s(D')\ge\sqrt{3/5}\,s(D)\ge H/100\). Multiplying \(D'\) by \(L\) gives an integral Gram with entries of magnitude \(O(rS^2)\) and leaves all distortion and power bounds unchanged. The identity metric already works when \(H/64\le1\).

## 6. Relation and scope

For the familiar square dependence in the unrestricted theory, see [Pisier, similarity degree, Theorem 3.2](https://arxiv.org/abs/math/9706211) and the Day–Dixmier averaging principle discussed there. The flat polynomials used above are the classical [Rudin–Shapiro construction](https://opencourses.uoa.gr/modules/document/index.php?course=MATH5&download=%2F55b8c3719KvC%2F55ba1d1cT3C1%2F55ba1d7cNUi2%2F55ba2633Kc6b.pdf); the balanced and palindromic modification enforces orthogonality and the real form. The accompanying [simplex metric note](cyclotomic-simplex-metric-distortion.md) instead varies the integral action while holding a specific Euclidean lattice fixed. The present result fixes the integral signed cycle and varies the input metric, expressing exactly how orbit control relates to the expense of imposing an invariant metric.

The finite checker verifies the integer autocorrelation identity, the balancing construction, the exact diagonal examples, and the constants in the comparison. These checks are not a substitute for the constructions above.
