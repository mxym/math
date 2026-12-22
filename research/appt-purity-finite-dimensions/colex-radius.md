# The maximum graph spectral radius on an $\ell_\alpha$ sphere with a prescribed number of edges

For a simple graph $G$, put
$$
 L_\alpha(G)=\max_{x\ge0,\ \sum_i x_i^\alpha=1}
 2\sum_{ij\in E(G)} x_i x_j,\qquad 1\le\alpha\le2.
$$
Each edge is counted once. Write the number of edges as $k=\binom r2+s$, $r\ge2$, $0\le s<r$. Let $C_{r,s}$ consist of a clique on $r$ vertices and one further vertex adjacent to $s$ clique vertices. Isolated vertices may always be added or deleted.

**Theorem.** For every $1\le\alpha\le2$,
$$
 L_\alpha(G)\le L_\alpha(C_{r,s}) \tag{1}
$$
in each of the following cases.

* $G$ has at most $r+1$ nonisolated vertices.
* $r\ge 10^6$, with no restriction on the number of vertices.
* $s=0$.

The endpoints are classical for every $k$. At $\alpha=1$ this follows from Motzkin–Straus, and at $\alpha=2$ it is Rowlinson's theorem on the Brualdi–Hoffman conjecture. See [Lu, introduction and Theorem 2](https://arxiv.org/pdf/1803.08653#page=3) for the historical statements and a bound tight at triangular sizes. For the graph parameter see also [Kang and Nikiforov](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v21i3p21/pdf). The proof below treats the entire closed interval, with an explicit large-size cutoff. It is a written research draft without independent peer review, formal verification or a claim of priority.

For $1<\alpha\le2$ and $s>0$, evaluation of the right hand side needs only three nonnegative variables. With $h=r-s$ it is
$$
 \max_{s u^\alpha+h v^\alpha+w^\alpha=1}
 \big[(s u+h v)^2-su^2-hv^2+2suw\big]. \tag{2}
$$
Indeed, averaging over the $s$ universal vertices or over the $h$ remaining clique vertices increases the objective at fixed class sum unless the coordinates in that class are already equal. Renormalization can only help. An application to rank-constrained perturbations is given in the [companion note](rank-moments.md).

## 1. An interpolation bound

For $\alpha=1$, put all mass on a clique by repeatedly moving the entire mass of one of two nonadjacent positive vertices to the other. The objective is affine in the split, so one choice never decreases it. On a clique of size $t$ the maximum is $1-1/t$, attained at the uniform vector.

Suppose $1<\alpha\le2$, and write
$$
 q=\alpha/(\alpha-1)\ge2,\qquad \beta=\alpha-1=1/(q-1).
$$
If $t$ is the clique number and $\lambda$ is the ordinary spectral radius of $G$, then
$$
 L_\alpha(G)\le (1-1/t)^{1-2/q}\lambda^{2/q}. \tag{3}
$$
In fact, with $z_i=x_i^{\alpha/2}$ use Hölder over ordered edges, interpolating the products $z_i^2 z_j^2$ and $z_i z_j$ with weights $1-2/q,2/q$. One may replace $\lambda$ on the right by $z^t A_G z$ for a maximizing $x$, where $A_G$ is the adjacency matrix. The case $q=2$ uses just the second term. Since each row sum of $A_G^2+A_G$ is at most $2k$, $\lambda(\lambda+1)\le2k$. Thus $s=0$ follows immediately from (3), the clique giving $(r-1)r^{2/q-1}$.

## 2. The complement on $r+1$ vertices

Take $s>0$. Add isolated vertices to reach $r+1$ if necessary. The missing graph $F$ has $h=r-s$ edges. In $C_{r,s}$ these edges form a star. We prove that the star minimizes a separable sum of vertex costs plus the missing edge terms.

Let $\Lambda=L_\alpha(C_{r,s})$. Take an optimizing vector $x$ on $C_{r,s}$ and rescale it to be 1 on the universal vertices. All its entries are positive. Indeed a zero adjacent to a positive entry could be increased by $\varepsilon$ for a first order gain and a normalization cost of order $\varepsilon^\alpha$. The graph is connected. Write $S=\sum x_i$, $M=\Lambda\|x\|_\alpha^{2-\alpha}$, and
$$
 g(v)=S-v-Mv^\beta .
