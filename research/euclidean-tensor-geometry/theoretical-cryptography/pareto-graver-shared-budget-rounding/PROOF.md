# Pareto-Graver smoothing and rounding under shared budgets

Fix \(A\in\mathbb Z^{d\times k}\) and denote a local integer fibre and its set of coordinatewise minimal points by
\[
 F_b=\{v\in\mathbb Z_{\ge0}^k:Av=b\},\qquad M_b=\min_{\le}F_b.
\]
The label observations \(b_j\) and weights \(w_j>0\) below are explicit, not inferred from a hidden arithmetic representation. A feasible integer array has \(x^{(j)}\in F_{b_j}\) and \(\sum_jw_jx^{(j)}\le B\) coordinatewise. Its local-hull relaxation allows each \(x^{(j)}\in\operatorname{conv}F_{b_j}\). This is not the possibly weaker relaxation that permits real nonnegative solutions of \(Ax=b_j\) even when a local integer fibre is empty.

Let \(\mathcal G\) be the Graver basis of \(A\): the conformally minimal nonzero vectors in \(\ker_{\mathbb Z}A\). Here \(u\sqsubseteq v\) means equal weak coordinate signs and \(|u_i|\le|v_i|\) for all \(i\). Let \(\mathcal G_{\rm mix}\) contain its vectors having both signs, and put
\[
 V_{\rm mix}=\operatorname{span}_{\mathbb R}\mathcal G_{\rm mix},\quad
 r=\dim V_{\rm mix},\quad G_i=\max_{g\in\mathcal G_{\rm mix}}|g_i|,
 \quad W=\max_jw_j .
\]
Empty maxima for \(G_i\) are zero. An empty array, which needs no rounding, is omitted below.

**Theorem 1 (one-sided local smoothing).** For every \(x\in\operatorname{conv}F_b\) there is a finite mixture on \(M_b\) whose mean is coordinatewise at most \(x\) and whose support has the following property. The difference of each pair of its points is a conformal sum of mixed Graver elements with mutually disjoint supports. In particular the support has diameter at most \(G_i\) in coordinate \(i\), and lies in a translate of \(V_{\rm mix}\). Every mixture on \(M_b\) with mean at most \(x\) minimizing its average squared Euclidean norm has this property.

**Theorem 2 (global feasibility buffer).** If the local-hull relaxation is feasible, an integer array exists with load
\[
                 \sum_j w_j x^{(j)}_i \ \le\ B_i+\tfrac12 r W G_i
                 \qquad\text{for every }i.                              \tag{1}
\]
For fixed \(A\) and rational explicit labels, weights and budgets, there is a deterministic polynomial bit-time algorithm that either certifies infeasibility of the local-hull relaxation or returns such an integer array. It is not claimed to decide feasibility at the unchanged cap when (1) has a positive error allowance.

**Theorem 3 (zero-gap boundary).** Let \(\kappa(A)\) be the least universal uniform feasibility buffer in units of \(W\) in Theorem 2, with no restriction that the output moves between existing representations. Then \(\kappa(A)=0\) exactly when \(\ker_{\mathbb R}A\) is closed under the coordinatewise positive part, and otherwise \(\kappa(A)\ge1/2\). More precisely for each mixed Graver \(g\), if \(a=\max_i(g_i)_+\), \(b=\max_i(-g_i)_+\), then \(\kappa(A)\ge\max(a,b)/(a+b)\). The universal factor \(1/2\) in (1) cannot be omitted in favor of a smaller uniform factor: already \(A=(1,-1,1)\) has \(r=1,\ \max_i G_i=1,\ \kappa(A)=1/2\), while its full kernel and full Graver span have dimension two. The statement concerns a bound for existence, not the larger buffer that may be necessary to join two integer representations by one-label moves.

The exact-mean two-point Graver exchange and coordinate diameter control without restricting to minimal representatives are already explicit in Theorem 6.2 of [DAL], cited below. Here the new order ingredient is simultaneous reduction to minimal elements while retaining a dominated mean, which removes all pure directions before the shared budgets are rounded.

## 1. Descending through the Pareto frontier

