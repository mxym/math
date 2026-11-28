# Exact vertically quantified conic sets: rotations with Pell corrections

Let \(D>1\) be a square-free integer, \(K=\mathbf Q(\theta)\) with \(\theta=\sqrt D>0\), and write \(\bar a\) for the conjugate of \(a\in K\). Fix once for the field a positive integral norm-one unit \(\epsilon=u+v\theta>1\), where \(u,v\) are positive integers. We use \(\operatorname {Tr}(z)=z+\bar z\).

## 1. Input, exact output, and scope

The input is a finite Boolean formula \(\Phi(x,y)\) in signs (including zero) of rational polynomials of total degree at most two in \(x,y\), and optionally congruences of integer polynomials with fixed positive integer moduli. All variables range over the integers. For each sign polynomial of degree two in \(y\), write
\[
 A y^2+(Bx+E)y+C x^2+F x+G,\qquad A\ne0,\qquad
 \Delta(x)=(Bx+E)^2-4A(Cx^2+Fx+G).
\]
Assume:

1. None of these discriminants has degree exactly one.
2. A degree-two discriminant with positive leading coefficient either has rational square-root leading coefficient or has that square root in the same real quadratic field \(K\), for all the polynomials. There is no condition on the field of a square root of a constant discriminant. If no irrational slope occurs, choose any \(K\).

Both assumptions refer to the given coordinate \(x\); a shear mixing \(x\) and \(y\) is not an allowable way to make them hold. Their truth, and \(D\) when needed, are effective from the rational coefficients. The conclusion is for both tails of the **original** vertical projection
\[
 S=\{x\in\mathbf Z:\text{ there is }y\in\mathbf Z\text{ with }\Phi(x,y)\}.
\]

**Theorem.** There is an effective exact normal form for \(S\). Include a finite set of exceptional central integers. On each half-axis, write \(X=|x|=r+Mn\) in each of finitely many disjoint residue classes, \(n\ge n_r\). Introduce a default set specified by
\[
 \{\theta n\}\in U_r\subset\mathbf R/\mathbf Z,
\]
where \(U_r\) is a finite union of intervals of any endpoint convention and singleton points, all endpoints in \(K\) modulo \(\mathbf Z\). Full or empty \(U_r\) are allowed. The default set differs from \(S\) only by a specified finite set and two finite lists of one-sided families
\[
 X=c+\operatorname{Tr}(a\epsilon^k),\qquad
 k\ge k_0,\quad k\equiv k_1\pmod h,\qquad
 c\in\mathbf Q,\ a\in K,\ a>0,\ h\ge1 .
 \tag{1}
\]
Keep only integrality/residue phases incorporated in the displayed progressions, and merge the finitely many tails and single points by union on each sign. One list is added to the default and one removed; additions and removals are disjoint because they come from true discrepancies with the default. Tails can be made strictly increasing in \(X\) beyond their initial terms. Repetitions *within* either list need not be removed.

This is an effective description, with no complexity claim. On each half-axis the true set has a density in \(K\), the average of the lengths of the \(U_r\) over its residue classes. The tail corrections in \([1,H]\) comprise \(O(\log H)\) points, not an error bound for the rotation's discrepancy. One can decide emptiness and finiteness and list an entire finite set, for \(S\) or its complement. In particular \(\forall x\,\exists y\,\Phi(x,y)\) and \(\exists x\,\forall y\,\Phi(x,y)\) are decidable under these input conditions. We do not assert these statements for arbitrary discriminants or arbitrary mixed fields.

## 2. Stable real vertical cells

Congruences first split \(x\), then \(y\), into their residues modulo a common multiple of their moduli. On a fixed pair of residues the congruences in the Boolean formula become constants. Write \(y=s+M_0 Y\), where \(Y\) is the integer searched for; keep the parameter \(X=|x|\), replacing \(x\) by \(X\) or \(-X\) as appropriate. The degree assumptions are unchanged: the quadratic-in-\(Y\) discriminant becomes \(M_0^2\Delta(\pm X)\) and has the same applicable squareclass. Treat each \(y\)-residue separately until their finite disjunction is taken. In this proof \(Y\) denotes the search variable, including \(Y=y\) when no congruences are needed.

