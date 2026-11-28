# A sharp exterior counting bound and fixed-degree bent extremizers with a lower-degree slope

This note gives an exterior-algebra counting theorem over every finite field. It then proves the fixed-degree M-subspace extremal formula in every Boolean bent degree \(d\ge3\) provided that some Maiorana–McFarland presentation has \(\deg\pi\le d-2\) for its permutation. This is a restriction on the presentation, not a claim about all fixed-degree bent functions. In the excluded case the permutation contributes to the top-degree form, and the proof below does not apply.

## 1. Counting double-contraction-null subspaces over finite fields

Write \({a\brack b}_q\) for the Gaussian binomial, set to zero if \(b>a\). Let \(V\) have dimension \(n\) over \(\mathbb F_q\), and let \(0\ne\omega\in\bigwedge^d V^*\), \(3\le d\le n\). Call a \(w\)-plane \(W\) *double-contraction-null* if \(\iota_b\iota_a\omega=0\) for all \(a,b\in W\). This is stronger than merely requiring \(\omega|_W=0\). Let \(C_w(\omega)\) count these planes and put \(s=n-d\).

**Theorem 1.** For \(1\le w\le n\),
\[
 C_w(\omega)\le {s\brack w}_q+
 \frac{q^n-q^s}{q^{w-1}(q-1)}\,{s\brack w-1}_q .
\tag{1}
\]
If \(\omega\) is decomposable, equality holds for every \(w\). If \(2\le w\le s+1\), equality requires decomposability. For \(w=1\) the condition is vacuous, and for \(w>s+1\) the bound is zero.

In fact, for a nondecomposable \(\omega\), \(2\le w\le s+1\), the proof gives a deficit of at least
\[
\frac{[\delta_q(1-q^{-2})-q^{-d}]q^n}{q^{w-1}(q-1)}
       {s\brack w-1}_q,\qquad
\delta_2=\tfrac14,\quad \delta_q=1-\tfrac2q\ (q>2).
\tag{2}
\]
The bracket is strictly positive for all \(d\ge3\).

### Proof

The radical \(R=\{a:\iota_a\omega=0\}\) has dimension \(k\le s\), since \(\omega\) descends to the quotient \(V/R\) and is nonzero of degree \(d\). Likewise if \(\eta\ne0\) has degree \(j\), its radical has codimension at least \(j\), with equality exactly if \(\eta\) is decomposable. If \(\eta\) is nondecomposable, that codimension is at least \(j+2\): every nonzero \((r-1)\)-form on an \(r\)-space is a wedge of \(r-1\) covectors, by contraction of a volume form with a single vector. Thus a nondecomposable \(\omega\) has \(s\ge2\).

We first show that for a nondecomposable \(\omega\), at least \(\delta_q q^n\) vectors \(a\) have a nondecomposable contraction \(\iota_a\omega\). Let \(E\) be the linear image of the contraction map. If every nonzero element of \(E\) is decomposable, the structure theorem for decomposable subspaces of an exterior power gives two alternatives: the constituent \((d-1)\)-dimensional supports all contain a fixed \((d-2)\)-plane, or all lie in a fixed \(d\)-plane of \(V^*\). This is Ghorpade–Patil–Pillai, Theorem 6; see also the argument below.

In the first alternative, choose a nonzero covector \(\lambda\) in the common \((d-2)\)-plane (here \(d\ge3\)). Every contraction is divisible by \(\lambda\). In a basis with \(\lambda\) as the first covector, contract with the first dual basis vector: the result has no \(\lambda\)-factor and so must vanish. Therefore \(\omega\) itself has no \(\lambda\)-terms. Contracting with any other dual basis vector now yields a form with no \(\lambda\)-terms, so again vanishes. This would force \(\omega=0\). In the second alternative all contractions use covectors in a single \(d\)-space \(E_0\). For any \(b\) annihilating \(E_0\), we have \(\iota_b\iota_a\omega=0\) for all \(a\), hence \(\iota_b\omega=0\). So \(\omega\) descends to the \(d\)-dimensional quotient, making it decomposable. This proves existence of a nondecomposable contraction.

For completeness, the two alternatives can be seen from the maximal-clique argument in the Grassmann graph. Two different supports of simple \(j\)-forms must meet in dimension \(j-1\) for their sum to be simple. In fact, if the intersection has dimension \(u\le j-2\), factor out its volume. A sum of two nonzero top forms on disjoint \((j-u)\)-spaces then has radical zero there since single contractions have disjoint supports in degree \(j-u-1\ge1\). Thus the sum has essential dimension \(2j-u>j\). Fix two different supports \(A,B\), with \(D=A\cap B\), \(T=A+B\). A third \(j\)-plane adjacent to both contains \(D\) or lies in \(T\): if not containing \(D\), its intersections with \(A,B\) have sum dimension \(j\), hence span it in \(T\). If there is such a third plane \(C\subset T\) not containing \(D\), then any plane containing \(D\) but not lying in \(T\) meets \(C\) in dimension at most \(j-2\) and is forbidden. This gives either a common \((j-1)\)-subspace or a common containing \((j+1)\)-space; the cases with just one support are immediate.