The Graver set is finite by Dickson's lemma in each orthant. By subtracting a dominated minimal vector and inducting on the \(\ell_1\) norm, any kernel vector is a conformal sum of Graver elements. The same lemma gives finiteness of \(M_b\), and every point of \(F_b\) is coordinatewise above some element of \(M_b\), by descending in the nonnegative sum of its entries.

Between two minimal points \(u,v\in M_b\), a conformal primitive summand \(g\sqsubseteq u-v\) cannot be entirely nonnegative: otherwise \(u-g\) would be feasible, nonnegative and strictly smaller than \(u\). It cannot be entirely nonpositive either, by the same argument at \(v\) with \(-g\). Thus any conformal decomposition of their difference uses only \(\mathcal G_{\rm mix}\), whether or not the two points later occur in a particular mixture. This already shows that any nonempty set of minimal points lies in a translate of \(V_{\rm mix}\).

Start from a finite convex representation of \(x\), and replace every integer vector therein by a minimal vector below it. This yields a probability distribution on the finite set \(M_b\) with mean at most \(x\). Choose such a distribution minimizing \(\sum_{u\in M_b}\lambda_u\|u\|^2\), a linear objective on a nonempty compact probability polytope. For distinct support points \(u,v\) and a conformal summand \(g\), transfer an equal small positive mass from \(u,v\) to \(u-g,v+g\). Both new vectors are in the local fibre and lie between those old endpoints coordinatewise. The transfer preserves the mean. If some coordinate on which \(g_i\ne0\) is strictly unsaturated, meaning \(|g_i|<|u_i-v_i|\), this lowers the objective, since its decrease per unit mass is
\[
                 2\sum_i |g_i|(|u_i-v_i|-|g_i|)>0.
\]
Replace the new vectors, if necessary, by minimal vectors below them. This only decreases the mean coordinatewise and cannot increase the squared norms, since all vectors are nonnegative. The strict improvement is a contradiction. Hence every primitive summand in a conformal decomposition of \(u-v\) saturates all the coordinates it uses, and all summands have disjoint supports. In coordinate \(i\) either the difference is zero or one such summand supplies it, giving the stated bound \(G_i\). This proves Theorem 1, including the assertion for every optimum.

It is important here that we need a *dominated* mean rather than an exact prescribed mean after reducing to minimal points. E.g. a locally feasible state containing a removable pure kernel move need not itself be in the convex hull of the minimal set. Upper budgets make dominated means sufficient.

## 2. In a shared budget, at most r mixture degrees of freedom survive

Take a feasible relaxed array and apply Theorem 1 at each label. We obtain finite supports \(S_j\subseteq M_{b_j}\) and means \(y_j\) with weighted total at most \(B\). For this step all that is needed about each support is that its differences lie in \(V_{\rm mix}\) and are bounded coordinatewise by \(G_i\). Fix the total \(y=\sum_jw_jy_j\). Consider the explicit finite linear system in mixing coefficients supported on the \(S_j\):
\[
 \lambda_{j,u}\ge0,\quad
 \sum_{u\in S_j}\lambda_{j,u}=1\quad(\text{every }j),\quad
 \sum_j w_j\sum_{u\in S_j}\lambda_{j,u}u=y.                                \tag{2}
\]
Subtract a fixed reference point in each label from that label's columns in the aggregate equality, using its normalization equality. The rank of the remaining aggregate constraints is at most \(r\), since their columns lie in \(V_{\rm mix}\). A basic feasible solution therefore has at most \(s+r\) positive coefficients, where \(s\) is the number of labels. Write \(t_j\) for the number of positive coefficients at label \(j\), so \(\sum_j(t_j-1)\le r\). This is the elementary basic-solution proof of the Shapley–Folkman reduction, in the common mixed span here.

