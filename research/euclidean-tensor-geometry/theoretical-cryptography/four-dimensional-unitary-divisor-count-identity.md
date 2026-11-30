# A four-dimensional clipped quadratic count identity

This is an exact set-cardinality representation for the unitary divisors in a bounded interval, using ordinary lattice points and two homothetic, concentric quadratic sublevel sets with the same box. It improves the dimension and removes the multiplicity in the specific [five-dimensional construction, §§1 and 3](https://github.com/mxym/math/commit/af931b160d54f86fc9da6dd0a5e19c0acb67f9bb). It supplies no efficient way to evaluate either count or the difference, and does not assume any counting oracle is realizable at polynomial bit cost.

## Single inverse coordinate

Fix integers $N\ge3$ and $2\le R\le\lfloor\sqrt{N}\rfloor$. Use the box
$$
\mathcal B=[2,R]\times[2,N]\times[0,N-1]\times[0,T],
\qquad T=4N^2,
$$
with coordinate names $(x,y,u,t)$. Whenever $xy=N$,
$$
\gcd(x+y,N)=1\quad\Longleftrightarrow\quad\gcd(x,y)=1.
$$
Indeed, a prime dividing $N$ divides at least one of $x,y$, and divides their sum if and only if it divides both. The gcds themselves need not be equal. It follows that $(x+y)u\equiv1\bmod N$ has exactly one representative in $[0,N-1]$ for a coprime pair and none for a noncoprime pair. This does not use oddness or squarefreeness of $N$.

## Positive-definite quadratic shell

Let $B=N^2+1$, $D=NB$, and set
$$
\begin{aligned}
P(x,y,u)&=D(1+x^2+y^2+u^2)+N(xy-N)+B((x+y)u-1),\\
S&=8(T+1)^2,\qquad G(x,y,u,t)=P(x,y,u)-Dt+t^2/S.
\end{aligned}
$$
Use the clipped bodies $K_\pm=\mathcal B\cap\{G\le\pm 1/2\}$. For every integral point of the box,
$$
(x,y,u,t)\in K_+\setminus K_-
\quad\Longleftrightarrow\quad
P(x,y,u)=Dt. \tag{1}
$$
In fact $P-Dt$ is integral and $0\le t^2/S<1/8$ on the box, so only the zero integer can put $G$ in $(-1/2,1/2]$.

Since $\gcd(N,B)=1$, the equation $D\mid P$ is equivalent to the two conditions $B\mid xy-N$ and $N\mid (x+y)u-1$. This follows by reducing the displayed polynomial modulo $B$ and $N$, where the multipliers $N$ and $B$ respectively are units. The strict bound $|xy-N|<B$ follows from $0<xy\le N^2$ throughout the box. Hence the first condition enforces an equality, not merely a congruence. If both conditions hold, $t=P/D$ is integral and belongs to $[0,T]$: more generally throughout the box,
$$
\frac{P}{D}=1+x^2+y^2+u^2+\frac{xy-N}{B}+\frac{(x+y)u-1}{N}
$$
is positive and at most $3N^2+2+2N\le T$ for $N\ge3$. The lower bound uses $x^2+y^2\ge8$, $(xy-N)/B>-1$, and $((x+y)u-1)/N\ge-1/N$. For the upper bound the last term is at most $2N$ and all three squared variables are at most $N^2$ each. Thus $t$ introduces no additional fibre multiplicity and never deletes an admissible point.

The exact count identity is
$$
|K_+\cap\mathbb Z^4|-|K_-\cap\mathbb Z^4|
=
\big|\{x\in[2,R]\cap\mathbb Z:
      x\mid N,\ \gcd(x,N/x)=1\}\big|. \tag{2}
$$
Indeed $y$ is fixed by the equality, $u$ is unique by the inverse condition, and $t$ is uniquely determined by (1). Both directions use the ordinary standard lattice, without a secondary lattice condition.

The Hessian on $(x,y,u)$ has diagonal $2D$ and off-diagonal entries $N,B,B$. It is symmetric and strictly diagonally dominant with positive diagonal: the row sums off the diagonal are $N+B,N+B,2B$, all smaller than $2D$. The $t$ block is the positive scalar $2/S$ and there is no mixed term between the blocks. Hence the uncut sublevel sets are ellipsoids with the same positive-definite form. The common center is $(0,0,0,SD/2)$, an integer point. Both ellipsoids are nonempty before clipping, since the minimum $D-N^2-B-SD^2/4$ is less than $-1/2$ (use $D-N^2-B<D$, $S\ge8$ and $D\ge30$). Center reflection pairs all other uncut lattice points, so both uncut counts are odd, and their difference modulo two is zero. Dropping the box is not an equivalent operation.

All input coefficients and endpoints have $O(\log N)$ bits, since $T=O(N^2)$, $S=O(N^4)$ and $D=O(N^3)$. The coefficients after integer scaling by $2S$ are $O(N^7)$ in absolute value. Centering, if used, still produces numbers of $O(\log N)$ bits, since $SD/2=O(N^7)$ and the completed-square constant before scaling has size $O(N^{10})$. Describing the two bodies involves only a fixed number of elementary integer arithmetic operations on such operands. This size estimate is for the description, not for the count of lattice points.

## Comparison and fixed checks

The earlier five-dimensional construction uses a two-coordinate Bézout witness with multiplicity $x$, interpreted modulo two on odd $N$. Here the single inverse has literal multiplicity one and the two modular tests share the single height variable through CRT. This gives the stated one-coordinate improvement even when $N$ is even. It is not a claim of optimal dimension. Barvinok's [§6 discussion of four-balls](https://sites.lsa.umich.edu/barvinok/wp-content/uploads/sites/1434/2025/05/lecture.pdf), using the [Bach–Miller–Shallit exact divisor-sum relation](https://www.cs.cmu.edu/~glmiller/Publications/Papers/BMS86.pdf), refers to **full exact counts** for standard Euclidean balls. Equation (2) uses a different, clipped positive-definite family and does not derive any low bit from the older ball-count statement. The [convex-hull results of Alcántara, Blanco, Criado and Santos](https://arxiv.org/abs/2501.19193v1) concern hulls and their vertices, not this exact difference of two lattice-point counts. No global priority or general counting complexity claim is made.

For four fixed small boxes, directly checking the two exact scaled inequalities gives the following. The conditions were evaluated even at every height in each of these fixed examples, not inferred by the divisor formula.

| $(N,R)$ | Clipped lower count | Clipped upper count | Shell point, if any |
| --- | ---: | ---: | --- |
| $(9,3)$ | 36777 | 36777 | none |
| $(12,3)$ | 122380 | 122381 | $(3,4,7,79)$ |
| $(15,3)$ | 307340 | 307341 | $(3,5,2,40)$ |
| $(18,4)$ | 969927 | 969928 | $(2,9,5,114)$ |