The cone of simple \((d-1)\)-forms, including zero, is cut out by the homogeneous quadratic Plücker equations. Some such quadratic is nonzero on one of the contractions just found. Pull it back by the linear map \(a\mapsto\iota_a\omega\). Over \(\mathbb F_q\) with \(q>2\), the zero bound for a nonzero polynomial of total degree two is at most \(2 q^{n-1}\). Over \(\mathbb F_2\), reduce \(x_i^2\) to \(x_i\); the resulting Boolean polynomial is not the zero function and still has degree at most two. Choosing a maximal nonzero monomial of degree \(j\le2\), each fixing of the other variables leaves its top monomial nonzero and therefore leaves at least one nonzero value on the \(j\)-cube. This gives at least \(2^{n-2}\) bad-for-decomposability contractions, as claimed.

The \({k\brack w}_q\) planes contained in \(R\) are all double-contraction-null. Each double-contraction-null plane not contained in \(R\) has at least \(q^w-q^{w-1}=q^{w-1}(q-1)\) vectors outside \(R\). For each \(a\notin R\) such a plane containing \(a\) must lie in \(\operatorname{rad}(\iota_a\omega)\), which contains \(a\) and has dimension at most \(s+1\). There are at most \({s\brack w-1}_q\) planes through \(a\). When \(\iota_a\omega\) is nondecomposable the ambient dimension becomes at most \(s-1\), so the count is at most \({s-2\brack w-1}_q\). For \(w-1\ge1\),
\[
 {s-2\brack w-1}_q\le q^{-2}{s\brack w-1}_q ,
\]
by the product formula (or an incidence count projecting to the first vector). Counting incidences with \(a\) outside \(R\), then dropping the nonpositive terms \(-q^k\), gives the upper estimate
\[
 {k\brack w}_q+
 \frac{q^n[1-\delta_q(1-q^{-2})]}{q^{w-1}(q-1)}\,{s\brack w-1}_q
\]
in the nondecomposable case. Compare \({k\brack w}_q\le {s\brack w}_q\) and subtract from (1); this proves (2) and strictness.

For a decomposable \(\omega\), \(R\) has dimension \(s\), and the condition is exactly that \(W\) project to dimension at most one in \(V/R\). For \(a\notin R\) the radical of \(\iota_a\omega\) is \(R+\langle a\rangle\), so every \(w\)-plane through \(a\) in it works and has exactly \(q^{w-1}(q-1)\) vectors outside \(R\). This proves (1), including the two boundary counts.

## 2. Fixed-degree Boolean bent count when the slope is below the top degree

Let \(3\le d\le m\), and put \(L_j=\prod_{i=1}^j(2^i+1)\), \(L_0=1\). Consider
\[
 f(x,y)=x\cdot\pi(y)+h(y),\qquad x,y\in\mathbb F_2^m,
 \qquad \deg h=d,\quad \deg\pi\le d-2,
\tag{3}
\]
where \(\pi\) is a permutation. This is bent by Walsh summation in \(x\); all functions admitting such a presentation after affine changes are included. An M-subspace is a subspace with identically vanishing second differences along every pair of its directions.

**Theorem 2.** The maximum number of \(m\)-dimensional M-subspaces in (3) is
\[
 \boxed{L_{m-d}\left[1+(2^d-1)2^{m-d+1}\right].}
\tag{4}
\]
Equality holds exactly when the permutation is affine and, after a linear change of \(y\)-coordinates, every term of \(h\) of degree three or higher uses a single group of \(d\) coordinates. Equivalently there is a \(d\)-dimensional quotient of the \(y\)-space through which \(h\) factors modulo degree at most two. The degree assumption makes the top coefficient in this quotient nonzero.

### Proof

Let \(U\) be an \(m\)-dimensional M-subspace. Write \(W\) for its projection to the \(y\)-space, \(w=\dim W\), and \(H=U\cap(\mathbb F_2^m\times0)\), of dimension \(m-w\). For any projected directions \(a,b\in W\), choose lifts \((x_a,a),(x_b,b)\). The second derivative of \(f\) along these lifts, as a function of \(x,y\), is
\[
 x\cdot D_aD_b\pi(y)+x_a\cdot D_b\pi(y+a)+x_b\cdot D_a\pi(y+b)+D_aD_bh(y).
\tag{5}
\]
Thus \(\pi\) is affine on each \(W\)-coset. Mixed derivatives with \((u,0)\), \(u\in H\), imply \(D_a\pi(y)\in H^\perp\). On a fixed coset, the direction map \(A_y:W\to H^\perp,\ a\mapsto D_a\pi(y)\) is linear and injective since \(\pi\) is injective, so it is an isomorphism. In particular for each candidate \(W\), the shadow intersection \(H\) is uniquely determined, by taking \(H^\perp\) to be the image of the same direction map at \(y=0\).

