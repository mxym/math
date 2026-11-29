# An exact Pauli frontier quotient without cross-block commutation

For a Clifford–Pauli circuit with one output Pauli, computational labels that no remaining rotation can visit are dispensable **exactly**, not by a small-coefficient truncation. This gives a representation cut of width $w$ in a genuine Pauli propagation, even with noncommuting gates on both sides. For a fixed-angle Clifford+$T$ circuit it yields exact deterministic time $2^w\operatorname{poly}(\text{size})$. For static independent uniform phases of fixed maximum reuse $K$, it yields time $2^{O_K(w+\ell)}\operatorname{poly}_K(\text{size})$, where $\ell$ is the maximum number of labels live across a cut.

This is a different sufficient criterion from the [commuting-block interface receiver](FactorPhaseInterfaceReceiver.md) and [activity-rank receiver](FactorBalancedActivityAdditive.md). There is no claim that an arbitrary BQP circuit has low $w$ or a suitable order of labels. In the four-use universal model, a uniform low-width compilation preserving the promise gap would suffice for ordinary $P=BQP$, but it is not obtained here.

## 1. The quotient and its size

Take the transported Pauli axes in **backward** order, with binary labels $p_1,\ldots,p_t\in\mathbb F_2^{2q}$. Absorb stabilizer preparation into the Clifford skeleton, so the eventual average is $\langle0|R_{\rm end}|0\rangle$. Let $r_0$ be the starting Pauli label and let $X$ send a Pauli label to its computational bit-shift part. At a cut define
\[
 \begin{split}
 P_i&=\operatorname{span}(p_1,\dots,p_i),&
 Q_i&=\operatorname{span}(p_{i+1},\dots,p_t),\\
 F_i&=X(Q_i),&
 L_i&=P_i\cap Z\cap Q_i^\perp ,
 \end{split}
\]
where $Z$ is the space of diagonal Pauli labels and $Q_i^\perp$ uses the binary symplectic commutator. Put
\[
 w_i=\dim(X(P_i)\cap F_i)+\dim(P_i\cap Z)-\dim L_i,\qquad w=\max_i w_i.
 \tag{1}
\]
All these subspaces come from the supplied axes and cost polynomial-time Gaussian elimination. In the second summand difference in (1), the relevant map is simply restriction of a past diagonal $Z$ label to a binary character on $F_i$.

Let $\Pi_{F}$ project onto the computational span of $\{|a\rangle:a\in F\}$. Each future gate preserves the subspace $\Pi_{F_i}$, since its $X$ shift is in $F_i$. Thus at cut $i$ one can replace the accumulated observable exactly by
\[
                         \widetilde R_i=\Pi_{F_i}R_i\Pi_{F_i}.
\]
For example the next rotation acts inside this subspace, and $F_{i+1}\subseteq F_i$, so the next compressed operator is obtained by conjugating here and then restricting. Continuing ends at $F_t=\{0\}$, giving the desired scalar. All these true compressions are contractions in operator norm.

The expansion before compression has labels in the affine set $r_0+P_i$. Terms with $X$ part outside $F_i$ compress to zero. On the retained labels, two Pauli matrices are scalar multiples of the **same** compressed Pauli exactly when their $X$ shifts agree and their $Z$ characters agree on $F_i$. For distinct shifts the matrices have disjoint permutation diagonals; for a fixed shift distinct characters are orthogonal by the sum over $a\in F_i$. The identification within the affine set is precisely quotient by $L_i$: a difference is diagonal and annihilates all future $X$ shifts. For a nonempty retained set the number of its quotient classes is exactly $2^{w_i}$, by first counting viable shifts and then the diagonal fibers. An empty affine retained set gives zero. Thus (1) bounds the size of the **entire** compressed operator basis, not just its numerically large terms. Its a priori span dimension is as stated even when an actual circuit populates fewer classes.

One may store one canonical binary Pauli per class and a scalar. Projection uses its computed phase on $\Pi_{F_i}$: multiply on the left by the diagonal difference if necessary, which acts as the identity there up to the known Pauli scalar. Conjugation by the next Pauli rotation splits each class representative into at most two terms, and one reprojects onto the next smaller $F$. The calculation can use the original representative, never requiring a matrix of size $2^{\dim F_i}$. The angles are only needed through their supplied sine/cosine in the ordinary Pauli propagation formula.

For Clifford+$T$, the transported non-Clifford rotations have Bloch angles $\pm\pi/4$. Exact arithmetic in a fixed algebraic number field with dyadic denominator suffices; multiplying by a sine or cosine adds at most a constant numerator and denominator bit factor per gate, and combining at most exponentially many elementary paths still costs only polynomial bit length per represented value. This proves the first runtime bound. Any other fixed finite algebraic angle alphabet similarly yields a fixed number field and polynomial bit lengths.

## 2. Independent labels and their live frontier