$$
The stationary equations are $M x_i^\beta=\sum_{j\sim i}x_j$. Hence $S=1+M$, $0<x_i\le1$, and the central and peripheral entries $a,b$ of the missing star satisfy
$$
 g(a)=hb,\qquad g(b)=a. \tag{4}
$$

Fix a function $\phi$ by $\phi(1)=0$ and $\phi'(v)=-2g(v)$ on $[0,\infty)$. It is nonnegative with its minimum at 1. For every nonnegative $w$ with $\sum w_i=S$, convexity of $t^{2/\alpha}$ gives
$$
 \Lambda\|w\|_\alpha^2
 \ge\Lambda\|x\|_\alpha^2+\frac{2M}{\alpha}
  \left(\sum w_i^\alpha-\sum x_i^\alpha\right).
$$
The graph quadratic form on $w$ is $S^2-\sum w_i^2-2\sum_{ij\in F}w_iw_j$. Consequently (1) follows if
$$
 \sum_i\phi(w_i)+2\sum_{ij\in F}w_iw_j
 \ \ge\ \phi(a)+h\phi(b)+2hab . \tag{5}
$$
The common linear term in $\sum w_i$ cancels.

For real $1\le A,B\le h$, consider
$$
 f(A,B)=\min_{u,v\ge0}
 \left\{2uv+\phi(u)/A+\phi(v)/B\right\}.
$$
Both variables can be capped at 1. First $f(h,1)$ is achieved at $(a,b)$. To see this, for fixed $u\in[0,1]$ the minimizing $v$ is $g^{-1}(u)$. On $0<u<1$ the ratio $g(u)/v$ decreases strictly. Indeed convexity of $g$ gives $-g'(u)/g(u)\ge1/(1-u)$, and
$$
 -v'/v=1/[v|g'(v)|]<1/(1-u)
$$
since $u=g(v)\ge1-v$ and $|g'(v)|>1$. Equation (4) gives the crossing with $h$. The derivative of the minimized expression in $u$ is $2v-2g(u)/h$, changing from negative to positive there. This also shows $S=g(0)>h$, by strict decrease and $g^{-1}(0)=1$.

Next, if $A+B\le h+1$, then $f(A,B)\ge f(h,1)$. Each argument can be increased without increasing $f$, so suppose $A+B=h+1$, $A\ge B$. All minimizers are interior, because $S>h$ and the first derivatives at 0 are strictly negative, while at 1 they are positive when the other variable is positive. We can take $u\le v$ by exchanging the two entries, since $\phi$ decreases on $[0,1]$. At a minimum $g(u)=A v,\ g(v)=B u$. The derivative at these fixed entries when $A$ increases and $B$ decreases at speed 1 is
$$
 -\phi(u)/A^2+\phi(v)/B^2\le0 .