For large \(X\), the real vertical line has a stable ordered finite list of root sections of its sign polynomials and open sectors between successive sections, including unbounded sectors. Identically-zero polynomials and signs independent of \(Y\) just give constants on the large base interval. A sign polynomial linear in \(Y\) may have a zero leading coefficient at a bounded \(X\), which is left in the finite part. Section coincidences should be collapsed, not surrounded by spurious cells. Standard effective real-algebraic root ordering supplies these assertions: each explicit real root is a real semialgebraic function for all sufficiently large \(X\), each pairwise comparison has a semialgebraic subset of the real line as truth set, and the resulting finite interval/point decompositions give an effective common cutoff. Truth of the Boolean formula is constant on each resulting section or sector over the large base interval. Equivalently one can use a sign-invariant real cylindrical algebraic decomposition with \(X\) first. Include sections independently; the sectors used below are all open.

A root from a linear-in-\(Y\) sign polynomial has the form
\[
 Y=-\frac{C X^2+F X+G}{B X+E}.
\]
For \(B\ne0\) this is \(aX+c+O(X^{-1})\) with \(a,c\) rational. For \(B=0\), \(E\ne0\), it is an exact rational polynomial of degree at most two. A quadratic-in-\(Y\) root is \((-(BX+E)\pm\sqrt{\Delta(X)})/(2A)\). With \(\deg\Delta=2\) and positive leading coefficient \(d_2\), its expansion is \(aX+c+O(X^{-1})\), since
\[
 \sqrt{d_2 X^2+d_1X+d_0}
   =\sqrt{d_2}\,X+\frac{d_1}{2\sqrt{d_2}}+O(X^{-1}).
\]
To bound the error, subtract the displayed linear approximant by a difference of squares; the numerator is constant and the denominator is eventually bounded below by a positive multiple of \(X\). In particular, if the slope is irrational, then **both** its slope and its constant term belong to \(K\). If \(\Delta\) is constant and nonnegative, the slope is rational and its constant term may be another real algebraic number. If \(\Delta\) is eventually negative there is no real root. These cases and their error bounds, including the choice of a rational bound and a large rational or integer cutoff, are effective. They cover identically zero discriminants and do not use an expansion for \(\sqrt{\text{linear}}\).

## 3. Default projection

Consider each accepted cell (an open sector or a root section) from §2.

* If a sector is unbounded in \(Y\), or its two boundary polynomial parts have a growing positive difference, its width is eventually greater than one. Then it contributes all sufficiently large \(X\) in the selected \(x\)-residue. This covers in particular unequal slopes of the two linear parts and unequal quadratic coefficients when one is present. The sign ordering prevents a growing negative difference.
* A bounded-width sector or a section with rational growing part has all its points within a fixed bound of one rational polynomial \(P(X)\). Put all coefficients of \(P\) over denominator \(L\). For integral \(X,Y\), \(Y-P(X)\) belongs to \(L^{-1}\mathbf Z\), so only finitely many translates \(P(X)+j/L\) can meet the cell. For each translate, \(Y\)-integrality is a residue condition modulo \(L\). After substitution, membership in the cell (with its root-branch and strictness conditions) is a univariate semialgebraic condition and hence eventually constant, using exact real-algebraic signs. Thus the projection of this cell is eventually exactly periodic. This argument allows e.g. an irrational *constant* endpoint without affecting the field assumption.
* The remaining accepted cells have a shared irrational slope \(\alpha\in K\). Their endpoints are \(\alpha X+\gamma_-+O(X^{-1})\), \(\alpha X+\gamma_++O(X^{-1})\), with \(\gamma_-\le\gamma_+\) in \(K\). A section has a single endpoint of this form. Give a sector the nominal condition that \((\alpha X+\gamma_-,\alpha X+\gamma_+)\) contain an integer. If the constants agree this nominal condition is empty. For a section set the nominal condition empty. In the latter case an actual integer only occurs within the error bound of its single nominal endpoint.

