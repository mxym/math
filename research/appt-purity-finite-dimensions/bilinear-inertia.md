# Sharp inertia of block-positive matrices and a reduction by bilinear forms

**Yongxian Zhang** · AI-assisted research draft. No claim of priority or independent verification.

Let $W$ be Hermitian on $A\otimes B$ for finite-dimensional complex Hilbert spaces. Assume it is nonnegative on product vectors and has $p$ strictly positive and $q\ge1$ strictly negative eigenvalues, counted with multiplicity. Put $s=p+q$. The [earlier rank argument](positive-inertia.md) gave $q\le(p-2)^2$. The lower bound $p\ge3$ was proved in [Feng et al., Lemma 11](https://arxiv.org/pdf/2204.09252#page=8).

**Theorem 1.** The exact dimension-independent upper bounds at given $p$ are
$$
 \boxed{\quad q\le\left\lfloor\frac{(p-1)^2}{4}\right\rfloor,\qquad
 \mathrm{rank}\,W\le\left\lfloor\frac{(p+1)^2}{4}\right\rfloor.\quad} \tag{1}
$$
At equality the range of $W$ is a tensor product of local dimensions $\lfloor(p+1)/2\rfloor,\lceil(p+1)/2\rceil$ in some order. Equality occurs for every $p\ge3$ if the ambient spaces accommodate these dimensions.

**Theorem 2.** If $p\le4$, then $W$ is a sum of a positive semidefinite operator and a block-positive operator supported on a product of local dimensions at most two and three, in some order. In particular it cannot detect any PPT operator. This uses the [Horodecki separability theorem for two by two and two by three](https://arxiv.org/abs/quant-ph/9605038) on the compression.

The general reduction below also applies when $p$ is large. For fixed $p$, apart from a positive summand, the local dimensions needed are bounded independently of the original dimensions. An [additional reduction using a quadric](five-positive.md) treats $p=5$.

## 1. A linear map and the dimension of its derivative

Choose a surjection $L:A\otimes B\to E=\mathbb C^s$ such that $W=L^*JL$ with $J=\mathrm{diag}(I_p,-I_q)$. Write
$$
 F(a,b)=L(a\otimes b),\qquad
 S=\{f\circ L:f\in E^\vee\}\ \subset A^\vee\otimes B^\vee
$$
Here $S$ is the pullback of the space of complex linear forms on $E$. All bilinear forms below are complex linear in both variables. Define the generic dimensions
$$
 d=\dim F(A,b),\qquad e=\dim F(a,B),\qquad
 r=\dim\big(F(A,b)+F(a,B)\big).
$$
Here and below generic means outside a proper algebraic exceptional set. Simultaneous maximal ranks and $F(a,b)\ne0$ hold on such an open set by nonvanishing minors. The third space is the image of the derivative of $F$. We have
$$
         r\le p,\qquad d+e\ge r+1. \tag{2}
$$
The second inequality follows from the common vector $F(a,b)$. For the first, write $F=(F_+,F_-)$ according to $J$. On every fixed fibre $F_+=c$, all entries of $F_-$ are bounded by $\|c\|$ by block positivity. Each entry takes only finitely many values there. Indeed the image of an algebraic set under a polynomial map to the complex line is constructible by [Chevalley's theorem](https://stacks.math.columbia.edu/tag/054K), hence finite or cofinite. On the open set of maximal derivative rank of $F_+$, the local fibres are complex submanifolds by the constant rank theorem. Thus $F_-$ is locally constant along each such fibre, so the derivative rank of $F$ is at most that of $F_+$. This proves (2).

## 2. Vanishing in two sets of directions

At a generic pair let
$$
 N_{ab}=\{C\in S:C(a,B)=C(A,b)=0\},\qquad \dim N_{ab}=s-r.
$$
Put
$$
 A_0=\{x:F(x,b)\in F(a,B)\},\qquad
 B_0=\{y:F(a,y)\in F(A,b)\}.
$$
Then $\mathrm{codim}\,A_0=r-e$ and $\mathrm{codim}\,B_0=r-d$.

**Lemma 3.** Every $C\in N_{ab}$ vanishes on $A_0\times B$ and on $A\times B_0$.

**Proof.** For $x\in A_0$ choose $y$ so that $F(x,b)+F(a,y)=0$. The kernel of the derivative has constant dimension near the pair. Extend $(x,y)$ locally to a differentiable section of this kernel by solving with a fixed nonsingular minor. Differentiate the kernel identity in the direction $(0,v)$ at $(a,b)$. The derivatives of the section give terms in $F(A,b)+F(a,B)$, leaving $F(x,v)$ in that same space. Apply the linear functional on $E$ defining $C$. This proves $C(x,v)=0$ for all $v$. Differentiating in the other variable gives the assertion for $B_0$. $\square$

Consequently, with $\alpha=r-e$ and $\beta=r-d$,
$$
  q\le s-r\le \alpha\beta,\qquad
  \alpha+\beta\le r-1\le p-1 . \tag{3}
$$
Both $\alpha,\beta$ are positive. This proves (1). At equality one has $r=p$, $\alpha+\beta=p-1$, $|\alpha-\beta|\le1$, and $s=de$ with $d=\alpha+1,\ e=\beta+1$. These equalities follow from integer maximization of the product, since $p\ge3$.

## 3. The support at equality and sharp examples

Let $P$ be the projection onto the range of $W$ and put $H=\mathrm{Tr}_B P$, $K=\mathrm{Tr}_A P$, $u=\mathrm{Tr}\,H^2$, $v=\mathrm{Tr}\,K^2$. Compression of $P$ at a unit vector of $B$ has rank at most $d$ and is bounded by the identity, so $K\preceq d I$. Likewise $H\preceq e I$. In particular $u\le es,\ v\le ds$.

Compressing at a standard circular Gaussian on $B$ and using the two Gaussian pairings as in the [projection calculation](positive-inertia.md#2-the-support-projection), then interchanging the factors, gives
$$
      s^2+v\le d(s+u),\qquad s^2+u\le e(s+v).
$$
At $s=de$ write $u=es-U$, $v=ds-V$. These inequalities become $V\ge dU$, $U\ge eV$. Thus $U=V=0$. It follows that $H,K$ are respectively $e,d$ times projections of ranks $d,e$. The projection $P$ is supported on the tensor product of these ranges by positivity, and has its full dimension.

To attain the bound take the balanced sizes $d,e$ with $d+e=p+1$. Identify each factor with polynomials in one variable of degrees below $d,e$ respectively. The linear map on the tensor product induced by multiplying polynomials has rank $d+e-1=p$. Its kernel has no nonzero product vector, since complex polynomials form an integral domain. With $P_0$ the projection onto that kernel, the maximum $c$ of the expectation of $P_0$ on unit products is strictly less than one by compactness. Then $I-(1+\epsilon)P_0$ is block positive for small $\epsilon>0$, with exactly the claimed inertia. Extension by zero preserves block positivity. $\square$

## 4. Removing a positive summand

Let $S_0\subset S$ be the span of all $N_{ab}$ at generic pairs, identifying $S$ with $E^\vee$. This span is unchanged on restricting to any nonempty Zariski open subset of the pairs of maximal ranks. Indeed on each minor chart one has a rational basis for $N_{ab}$, and linear identities on a nonempty open subset extend throughout each chart by density. Write $V=S_0^\perp\subset E$ for the annihilator under the linear pairing.

**Lemma 4.** One can split $W=P_1+W_0$ with $P_1\succeq0$ and $W_0$ block positive of inertia $(p-\dim V,q)$ on its range. The linear forms for $W_0$ span exactly $S_0$. If $S_0\subset U\otimes T$ for $U\subset A^\vee,\ T\subset B^\vee$, then $W_0$ is supported on the corresponding local subspaces of dimensions $\dim U,\dim T$.

**Proof.** Fix a generic pair and $v\in V$. The vector $v$ belongs to the image of the derivative of $F$ throughout a neighborhood of the pair. By the constant rank theorem this local image is an open patch of a submanifold to which the constant field $v$ is tangent. The line $F(a,b)+tv$ therefore lies in the image for small complex $t$. One can also integrate a local holomorphic lift of $v$ obtained by inverting a derivative minor. The set of all $t$ for which the line point is attained is constructible by Chevalley's theorem applied to the equations $F(x,y)=F(a,b)+tv$. Thus it is cofinite. By continuity and density,
$$
         (F(a,b)+tv)^*J(F(a,b)+tv)\ge0
$$
for **every** $t$ and every pair $(a,b)$. This forces $J$ to be positive semidefinite on $V$. A null vector $v$ there would have $v^*J F(a,b)=0$ for all pairs by the linear term. These values span $E$, and $J$ is nonsingular. Thus $J$ is positive definite on $V$.

Split $E$ into $V$ and its $J$-orthogonal complement. Projecting $F$ onto the latter subtracts a vector in $V$, so the displayed inequality makes the remaining form block positive. The two projections of $L$ are surjective onto their respective spaces and the second has row space $S_0$. This proves all claims. $\square$

Let $U,T$ be the smallest factor spaces supporting $S_0$ as above. Put $l=\min(\alpha,\beta)$. Then
$$
              \dim U\le ld,\qquad \dim T\le le . \tag{4}
$$
Indeed $S_0$ is spanned by matrices of rank at most $l$ by Lemma 3. Select such matrices one by one, each adding a new direction to the span of their column spaces, until they span $U$ in the first factor. At a generic fixed $b$ their columns $C(\cdot,b)$ are linearly independent, since each avoids the preceding column span. Hence at most $d$ are needed. Interchange the factors for $T$.

## 5. When one codimension is one

**Lemma 5.** If $\alpha=1$ then $\dim U\le2$. If $\beta=1$ then $\dim T\le2$.

**Proof.** Suppose $\alpha=1$. For generic $a$ let $S^a=\{C\in S:C(a,B)=0\}$. It has dimension $s-e=s-r+1\ge2$. Evaluation $C\mapsto C(\cdot,b)$ on this space has rank one at generic $b$, by the dimension of $N_{ab}$. It has rank at most one everywhere by minors. Therefore
$$
               S^a=u(a)\otimes T_a\qquad (0\ne u(a)\in A^\vee).
$$
In fact if one of these matrices had rank at least two, pointwise dependence would make each other matrix a scalar multiple of it. To see this, use two arguments with independent images and their sum, then compare each further argument with one of those two, using both for an argument in the kernel. This would contradict $\dim S^a\ge2$. For rank-one matrices a generic evaluation sees all the column directions of a basis at once, proving the assertion.

The projective direction $[u(a)]$ depends rationally on $a$, by solving for a basis of $S^a$ and taking a nonzero column. It satisfies $u(a)(a)=0$. For generic $a,c$ in its domain,
$$
 u(a)(c)=0\quad\Longrightarrow\quad S^a=S^c
                     \quad\Longrightarrow\quad [u(a)]=[u(c)]. \tag{5}
$$
The first implication is inclusion and equality of dimensions.

Here is a proof that these directions lie in a fixed two-dimensional space. Choose generic $a_0,a_1$ with $u(a_0)(a_1)$ and $u(a_1)(a_0)$ nonzero. The rational map on the line $a(t)=a_0+t a_1$ is nonconstant. Represent it by a polynomial vector $w(t)$ with no common factor, of degree $D\ge1$. Outside a finite exceptional set its evaluation on $a_1$ is nonzero, and
$$
                 -w(t)(a_0)/w(t)(a_1)=t .
$$
Hence distinct such parameters give distinct directions. For generic $c$, the polynomial $w(t)(c)$ has degree $D$, avoids the exceptional set, and has only simple roots. For the last assertion, $w,w'$ are independent except at finitely many parameters by the displayed ratio. A repeated root away from these finitely many points imposes two independent linear equations on $c$ with just one moving parameter, giving a set of dimension at most $\dim A-1$. At any exceptional parameter the single root equation already cuts out a proper hyperplane since $w$ never vanishes. This proves the generic assertion.

By (5) every root must give the one direction $[u(c)]$, so $D=1$. As the roots exist for generic $c$, the two coefficients of this linear polynomial vector span all the generic directions $u(c)$. Since $N_{ab}\subset S^a$, this proves the lemma. $\square$

**Conclusion.** If $p\le4$, (3) forces $l=1$. By (4) each factor of $W_0$ has dimension at most $p-1\le3$, and by Lemma 5 one has dimension at most two. This proves Theorem 2. In any dimension, $l=1$ rules out detection of APPT by [Johnston's two-row theorem](https://arxiv.org/abs/1309.2006). Here a compression onto a product subspace preserves APPT because any unitary on that subspace extends by the identity, and local compressions preserve PPT with the conjugate local isometry on the transposed side.

Thus a witness detecting APPT must have $p\ge5$, $\alpha,\beta\ge2$, and $q$ in the range (1). Among detecting witnesses, minimizing the positive count also forces $S_0=S$ by Lemma 4.
