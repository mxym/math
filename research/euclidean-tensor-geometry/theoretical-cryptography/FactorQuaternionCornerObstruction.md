# A pointwise Boolean obstruction to a faithful four-coordinate compiler

The [polynomial near-norm theorem](FactorQuaternionPolynomialStability.md) applies to a four-real-coordinate tensor on genuinely independent unit pairs. One natural way to use it would be to retain each original input bit as one independent pair, with a **single** tensor correctly classifying *all* Boolean corners. That particular type of compiler is impossible at a fixed gap, already for AND, if the norm defect is small enough for the theorem. This is a restriction on the interface to the compiler, not a statement about compiling one specified BQP input at a time.

## Invariant

Let $F:(\mathbb R^2)^n\to\mathbb H$ be real multilinear with uniform squared norm defect $\epsilon$ on all independent unit pairs. At a Boolean input use $e_{x_i}$ in each pair. Let $A$ be any fixed real effect $0\preceq A\preceq I$ and $p_F(x)=\langle F(x),A F(x)\rangle/|F(x)|^2$. Suppose two values of a Boolean function $f$ are recognized with a common probability separation $g>0$: every accepted corner exceeds every rejected corner by at least $g$. For a corner $x$, let $G_x$ have the input indices as vertices and the edge $ij$ precisely when flipping bits $i,j$ changes $f(x)$.

For exact norms, $\chi(G_x)\le Cg^{-2}$ for every $x$. More generally, writing $\eta=C_0 n^4\sqrt\epsilon$ with a sufficiently large absolute $C_0$, the same bound holds with $g$ replaced by $g-4\eta$ when the latter is positive. In particular if $f$ is AND, some common gap must satisfy
\[
                      g\ \le\ C n^{-1/2} +4\eta .
\]
For an orthogonal projector and perfect acceptance on the all-one corner, there is the stronger $g\le C(n^{-1/2}+\eta)^2$.

## Geometry of a two-bit flip

Replace the normalized $F$ by its nearby exact unit-quaternion word $W$ from the linked theorem; enlarge $C_0$ so the value error on unit pairs is at most $\eta$. Absorb the order permutation into the index notation. On each corner
\[
                        W(x)=L U_1^{x_1}\cdots U_n^{x_n},
\]
where $L$ is unit and the $U_i$ are imaginary units. Fix a corner $x$ and let $A_i=U_i^{x_i}$ and $B_i=U_i^{1-x_i}$ (these are unrelated to the effect). The group identity
\[
 \prod_i C_i=\left(\prod_i P_{i-1}\,C_i A_i^{-1}\,P_{i-1}^{-1}\right)\prod_i A_i,
 \quad P_{i-1}=\prod_{j<i}A_j,
\]
holds for choices $C_i=A_i$ or $B_i$ and by telescoping actually for arbitrary $C_i$. At a flipped site $B_iA_i^{-1}$ is $U_i$ or $-U_i$. Conjugating the factors by the leading unit $L$ as well, there are fixed imaginary units $V_i(x)$ such that flipping a set multiplies $W(x)$ on the left by the ordered product of the corresponding $V_i(x)$.

The scalar part of $V_i V_j$ is $-\langle V_i,V_j\rangle$. Thus the absolute difference of any fixed-effect probabilities at two such unit-word corners is at most
\[
  \sqrt{1-|\langle W(x),W(x^{ij})\rangle|^2}
                   =|V_i\times V_j|.
\]
For the first inequality, the difference of the two real rank-one density matrices has only eigenvalues $+s,-s$ and zeros, with $s^2=1-|\langle W(x),W(x^{ij})\rangle|^2$; pairing with a positive contraction has magnitude at most $s$. Changing each normalized tensor value to $W$ changes its probability by at most $2\eta$. Therefore the two **unoriented** axes attached to an edge have projective chord distance at least $g-4\eta$, since their cross product is no larger than $\min(|V_i-V_j|,|V_i+V_j|)$.

Cover the unit sphere of imaginary axes by $O((g-4\eta)^{-2})$ sets of chord diameter strictly smaller than $g-4\eta$; the projective quotient can only reduce distances. For instance a maximal separated set of spacing one fourth this scale gives caps covering the sphere, and disjoint caps of half the spacing give the cardinality bound from the area formula $\pi r^2$ for chord radius $r$. Assign each axis to a cap containing it. This colors every $G_x$. At the all-one corner of AND, $G_x$ is complete. Hence some pair has projective axis separation $O(n^{-1/2})$ and the displayed two-sided upper bound follows.

For perfect acceptance with a projector $A$, let $u=F(x)/|F(x)|$, so $(I-A)u=0$. For the close pair from the packing argument we can choose the global sign of the other normalized corner so that its distance to $u$ is at most $2\eta+O(n^{-1/2})$. This uses the scalar part formula for the exact word and the projective difference identity. Its probability loss is exactly the squared norm of its $(I-A)$ component, bounded by the squared distance. This gives the one-sided version. Independent real orthogonal changes of the input pairs before taking corners do not change the result.

## A simple exact comparison example

For NOR, use $W=\prod_i(a_i+b_i V_i)$ with all $V_i$ in one imaginary great circle, at evenly spaced increasing angles between zero and a fixed small positive constant. The all-zero corner is $1$ and test the projection onto $1$. At an odd nonempty selection the product is in the imaginary two-plane and has zero acceptance. At an even nonempty selection, pairing the selected factors gives a signed scalar-plane rotation with angle the sum of the nonnegative disjoint angular increments of the pairs. It is at least one spacing and at most the fixed total range. The smallest rejection gap is therefore of order $n^{-2}$. Interchange the Boolean input axes to obtain AND. This illustrates vanishing gaps in an exact model; it does not establish an optimal finite-$n$ gap.

Unitary branching program lower bounds use state-sphere packing more generally; see [Ablayev–Moore–Pollett](https://arxiv.org/abs/quant-ph/0201139) and [Ablayev–Gainutdinova–Karpinski](https://arxiv.org/abs/quant-ph/0302022). Here the specific near-norm tensor theorem, the half-turn structure of a Boolean corner, and the two-flip projective-axis coloring are the scope. This obstruction does not apply when the compiler can choose different tensors after seeing the input, can encode each source bit jointly into many pairs, or need only preserve the decision at one non-corner target.

Run `python3 verify_factor_quaternion_corner_obstruction.py` for exact checks of the transported-axis identity, two-flip overlap, and a rational version of the one-sided construction.