Refine \(x\)-residues so they include all exact rational-cell periods and so the modulus \(M\) clears the rational denominators in every \(\alpha=a+b\theta\). On \(X=r+Mn\), for an irrational cell, write \(\alpha X=\alpha r+(aM)n+(bM)\theta n\) with \(aM,bM\in\mathbf Z\). Its nominal integer-membership condition therefore depends only on \(z=\{\theta n\}\). Specifically, enumerate the finitely many integers in the bounded range swept by the open interval \((\alpha r+(bM)z+\gamma_-,\,\alpha r+(bM)z+\gamma_+)\) as \(z\in[0,1)\); each yields exactly one interval of permissible \(z\) or none. The interval endpoints are in \(K\), and boundary conventions are preserved by exact comparison. This also handles an open interval of width exactly one when both endpoints can be integral. Taking the (finite) disjunction of all these nominal sets, together with the exact periodic and unbounded-sector contributions, gives the stated default \(U_r\). Increase the common threshold to encompass all the preceding cutoff choices. The central integers can be checked exactly, since each integer parameter yields only univariate semialgebraic cells in each \(Y\)-residue: decide directly whether some cell contains an integer.

## 4. Every possible discrepancy is in a finite list of norm orbits

A discrepancy on a large \(X\) forces an accepted irrational cell on some \(y\)-residue to have different integer occupancy than its nominal interval or nominal empty section. If all integers lie farther than the endpoint error bound from both nominal endpoints, no integer can change its membership when replacing those endpoints with the actual ones. This remains true for shrinking intervals with equal nominal endpoints and for strict edges. Consequently some such cell has an endpoint \(\alpha X+\gamma\) for which an integer \(Y\) satisfies
\[
 |Y-\alpha X-\gamma|\le C_*/X
 \tag{2}
\]
with an effective fixed positive \(C_*\). Use a finite list of endpoints and error bounds.

Write \(\alpha=a+b\theta,\ \gamma=c+d\theta\) with \(a,b,c,d\in\mathbf Q\), \(b\ne0\). Choose a positive fixed integer \(L\) clearing their denominators. Put \(U=L(Y-aX-c)\) and \(V=L(bX+d)\), both integers. Then
\[
 |U-\theta V|\le L C_*/X,\qquad
 |U+\theta V|\le 2\theta L(|b|X+|d|)+L C_*/X .
\]
Thus \(h=U^2-DV^2\) is an integer in an effective bounded interval. For \(h=0\), \(U=V=0\); with \(b\ne0\) this produces at most a single \(X\), checked exactly. Otherwise multiplication by any power of \(\epsilon\) acts invertibly on \(\mathbf Z+\theta\mathbf Z\) and preserves \(h\). Any \(z=U+\theta V\ne0\) with that norm, using the real embedding, can be multiplied by \(\epsilon^k\) for some integer \(k\) so that \(1\le|z\epsilon^k|<\epsilon\). The other embedding is then bounded by \(|h|\). These two bounds give a finite effective box for the integer coordinates of a representative. Enumerate all points in that box and check the norm exactly, allowing extra or duplicate representatives. The existence of the norm-one unit is the classical Pell theorem; it may be found by integer search. No unit factorization or minimal generating property is required.

For a seed \(w\in\mathbf Z+\theta\mathbf Z\), \(h\ne0\), the original integer pairs are among \(U+\theta V=w\epsilon^k\) for integer \(k\) in either direction. Since \(V=\operatorname{Tr}(w\epsilon^k/(2\theta))\),
\[
 X=-d/b+\operatorname{Tr}\!\left(\frac{w}{2\theta Lb}\epsilon^k\right).
 \tag{3}
\]
For the negative direction conjugate the coefficient and write \(k\) positive. Keeping only forward tails tending to positive infinity discards only finitely many relevant terms: if the growing coefficient is negative then \(X\) is eventually negative, and growth can't vanish because \(w,L,b,\theta\ne0\). Thresholds and the finite middle pieces are effective by exact signs of Laurent polynomials in \(\epsilon^k\). Integrality of \(X\), and its prescribed residue, are residue checks on \(U,V\) modulo a fixed integer after clearing denominators in its affine formula. The action of \(\epsilon\) on \((U,V)\) has integer matrix of determinant \(1\), so it permutes the states modulo any fixed modulus. Every such check is periodic in \(k\), effectively. The analogous integrality check on the witness from this seed, if made, is also periodic. It is not necessary to check that witness here: the list only has to **contain** every genuine discrepancy, and §5 tests true discrepancies regardless of the witness that put a parameter into the list.