For such a \(W\), all possible \(U\) are graphs of lifts \(T:W\to\mathbb F_2^m/H\) over \(H\). At \(y=0\) any two valid lifts differ by a map whose associated bilinear form \(\langle T(a),A_0(b)\rangle\) is symmetric, by (5) and the constancy of the slope on each coset. Since \(A_0\) is invertible, there are at most \(2^{w(w+1)/2}\) lifts, including the \(w=0\) convention. This argument is an upper bound even if other cosets rule out additional lifts.

Let \(\omega_h\) be the exterior form of the top degree-\(d\) part of \(h\). In (5) the non-\(x\) terms involving a derivative of \(\pi\) have degree at most \(d-3\). Hence vanishing of the entire derivative implies \(\iota_b\iota_a\omega_h=0\). The number of \(U\) over each \(w\) is bounded by \(2^{w(w+1)/2} C_w(\omega_h)\). Apply Theorem 1 term by term, using the decomposable case for the bound.

For a model attaining this sum, first take \(\pi(y)=y\) and \(h(y)=y_1\cdots y_d\). The slope symplectic term contributes its alternating form, while the higher-degree derivative vanishes for every pair projecting to at most a line among the first \(d\) coordinates. For any such \(W\), exactly \(2^{w(w+1)/2}\) lifts solve (5); the others cannot by the top-degree obstruction. The exact sum can be counted as follows. Write \(R\subset\mathbb F_2^{2m}\) for the coisotropic subspace annihilated by the first \(d\) coordinates of \(y\), for the standard alternating form of the dot-product quadratic. Lagrangian \(m\)-planes inside \(R\) contain \(R^\perp\) and give \(L_{m-d}\). For each of \(2^d-1\) projected lines, its inverse image is a coisotropic space one dimension larger, yielding \(L_{m-d+1}\) Lagrangian planes in that space. Exactly \(L_{m-d}\) were already inside \(R\), and the remaining families are disjoint. The number \(L_j\) for a \(2j\)-dimensional symplectic space follows, for example, by counting incidences of a Lagrangian with a nonzero vector it contains and reducing by that vector's line. This yields (4).

If equality holds, every line \(W=\langle a\rangle\) must attain its two-lift bound: the decomposable and arbitrary top-form counts for lines coincide, and every other term was bounded independently. Thus \(D_a\pi(y)\) lies in a fixed line and never vanishes, and so is constant for every \(a\ne0\). This implies that \(\pi\) is affine. Normalize it to the identity by a linear change of \(x\) and an affine output addition. Theorem 1 also forces the top form to be decomposable: when it is not, there is already a strict loss at \(w=2\). Choose \(y\) coordinates so that \(\omega_h\) is supported on the first \(d\) coordinates, and let \(R_y\) be their common kernel. To attain the two-plane contributions, \(D_aD_b h\) must be constant for every pair \(a\in R_y,\ b\) (all their planes meet the top-form condition), because the \(\pi\)-terms in (5) are now constant. Equivalently \(D_a h\) is affine for every \(a\in R_y\). In adapted coordinates this says exactly that none of the square-free monomials of degree at least three uses any of the remaining \(m-d\) variables: take \(a\) to be each of their coordinate directions. Conversely if all high terms fit in those \(d\) coordinates, their second derivatives vanish on every plane projecting to at most a line there. A remaining quadratic term contributes a fixed alternating matrix on each \(W\); every such matrix is the alternating part of a bilinear form, and the same \(2^{w(w+1)/2}\) choices of lift result. Thus (4) is attained and the full equality criterion follows.

## 3. Scope and sources

- [Ghorpade, Patil and Pillai, *Decomposable subspaces, linear sections of Grassmann varieties, and higher weights of Grassmann codes*, Theorem 6](https://arxiv.org/abs/0710.5161) is the structure theorem used in §1; Plücker equations and the Gaussian incidence count are classical. [Cardinali, Giuzzi and Pasini, *A geometric approach to alternating k-linear forms*, §2.3](https://arxiv.org/abs/1601.08115) studies upper radicals of Grassmann hyperplanes; the count here concerns simultaneous contraction across all pairs of the chosen plane, with exact extremal value across exterior forms and all \(w\). The concepts overlap, especially for \(d=3,w=2\), and this is not a claim that the individual ingredients or terminology are new.
- [Pasalic, Polujan, Kudin and Zhang, *Design and analysis of bent functions using M-subspaces*, §6 item 1](https://arxiv.org/pdf/2304.13432) propose the dot product plus degree-\(d\) monomial as an extremizer. Theorem 2 verifies the proposed value in the non-leading-permutation class (3), and characterizes its equality cases. It does **not** settle their question for presentations in which \(\deg\pi=d-1\) and no alternative chart satisfies (3). The companion [maximum-degree note](maximum-degree-bent-m-subspaces.md) handles the whole \(d=m\) case by a different argument, with no slope restriction.
- Everything here is abstract finite geometry and Boolean algebra. The verification uses only explicit finite fields and Boolean truth functions.