$$
Indeed $\phi(t)/(t^2g(t)^2)$ decreases on $(0,1)$. Its logarithmic derivative is
$$
 -\frac{g(t)}{\int_t^1g(w)\,dw}-\frac2t-\frac{2g'(t)}{g(t)}\le0.
$$
Convexity gives $\int_t^1g(w)\,dw\le(1-t)g(t)/2$, and $-g'(t)/g(t)\le1/[t(1-t)]$ follows from $\beta t^\beta(1-t)\le1-t^\beta$ by integration. The minimum as a function of $A$ on this compact segment is Lipschitz by uniform bounds on the derivatives. Wherever it is differentiable its derivative is at most the derivative for the chosen minimizing pair, by holding the entries fixed in the right difference quotient. It is therefore nonincreasing.

Finally let $d_i$ be the degree in $F$. Distribute the vertex cost of each nonisolated vertex of $F$ equally among its incident edges. For each edge $ij$ one has $d_i+d_j\le h+1$, since the two sets of incident edges intersect in that one edge. Each edge with its allocated cost contributes at least $f(h,1)$, and the other vertex costs are nonnegative. Summing proves (5).

## 3. Controlling the number of clique vertices

Suppose $r\ge10^6$, $1\le s\le r-1$. Take a maximizing graph over all graphs with $k$ edges. This is a finite optimization after removing isolated vertices. Order its maximizing vector $x$ decreasingly. Keeping $x$ fixed, put the $k$ edges at the largest products $x_i x_j$, breaking ties by the lexicographic order of $(i,j)$ with $i<j$. The new graph still maximizes, and $x$ still optimizes its quadratic form. If an edge is present, decreasing either index while keeping distinct endpoints preserves an edge. The nonisolated vertices thus form a connected graph and have positive entries of $x$. Isolated vertices have zero entries.

Let $t$ be the size of the largest initial clique. The remaining $l$ vertices are independent, each joined to the first $a_j$ vertices for some $1\le a_j\le t-1$. Indeed an edge among the remainder would force the first $t+1$ vertices to be a clique. The clique number is $t$. Use the notation
$$
 \delta=r-t,\quad e=\sum_{j=1}^l a_j
 =\delta r-\delta(\delta+1)/2+s,\qquad
 d_j=t-a_j .
$$
From (3) and the value on $K_r$ we have $\lambda=r-1+u$ for some $0\le u<1$. More precisely,
$$
 1\le \frac{L_\alpha(G)}{(r-1)r^{2/q-1}}
 \le 1+\frac{2u-(q-2)\delta/t}{q(r-1)}. \tag{6}
$$
This is the weighted arithmetic-geometric mean inequality applied to (3) divided by the clique value.

Write $w$ for a unit nonnegative eigenvector for $\lambda$, and $T_i=\sum_{j\le i}w_j$ for $i\le t$. The coordinates decrease along the clique by the eigenvalue equation and nesting of the neighborhoods. In particular $w_t=T_t/(\lambda+1)$ and $w_{t+j}=T_{a_j}/\lambda$. Summing the first $t$ equations gives
$$
 \lambda(\lambda-t+1)=\sum_j a_j\,T_{a_j}/T_t
 \le e-\sum_j a_j d_j/(\lambda+1).
$$
Inserting $e$ and dropping $u\delta+u^2\ge0$ yields
$$
 s\ge\delta(\delta-1)/2+(r-1)u+\sum_j a_j d_j/(\lambda+1). \tag{7}
$$
Thus $\delta\le\sqrt{2r}+1\le0.00142r$, $t\ge0.99858r$ and $e\le(\delta+1)r$. The sum of the $a_j$ over $a_j\le t/2$ is at most $2s(\lambda+1)/t\le2.01r$. The sum of the $d_j$ over $a_j>t/2$ satisfies the same bound. Consequently the number of vertices in this latter group is at most $(e+2.01r)/t\le\delta+6$, using $\delta(\delta+1)\le2r+2\delta$.

## 4. The entries of the maximizing vector

Normalize $\|x\|_\alpha=1$, and set $S_i=\sum_{j\le i} x_j$ for $i\le t$, $S=S_t$, $y_j=x_{t+j}$. We will need
$$
 x_1/S\le 7/r,\qquad x_1/x_t<q . \tag{8}
$$
For the first inequality take $z_i=x_i^{\alpha/2}$, so $\|z\|_2=1$ and $z^t A_G z\ge r-1$ by the strengthened form of (3). The second largest eigenvalue is at most $\sqrt e$. In fact on the subspace where the sum on the clique is zero the clique quadratic form is nonpositive, and the off-diagonal rectangular block has Frobenius norm $\sqrt e$. Thus
$$
 \|z-w\|_2^2\le 2(1-\langle z,w\rangle^2)
 \le 2/(\lambda-\sqrt e)\le (1.45)^2/r .
$$
The eigenvector equations give $\lambda w_1\le\sqrt t+e w_1/\lambda$, hence $w_1\le1.01/\sqrt r$. The Euclidean norm of $w$ off the clique is at most $\sqrt e/\lambda\le0.04$. It follows that $z_1\le2.46/\sqrt r$ and $\sum_{i\le t}z_i^2\ge0.99$. Since $2/\alpha\le2$, we have $x_1/S\le z_1^2/\sum_{i\le t}z_i^2\le7/r$.

The stationary equations for $x$ give, with $R=x_1/x_t$,
$$
 (y_j/x_t)^\beta=S_{a_j}/(S-x_t),\qquad
 R^\beta=1+\frac{\sum_j y_j-(x_1-x_t)}{S-x_t}. \tag{9}
$$
In particular $y_j/x_t\le S_{a_j}/(S-x_t)\le a_j x_1/(S-x_t)$. This gives $\sum_{a_j\le t/2} y_j/x_t\le15$ by Section 3. Every other $y_j$ is at most $x_t$. Therefore
$$
 R\le 1+\sum_j y_j/x_t\le\delta+22,\qquad
 \log R\le(q-1)(\delta+21)/(t-1).
$$
For $\delta\le50$ and $q>72$ the first bound suffices. For $\delta\le50$ and $q\le72$ the second gives $R<2$. For $\delta>50$ use $(q-2)\delta\le 2t$ from (6). Then $\log R<3$, so $R<21$. If $q\le21$, the second bound with $\delta\le0.00142r$ again gives $R<2$. This proves (8).

## 5. Concentrating the attachments of two vertices

For fixed clique coordinates and a fixed sum of the $q/(q-1)$ powers of the other entries, the largest contribution of the edges outside the clique is proportional to $(\sum_j S_{a_j}^q)^{1/q}$ by Hölder. It is attained by (9). Thus a new list of attachment counts in $[0,t]$ with the same sum cannot give a strictly larger sum of $q$-th powers. This comparison allows a new clique of size $t+1$.

Suppose two of the counts are $a\ge b>0$. If $a+b\le t$, merging them into $(a+b,0)$ improves the sum, since
$$
 S_{a+b}^q-S_a^q
 \ge q S_a^{q-1} b x_t>S_b^q
$$
by $S_b\le b x_1$, $S_b\le S_a$ and (8). Hence at most one count is at most $t/2$, and $l\le2e/t+1\le 2\delta+8$.

For $a+b>t$ we claim $t-b\le l$. Write $c=a+b-t$, and extend $S_i$ by linear interpolation. For $0<v<t-a$,
$$
 \frac{S_{a+v}}{S_{c+v}}\ \ge\
 1+\frac{(t-b)x_t}{S-x_t}.
$$
Indeed $c+v<b\le t-1$ and every slope up to $t$ is at least $x_t$. If $t-b>l$, this ratio strictly exceeds $R^\beta$ by (9). Almost everywhere in the given interval,
$$
 \frac{d}{dv} S_{a+v}^q>\frac{d}{dv} S_{c+v}^q ,
$$
because the ratio of the slopes of $S$ is at least $1/R$ and $\beta(q-1)=1$. Integration contradicts optimality by replacing $(a,b)$ with $(t,c)$. In particular $d_j\le l$ for all $j$ whenever $l\ge2$.

## 6. Returning to $r+1$ vertices

Suppose $t+l\ge r+2$. Put $b=l-\delta\ge2$. We must have $\delta\ge1$, since for $t=r$ all the attachment counts sum to $s<r$ and two could be merged. We have
$$
 \sum_j d_j=bt-\delta(\delta-1)/2-s,\qquad
 \sum_j d_j\le l^2.
$$
Insert these into (7), using $a_j/(\lambda+1)\ge(t-l)/(r+1)$. This gives
$$
 bt+(r-1)u\le2s+\frac{\delta+1+l}{r+1}l^2 . \tag{10}
$$
For clarity the constants can be checked as follows. From $l\le 2\delta+8$ and $\delta\le\sqrt{2r}+1$ we have $l^2\le9r$. The right side of (10) is then at most $2r+27\delta+81<3t$, so $b=2$. Now $l=\delta+2$, $l^2\le2.02r$, and (10) implies
$$
 2(r-s)+(r-1)u\le 2\delta+2.02(2\delta+3)\le14\delta .
$$
In particular $u\le0.02$ and $q\le31$ by (6) and $\delta\ge1$.

The uniform vector on the $r+1$ vertices of $C_{r,s}$ now beats (6). In detail the ratio to the $r$-clique value is at least
$$
 \frac{1+2s/[r(r-1)]}{(1+1/r)^{2-2/q}}
 \ >\ 1+\frac{2u}{q(r-1)} .
$$
For the strict inequality the numerator is at least $1+1.98/r$, since $s\ge r-7\delta$ and $\delta\le0.00142r$. The denominator is at most $1+(2-2/q)/r+1/r^2$ by Taylor's formula. Multiplying this bound by $1+2u/[q(r-1)]$ gives at most $1+(2-1.95/q)/r+1/r^2<1+1.98/r$. This contradiction proves $t+l\le r+1$. Section 2 finishes the proof of (1).
