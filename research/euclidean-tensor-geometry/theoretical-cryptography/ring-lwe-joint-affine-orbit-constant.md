# Exact affine constant for the joint wrapped-location comparison

In the [joint broad-noise comparison theorem](https://github.com/mxym/math/blob/6e994502064437ec2500f57106c90396992c3020/research/euclidean-tensor-geometry/theoretical-cryptography/ring-lwe-joint-location-frontier.md), the best exactly comparable output attenuation has the form \((c_\pi+o(1))b\). For affine relabelings, the leading constant can be computed exactly from a finite bipartite graph. This is a supplement to the earlier theorem, not a new assertion about its exponent or the general nonlinear constant.

The comparison concerns completely specified Gaussian location families of one row, including their public coefficient. It is not an inference or recovery task, and does not assert that the exact comparison has an efficient implementation as the grid grows.

## 1. A graph formula

Use the notation and assumptions of the joint theorem: \(q\) is an odd prime, \(d\) is dyadic, \(R=\mathbb F_q[X]/(X^d+1)\), and the reference law is \(\nu_0=U_R\otimes\mathrm{Haar}(\mathbb T^d)\). Let \(\pi(h)=Th+a\) for an invertible \(F_q\)-linear \(T\), and \(L=T^{\mathsf T}\) for the coefficient adjoint. On either side of a bipartite graph take all nonzero signed rotation orbits
\[
    O(v)=\{X^j v:0\le j<2d\},\qquad v\ne0.
\]
They are all of size \(2d\), by the no-zero-divisor property of differences of distinct powers of \(X\). Join source orbit \(O\) to target orbit \(O'\) exactly when \(O\cap L O'\ne\varnothing\). Write \(\Delta\) for the maximum degree over **both** sides. Then
\[
                           \boxed{c_\pi=1/\Delta}.                    \tag{1}
\]
In particular \(1/d\le c_\pi\le1\). At fixed odd \(q\) and for uniform invertible \(T\), \(c_\pi=1/d\) except with probability \(O(d^3/q^d)\) as \(d\to\infty\). This last assertion is about the exact leading constant of a separate fixed-size limit for each grid and map. It does not interchange the \(b\downarrow0\) limit with \(d\to\infty\).

For the proof of (1), a deterministic translation on the output response, subtracting \(a'a/q\) when its public coefficient is \(a'\), removes \(a\); the inverse restores it. Hence assume \(a=0\). The Fourier pullback is then just \(S^\pi_{Lv}=S_v\), with \(S\) the score vector from the joint theorem. A nonzero score is said to have orbit \(O\) when its support is \(O\). Each orbit's probability under \(\nu_0\) is \(p=2d/|R|\); the remaining probability \(1/|R|\) is the zero score corresponding to zero public coefficient. Conditional on its orbit, the score consists of independent unit phases on one representative from each antipodal pair, with the opposite coordinates conjugate. Choosing the public coefficient uniformly within the associated coefficient orbit, independently of these phases, specifies the original reference law: conditional on each nonzero coefficient, the phases are exactly a fixed signed rearrangement of the torus response coordinates.

## 2. The necessary bounds on both sides

By the joint theorem \(c_\pi\) is the largest \(c\) for which a coupling with the two reference marginals satisfies \(\mathbb E[S_v(Z)\mid Z']=c\,S^\pi_v(Z')\). For an output point \(Z'\) of orbit \(O'\) and an adjacent source \(O\), take one \(v\in O\cap L O'\). Then
\[
 c=\big|\mathbb E[S_v(Z)\mid Z']\big|
       \le \Pr[\text{source orbit }O\mid Z'],
\]
since \(|S_v|\) equals one precisely on the source orbit containing \(v\). Sum over neighbors of a fixed output to get \(c\deg(O')\le1\). Instead average the individual inequalities over the output reference law for all neighbors of a fixed source \(O\); each \(O'\) has mass \(p\). The marginal mass of \(O\) is \(p\), so \(cp\deg(O)\le p\). This yields \(c\le1/\Delta\).

## 3. Matching phases, then adding the unused mass

Take any \(0\le c\le1/\Delta\). Construct a nonnegative coupling of the finite orbit labels by allocating mass \(pc\) on each edge for the phase-matching part. The allocated mass is at most the required marginal on every node, by the two degree inequalities. Include a zero node of required mass \(1/|R|\) on each side. Fill the remaining margins by the product of residual marginals divided by their common total. The two types of mass are kept separate even when assigned to the same pair of orbit nodes.

For an edge \(O,O'\) in the matching part, conditional on the output point, assign the source phase at each \(v\in O\cap L O'\) to equal \(S^\pi_v(Z')\). This is simultaneously possible: the matching is a bijection between the specified members and their image preimages, and it respects conjugate antipodal pairs because \(L\) is linear. All unassigned phase pairs of \(O\) are chosen independent Haar. When the output point is drawn from its reference law conditional on \(O'\), the assigned source phases on distinct antipodal pairs are also independent Haar. Hence the source orbit's conditional reference distribution is preserved by this operation. For the residual mass use source phases independent of the output and Haar (and use independent Haar when the source coefficient is zero). In both parts take a uniform source public coefficient having the chosen orbit; express the phases in its original coordinate order. The source and output marginals are therefore both \(\nu_0\).

For each output point in \(O'\), a matching edge into a fixed neighboring source orbit has conditional mass exactly \(c\). An index in \(L O'\) receives contribution \(c\) times its prescribed phase from precisely its own orbit; all other contributions, including residual ones, have conditional mean zero. At the zero output orbit no matching edges were allocated. Thus the score equations hold pointwise almost everywhere as required. This proves (1). The construction is a limiting coupling in the theorem, not a finite-\(b\) kernel at its exact boundary.

Every intersection \(O\cap L O'\) is invariant under negation, so \(\Delta\le d\). For the random assertion, take the particular \(O'=\{\pm e_1,\ldots,\pm e_d\}\), the signed rotation orbit of \(1\). The \(L e_i\)'s form a uniformly random ordered basis. For any pair, conditional on the first vector the second is uniform outside its \(F_q\)-span. Thus the chance that they belong to the same signed rotation orbit is at most \(2d/(q^d-q)\). Union bounding the \(\binom d2\) pairs, except with probability \(O(d^3/q^d)\) they lie in \(d\) distinct orbits. On that event \(\deg(O')=\Delta=d\), completing the proof.

The graph formula is only for affine state maps and permits public-coefficient mixing. It gives neither the fixed-coefficient frontier nor any public-instance attack, and does not provide a bound on the computational cost of comparisons involving growing parameters.
