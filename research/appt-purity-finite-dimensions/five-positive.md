# Five positive eigenvalues reduce to the two-qutrit problem

**Yongxian Zhang** · AI-assisted research draft. This is a necessary condition for a counterexample in arbitrary dimensions. The two-qutrit case with five positive eigenvalues remains open in this argument.

**Theorem.** Let $W$ be block positive on $A\otimes B$ with exactly five strictly positive eigenvalues. If $\mathrm{Tr}(WY)<0$ for an absolutely PPT operator $Y$, then $W$ itself is supported on a $3\times3$ tensor product. The compression of $Y$ there is APPT and entangled.

Consequently, if the two-qutrit APPT question is true, any witness detecting an APPT state in any dimension must have at least six positive eigenvalues. Without that assumption, [four or fewer are excluded](bilinear-inertia.md).

## 1. Reducing to two local ranks equal to three

Use the notation and conclusions of the [bilinear inertia proof](bilinear-inertia.md), including
$$
 W=L^* J L,\quad F(a,b)=L(a\otimes b),\quad
 d=\dim F(A,b),\quad e=\dim F(a,B),\quad
 r=\dim(F(A,b)+F(a,B))
$$
at generic pairs. The target $E$ has dimension $s=5+q\ge6$. If $\alpha=r-e$ or $\beta=r-d$ is one, Lemma 5 of that proof and the two-row theorem exclude detection. By (3) there, $\alpha+\beta\le4$. Hence
$$
                  \alpha=\beta=2,\qquad r=5,\qquad d=e=3 .
$$
The space $V$ of directions common to the generic derivative images is zero. Otherwise Lemma 4 removes a positive summand, leaving at most four positive eigenvalues, which cannot detect PPT. In particular no nonzero vector belongs to $F(A,b)$ for generic $b$.

Discard directions $a$ with $F(a,B)=0$ and directions $b$ with $F(A,b)=0$ by restricting to their orthogonal complements. This just restricts to the local supports of $W$. We prove that neither remaining dimension exceeds three.

## 2. A dependency among operators

Suppose $\dim A>3$. For $a\in A$ put $T_a b=F(a,b)$. Choose a minimal nonzero subspace $A'\subseteq A$ such that for each $b$ the evaluation $a\mapsto T_a b$ on $A'$ fails to be injective. Such a subspace exists because every four-dimensional subspace has this property. Put $k=\dim A'$ and $E'=\mathrm{span}\,F(A',B)$. Then $2\le k\le4$, and $\dim F(A',b)=k-1$ generically by minimality.

We use [de Seguins Pazzis, *Local linear dependence seen through duality II*, Theorems 1.1 and 1.2](https://arxiv.org/pdf/1306.5722#page=6). The operators $T_a$ for $a\in A'$ form a minimal locally linearly dependent space. On quotienting $B$ by their common kernel and taking target $E'$ this is a reduced space of dimension $k$. Those theorems give
$$
                    \dim E'\le\binom{k}{2}.
$$
At equality for $k=3,4$ the space is of alternating kind, since $\binom{k}{2}>1+\binom{k-1}{2}$. In coordinates this means
$$
              F(a,b)=a\wedge Rb\qquad(a\in A')
              \quad\text{in }E'\simeq\Lambda^2 A', \tag{1}
$$
where $R:B\to A'$ is onto. Indeed the inducing alternating map factors through $\Lambda^2 A'$ and is onto $E'$ of the same dimension. All coordinate changes here serve to describe the image of $F$. We keep the original Hermitian form when evaluating it.

The case $k=2$ would give a fixed line $E'$ inside $F(A,b)$ generically, which was excluded.

## 3. Four operators

If $k=4$, the generic space $F(A',b)$ already has dimension three and equals $F(A,b)$. Thus $E'=E$, so $s=6$ and (1) holds. For generic $b$, every $F(a,b)$ lies in $A'\wedge Rb$ and is a simple bivector. By polynomial continuation all values obey
$$
                         w\wedge w=0 .
$$
Conversely, all simple bivectors occur already on $A'\times B$. In dimension four this single quadratic equation characterizes them, by the skew matrix normal form or the vanishing of the four-by-four Pfaffian.

## 4. Three operators

If $k=3$, the image of $F$ in $E/E'$ has rank at most one as a function of $a$ at each fixed $b$, by $d=3$ and $\dim F(A',b)=2$ generically. A linear space of matrices of rank at most one has either common image line or common row line. Indeed a pair with both factors independent would have sum of rank two, and comparison with one fixed nonzero element then forces a common factor for the entire space. The common image option is impossible since $\dim(E/E')\ge3$ and the values span the quotient. Thus the quotient map has the form
$$
                          \ell(a) T b
$$
for a linear form $\ell$ and a surjection $T:B\to E/E'$. The rank bound $e=3$ gives $\dim(E/E')\le3$, so $s=6$, $\dim E'=3$ and (1) holds again.

Split the target into $E'$ and its quotient. Write the first component as $G(a,b)$. For any $a$ with $\ell(a)\ne0$, the map $F(a,\cdot)$ already has rank three on projecting to the quotient. Hence $G(a,\ker T)=0$, and by linearity this holds for all $a$. In particular $\ker T\subseteq\ker R$, with equality by rank. Identify $Tb$ with $y=Rb\in\mathbb C^3$. Pick $a_0$ with $\ell(a_0)=1$ and write $G(a_0,b)=M y$. Subtract $M$ times the second target component from the first by an invertible change of coordinates.

For generic $b$, $F(A,b)$ is now the sum of $(\mathbb C^3\wedge y,0)$ and the line through $(0,y)$ by dimension. Thus all values $(w,z)$ obey
$$
                          w\wedge z=0 ,
                 \qquad w\in\Lambda^2\mathbb C^3,\quad z\in\mathbb C^3 .
$$
All solutions with $z\ne0$ occur by taking $y=z$ and $a=a_0+x$ for $x\in A'$ since $\ell(A')=0$. The remaining solutions are limits, by taking nonzero $z$ tending to zero inside the kernel of $w\wedge(\cdot)$.

## 5. Applying the single quadratic test

In either case the closure of the set of values of $F$ is the zero set of one nonzero quadratic form $Q_E$ on $E$. By block positivity the form $J$ is nonnegative on this whole set. Pull the equation back by $L$. This gives a nonzero quadratic equation on $A\otimes B$ vanishing on all product vectors, and $W$ is nonnegative on its entire zero set. The [single-quadric theorem](single-quadric.md) excludes detection of APPT. One can use the pullback on the original space even if local kernels were discarded.

This proves $\dim A\le3$ on the local support. Interchanging the factors proves the bound on $B$. Both dimensions are at least three by $d=e=3$. Compress $Y$ to the two supports. It stays APPT by extending each unitary by the identity before compression, and the unchanged negative pairing certifies entanglement. $\square$