For a uniform label of multiplicity at most $K$, the eventual expectation has trigonometric degree at most $K$ in that label. Replace the average by the exact independent uniform $M$-point angle grid, with $M$ a power of two strictly larger than $K$ and at least four. Keep an assignment only to labels that have occurred and will occur again in the current backward ordering. On first occurrence introduce that label's possible grid values; after its last occurrence average over it and stop storing it. Previously closed labels are already averaged. Transitions on the Pauli quotient are linear, so distributing these partial averages commutes with the exact projections.

For each live assignment one has at most $2^w$ basis classes. During a single transition at most one extra label is opened temporarily. For $\ell$ the maximum number live at a cut, complexity is $2^w M^{\ell+1}\operatorname{poly}_K(\text{size})$. The grid angles belong to a fixed cyclotomic field, and the roots, angle denominators and exact averaging costs have polynomial bit length for fixed $K$. No Monte Carlo sample is used. This argument allows arbitrary label interleaving and no commutation across time.

## 3. Optional affine path constraints can sharpen the frontier

There is an alternative exact coefficient dynamic program using moments directly instead of the root grid. It permits additional safe affine restrictions. Let $y_j$ select the sine branch, so the current Pauli label is $r_0+\sum_{j\le i} y_jp_j$. For every completed uniform label the total sine count and cosine count must both be even or the moment vanishes. A safe global linear system $C y=d$ includes even parity of its sine bits and even parity of its total activity bits $h_j$. The latter are affine in $y$ by the ordered commutator map. More affine relations can be imposed if independently known necessary for a nonzero term. The ordinary terminal $X$ condition is still applied separately.

Let $C_j$ be the column for occurrence $j$. Augment the past/future **label** spans to
\[
 \widehat P_i=\operatorname{span}\{(p_j,C_j):j\le i\},
 \qquad \widehat Q_i=\operatorname{span}\{(p_j,C_j):j>i\}.
\]
The marker $u=\sum_{j\le i} C_jy_j$ is carried along unchanged by a non-sine branch. A prefix $(p,u)$ is viable only when $(X(r_0+p),d+u)$ lies in the image of $\widehat Q_i$ under $(p',u')\mapsto(X(p'),u')$. This is necessary by the terminal $X$ condition and $Cy=d$, so infeasible prefixes can be deleted exactly. Within viable past labels, identify differences $(l,0)$ with $l$ diagonal and annihilating the ordinary future $X$ span. This is again the same compressed Pauli and the same marker. Viable classes form an affine set modulo this kernel; let $\widehat w$ be the maximum dimension of that quotient.

For each class additionally store separate cosine and sine **counts** for each live label, at most $(K+1)^2$ possibilities per label. Commuting occurrences add neither count; active occurrences update the corresponding count on their cosine or sine branch. When a label closes, multiply the exact uniform sine/cosine moment and forget its counts. Equivalently these are coefficients in a bounded-degree two-monomial basis for that pending label. The chronological state of a term is therefore its compressed Pauli, its affine marker, and its pending counts. Two terms with the same tuple can be combined exactly; future activity only sees the compressed Pauli's commutator with future axes, unaffected by the discarded diagonal difference. The affine viability condition is only an early filter for an equation imposed at the end, so no applied projection needs to be inverted when gates are removed.

Since the exponents are bounded by $K$, all surviving uniform moments are dyadic fixed-precision rationals. Their products have polynomial bit length in total gate count. This gives the alternative exact time $2^{\widehat w}(K+1)^{2(\ell+1)}\operatorname{poly}_K(\text{size})$, and one can use whichever of the two frontier bounds is smaller. It need not improve all circuits. In either version, widths are computable from an explicit transported schedule, not found by querying exponentially many individual paths.

## Comparison and scope

Pauli propagation itself is standard; see [Rudolph et al.](https://arxiv.org/abs/2505.21606). [Markov–Shi](https://doi.org/10.1137/050644756) and [Geerts et al.](https://arxiv.org/abs/2610.00547) give related exact contraction width methods. Here the admitted \(X\) space and the quotient of past \(Z\) phases by the future annihilator are an explicit linear-algebra representation at each cut; the guarantee uses neither small Pauli weight nor circuit graph treewidth. It is a structural sufficient condition. For a strict difference from the raw nonzero path count, start the backward propagation with $X_1$, apply the independent $Z_1Z_j$ axes for $j=2,\ldots,q$ at equal Clifford+$T$ magnitudes, and end with an $X_1$ rotation. At the end of the diagonal prefix the uncompressed operator has $2^{q-1}$ distinct nonzero terms. Throughout, the future computational shift space is contained in the span of the first coordinate, and the quotient has at most two classes. A generic middle cut with both large Pauli spans can have $w=2q$; a schedule with many repeated angles crossing the same cut can have large $\ell$. The theorem does not offer the missing uniform low-width compiler or close the standard $P$ versus $\mathrm{BQP}$ problem.

Run `python3 verify_factor_pauli_frontier_quotient.py` for exact finite fixed-angle, interleaving, and compressed Pauli checks.