## 5. Exact filtering along each prospective tail

The list in §4 may contain many parameters that are not errors. Filtering them only by the norm inequality, or checking only the cell used to construct the tail, is in general insufficient. The following cancellation filters an entire prospective tail against **every** accepted cell in **every** \(y\)-residue.

In a fixed direction write \(X_k=c_0+\operatorname{Tr}(a_0\epsilon^k)\), \(k\to+\infty\), \(a_0>0\), \(c_0\in\mathbf Q\). Refine parameter phases so integrality and the residue of \(X_k\) in §3 are fixed. For any accepted bounded irrational-slope cell with slope \(\alpha\in K\), set \(T_k=\operatorname{Tr}(\alpha a_0\epsilon^k)\). The crucial exact identity is
\[
 \alpha X_k-T_k
 =\alpha c_0+(\alpha-\bar\alpha)\bar a_0\epsilon^{-k}.       \tag{4}
\]
Thus \(T_k\) lies at bounded distance from both its true and nominal endpoints. Its denominator is fixed (clear that of \(\alpha a_0\)); its fractional part is periodic by the same residue computation in the fixed integer basis \(1,\theta\). On each of finitely many refined phases call the fractional part \(\rho\). Every integer in the actual cell, or in the nominal interval, is among a finite effective list of integers of the form
\[
 Y=T_k-\rho+j,\qquad j\in\mathbf Z,\quad |j|\le J_* .
 \tag{5}
\]
Indeed both endpoints are within a fixed bound of \(T_k\), and \(0\le\rho<1\). A section obeys the same bound. No limit approximations are used when testing membership.