At each label choose one point of largest coefficient in this basic solution, a coefficient at least \(1/t_j\). If the new mean of label \(j\) in (2) is \(\bar u_j\), then the chosen \(v_j\) satisfies
\[
 (v_j)_i-(\bar u_j)_i
   =\sum_{u\ne v_j}\lambda_{j,u}\big((v_j)_i-u_i\big)
   \le (1-1/t_j)G_i
   \le \tfrac12(t_j-1)G_i .
\]
The last inequality is zero for \(t_j=1\) and uses \(1/t_j\le1/2\) when \(t_j\ge2\). Multiplying by \(w_j\le W\) and summing proves (1). Using the largest coefficient, rather than arbitrary rounding of a fractional block, is what gives the factor \(1/2\).

## 3. An exact fixed-matrix algorithm

Here each \(A\) is fixed once and for all. The Graver basis and its mixed span may be precomputed; no bound polynomial in the size of a *variable* matrix is intended. One can bound the basis by standard finite Graver bounds in terms of the entries and dimensions of \(A\), or compute the orthant Hilbert bases.

**Finite bounded pieces of the minimal points.** A point \(u\in F_b\) fails to be minimal exactly when it dominates some nonzero nonnegative \(g\in\mathcal G\). The reverse direction subtracts that atom; the forward direction takes one atom from a conformal decomposition of \(u-v\) for \(v<u\) in the fibre. Thus \(M_b\) is a union of the integer fibres in finitely many coordinate boxes, specified as follows. For each \(g\in\mathcal G\cap\mathbb Z_{\ge0}^k\), choose one \(i\) where \(g_i>0\), and impose upper bound \(u_i\le g_i-1\); take the union over all such choices, together with nonnegativity and \(Au=b\). Repeated choices of \(i\) use the smallest relevant bound. The number of these boxes is a fixed constant depending only on \(A\). If there are no nonnegative atoms, there is one box with all upper bounds initially absent.

Use fixed-dimension integer programming to discard any piece with no integer point. Every remaining **real** polyhedron defined by that box and \(Au=b\) is bounded. Otherwise its rational recession cone has a nonzero rational ray, with an integral multiple; from a feasible integer starting point this would give infinitely many integer points in that piece, contradicting finiteness of \(M_b\). Consequently exact rational linear optimization supplies finite coordinate bounds of polynomial bit length (the entries of \(b\) may be large numerically). Replace formerly missing bounds by ceilings of those real maxima. Save the integer feasible starts supplied by fixed-dimension feasibility. In this way one can optimize a linear objective over each \(M_b\) and also minimize any separable convex quadratic of the form \(c\|u\|^2+\ell(u)\) for rational \(c\ge0\) and rational linear \(\ell\). For the latter use the standard separable Graver optimization theorem on each now bounded box, with fixed \(A\) and its precomputed basis. Scale the objective by a common positive denominator if the theorem is stated for integer-valued functions; all evaluations and upper bounds have polynomial bit length.

**Find well-controlled mixtures without enumerating the minimal points.** For each nonempty \(M_{b_j}\) let \(Q_j\) be a rational polytope in one extra coordinate:
\[
 Q_j=\operatorname{conv}\{(u,\|u\|^2),(u,C_j):u\in M_{b_j}\},
 \qquad C_j\ge\max_{u\in M_{b_j}}\|u\|^2.
\]
For instance \(C_j\) is \(k\) times the square of a common upper coordinate bound from the previous step. It has polynomial bit length. Exact linear optimization over \(Q_j\) is polynomial: for minimization with last coefficient nonnegative, choose the lower lifted points and solve a separable convex quadratic; when the last coefficient is negative choose the upper lifted points and solve a linear problem. One may output a vertex by the standard rational lexicographic perturbation (or a strong optimum point suffices for optimization–separation). All generating points are integral with polynomial encoding length. The facet encoding lengths of this rational polytope are bounded by polynomial-size determinants in fixed dimension, whether or not the list of points or facets is supplied.

Use the exact optimization–separation equivalence for well-described rational polytopes to solve the following linear program:
\[
           (y_j,t_j)\in Q_j\ \text{for all }j,\qquad
           \sum_j w_jy_j\le B,\qquad
           \text{minimize }\sum_j t_j.                                    \tag{3}
\]
The Cartesian product uses the block oracles, and testing the remaining explicit \(k\) linear caps is immediate; the dimension is \(s(k+1)\). Infeasibility of (3), or an empty local minimal set, is equivalent to infeasibility of the original local-hull relaxation: any original feasible means may be decreased to means on minimal points, while \(\operatorname{conv}M_b\subseteq\operatorname{conv}F_b\).