For actual occupancy, first take the exact periodic and all-large-\(X\) contributions. Then for all irrational cells try (5) in their own residue subproblems. One may test the *full* Boolean formula on these candidates in that subproblem: any extra witness found outside its intended cell is still a valid witness, and every witness not already covered by the other accepted cell types has a candidate from its own cell. After the substitutions each sign test is a Laurent polynomial over \(K\) in \(z=\epsilon^k\), because both coordinates are Laurent polynomials of order at most one in each direction. All polynomial congruences have already been fixed by the \(x\)- and \(y\)-residues. For nominal occupancy, test instead the exact two open inequalities for the given nominal interval on each appropriate candidate list (a section's nominal value is false). This too is a Laurent polynomial sign computation, in addition to the exact periodic and all-large-\(X\) contributions. It is equivalent to evaluating the default, rather than to any approximation of the rotation itself.

On a phase, the sign of each such Laurent polynomial stabilizes effectively: if it vanishes identically, its sign is constantly zero; otherwise clear negative powers by a positive power of \(z\), isolate the positive real roots or use a usual root bound and the sign of the leading coefficient. Thus actual and nominal occupancy become independently constant, and all finite discarded indices can be checked directly. Retain just the tails or finite points where they disagree, with the corresponding add/delete sign. Duplicate representations of a parameter give the same sign when there is a discrepancy. This proves that the output gives exactly \(S\), not a default estimate plus an unknown exceptional set.

## 6. Consequences and exactness checks

On each residue, a finite union of intervals and points has rotation density its total length, by equidistribution of irrational rotations. Thus the density of the default on a half-axis is the finite rationally weighted sum in \(K\). Each retained tail contributes \(O(\log H)\) integers up to \(H\), because (1) is asymptotic to \(a\epsilon^k\) and increasing beyond an effective cutoff. A finite addition or deletion cannot change density; neither can the finitely many sparse tails.

On a residue whose default has a nonempty interval interior, the actual positive-axis set there is infinite despite these corrections. Any default supported on finitely many singleton points is effectively finite: for a purported equality \(\{\theta n\}=s+t\theta\) with rational \(s,t\), the linear independence of \(1,\theta\) forces \(n=t\) and \(s\in\mathbf Z\) in the representative of the class; test this candidate for integrality, threshold and equality. If there are no default interiors, the retained addition tails decide infinitude, since every retained addition is an actual member regardless of any other lists. If there are none, enumerate the finite set exactly. For the complement, complement the default on the tails, swap the signed corrections, and invert membership on the finite central part; then repeat the same tests. Universal–existential validity is emptiness of this complement. Existential–universal validity is nonemptiness of the complement of the projection of the negated matrix: use the theorem on \(\neg\Phi\). The negated matrix has the same admissible sign polynomials. The algorithm, including real algebraic computations and the norm orbit bounds, may be expensive.

**Why sparse corrections cannot be omitted.** For \(x\ge1\), take \(y\ge1\) with
\[
 y^2>Dx^2+1,\qquad (y-1)^2<Dx^2+1.
\]
This says exactly that an integer lies strictly between \(\sqrt{Dx^2+1}\) and \(1+\sqrt{Dx^2+1}\). Its projection is all positive integers except the positive \(x\) for which \(Dx^2+1\) is a square. Both asymptotic lines have slope \(\theta\); the nominal interval of width one contains an integer for every positive integer \(x\). The missing Pell parameters are an infinite set of density zero. A finite set plus a residue-refined finite union of rotation intervals/points cannot represent that missing set alone: density zero forces no interval interiors, so every piece would be finite by the singleton argument. Likewise any such representation for the projection would give one for the missing set by complement. A separate sparse layer is necessary.

**Why common field is a real restriction on this output.** In the union of the two sign conditions \(y>0,\ E x^2<y^2<E x^2+2x\) for \(E=2,3\), \(x\ge1\), the nominal individual conditions are \(\{\sqrt E\,x\}>1-1/\sqrt E\) (modulo exact open boundary conventions). The norm bound of §4 for each field separately shows each individual condition differs from its nominal one at only \(O(\log H)\) positions up to \(H\); no cross-field filtering is needed to bound this union error. The joint nominal orbit is equidistributed on the two-dimensional torus, since \(1,\sqrt2,\sqrt3\) are linearly independent over \(\mathbf Q\). Its union density is
\[
 \delta=1/\sqrt2+1/\sqrt3-1/\sqrt6.
\]
All four Galois conjugates in \(\mathbf Q(\sqrt2,\sqrt3)\) are distinct. To see this, write \(\delta=A+B-AB\) with \(A=1/\sqrt2\), \(B=1/\sqrt3\); flipping only \(A\) or only \(B\) from the original changes it by \(2A(1-B)\) or \(2B(1-A)\), and flipping both changes it by \(2(A+B)\). Hence its stabilizer is trivial and its degree is four. No one-quadratic-field output above, even with any zero-density corrections, has this density. This is a sharp restriction on the *one-field output*, not an undecidability statement for two fields.

**Optional closure of the output model.** For one fixed \(D\) and \(\epsilon\), the presentations are effectively Boolean-closed. Refine residue moduli; a rotation on an older residue becomes a finite arc test in the new rotation through an integer multiple and a constant translation. Along any candidate tail, apply (4) to its new rotation argument \(\theta(X-r)/M\); it equals a bounded constant plus a decaying term after subtracting a trace with periodic fractional part. Every arc or singleton test then becomes eventually constant on refined phases, including equality. Two tails tending to \(+\infty\) can meet at large exponents only when their exponent difference lies in a fixed bounded interval, by the positive leading coefficients. For each difference, equality is a single Laurent polynomial condition in \(\epsilon^k\); either it holds identically, yielding the intersection of two arithmetic exponent phases, or only finitely many indices survive, computable from its root bound and exact evaluations. The same comparisons decide finite-point coincidences. This gives intersections of the correction sets and splitting by default truth along those sets, sufficient for the signed correction bookkeeping in any Boolean operation. The alternative of recomputing from a sign formula is not needed for this closure.

## 7. Prior art and claim

Single-field linear additive decidability and synchronized inhomogeneous quadratic Beatty sequences are established results, not claims here. The real root-cell decomposition is standard cylindrical algebraic decomposition; norm-to-unit progression is classical. What is being claimed is the effective exact decomposition of the stated **nonlinear** conic projection, including signed Pell correction filtering after residue and cell aggregation, and the output-model boundary examples. The point of (4) is that every candidate orbit can be tested against every other slope in the one field; neither a rotation approximation alone nor a catalogue of norm equations alone gives that exact result. See UPSTREAM.md for fixed primary references and limitations.