For a rational optimum of (3), recover a convex decomposition of each \((y_j,t_j)\) into vertices of \(Q_j\), using the standard polynomial oracle vertex-decomposition theorem for rational polytopes. Such vertices are among its displayed generators. No strict upper lifted value at the same \(u\) can have positive weight in this decomposition, because replacing it by its lower lifted value would improve the objective without any load change. Thus the coefficients give means of minimal points with their average squared norm. Any pair in a resulting support that admits a strict smoothing improvement from Section 1 would decrease the objective of (3), while only decreasing the aggregate loads. This is impossible. Consequently all the supports obtained have the mixed-diameter property, regardless of the selected optimal decomposition.

There are at most \(k+2\) vertices needed per recovered block by Carathéodory, and their coordinates and coefficients have polynomial rational encoding length under exact oracle decomposition. Now solve the explicit linear system (2) for a basic solution and round its largest coefficients as in Section 2. This gives the claimed deterministic polynomial bit-time algorithm. Its use of fixed dimension is in the per-label oracle only; the number of labels can grow and both local bounds and weights can have binary magnitudes. It solves the relaxation and rounds within the uniform budget (1), not an unrestricted exactly feasible integer system.

## 4. Sharp zero threshold

For any mixed \(g\in\mathcal G\), take \(u=g_+\), \(v=g_-\). Both are minimal in \(F_{Au}=F_{Av}\): a smaller feasible point would yield a nonzero proper conformal kernel subvector in \(g\) or \(-g\), contradicting Graver minimality. Their supports are disjoint. Use a single explicit label of weight 1 and caps \(x=(1-t)u+tv\) with \(t=1/(a+b)\), \(a=\max_i u_i\), \(b=\max_i v_i\) positive. These caps are relaxed-feasible. For extra slack \(h<a/(a+b)\), on a coordinate with \(u_i=a\) they are still less than \(u_i\). On each coordinate with \(u_i>0\) the cap plus slack is less than \(u_i+1\), since \(h<1\); on each coordinate with \(u_i=0\), it is less than \(t b+a/(a+b)=1\). Any integer point under the enlarged caps would therefore be strictly smaller than \(u\) in the coordinate order, impossible. Interchanging \(u,v\) gives the other bound \(b/(a+b)\). Their maximum is at least \(1/2\).

If \(\ker A\) is closed under positive part, all Graver elements are one-sign, since the positive part of a mixed one would give a proper conformal nonzero element. Conversely if there are no mixed Graver elements, conformally decompose any integral kernel element; its positive part is then a sum of nonnegative kernel elements. Scaling rational vectors and using density in the real kernel yields the real condition. In that case (1) gives slack zero and the local fibres actually have least points, as in the earlier order-core result. If there is a mixed atom, the preceding example gives the strict positive obstruction, proving the exact boundary.

For \(A=(1,-1,1)\), put the two positive columns in one class and the negative in its opposite class. Its primitive mixed atoms are precisely \(\pm(1,0,-1)\). To see this, if a kernel vector has opposite-signed first and third entries, it dominates the corresponding sign of this transfer atom. Otherwise, the two same weak signs of those entries also give the sign of the second entry (which is their sum); the vector is one-sign. The primitive pure atoms are \(\pm(1,1,0)\) and \(\pm(0,1,1)\), by subtracting these when possible. Thus the mixed dimension is one and the full one is two, and the lower and upper bounds both equal \(1/2\). In particular it is genuinely the mixed span and not the full kernel dimension that matters.

## Source key

[DAL] Yilin Liu, *Deterministic almost-linear time for general matching and network flow*, Hexagon Math preprint, 19 November 2026, Section 6.1, Theorem 6.2. See UPSTREAM.md for the precise use of that precedent, the classical Shapley–Folkman argument and the three algorithmic inputs. No factoring of an implicit integer or inference about any deployed system is in scope.
