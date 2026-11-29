# An integer as a uniformly conditioned banded determinant

**Theorem.** Given a positive binary integer $N$, one can construct in deterministic polynomial bit time a symmetric positive-definite integer matrix $M$ of order $O(1+\log N)$, bandwidth at most $4$, with
$$
\det M=N,\qquad
\operatorname{coker}_{\mathbb Z} M\simeq\mathbb Z/N\mathbb Z,\qquad
\operatorname{spec}(M)\subseteq[1/9,19].
$$
In particular the entries and condition number are bounded by absolute constants. No factorization of $N$ is used.

Put $S=N-1$. For $N=1$ use $M=(1)$. Otherwise take the largest $k\geq0$ for which $A_k=\sum_{i=0}^k4^i\leq S$. Since $S-A_k<4^{k+1}$, its base-$4$ digits give
$$
S=\sum_{i=0}^k t_i4^i,\qquad 1\leq t_i\leq4.
$$
Use $t_i$ coordinates at level $i$: a primary coordinate $x_i$ followed by $t_i-1$ duplicate coordinates $x_{i,j}$. Let $B$ be the coefficient matrix of the equations
$$
x_0=1,\qquad x_i-2x_{i-1}=0\quad(1\leq i\leq k),\qquad
x_{i,j}-x_i=0,
$$
with rows ordered to correspond to their leftmost designated coordinates. Let $e$ denote the first standard basis vector. Thus $B$ is unit lower triangular and $y=B^{-1}e$ has $t_i$ copies of $2^i$ at level $i$. Define
$$
M=BB^{\mathsf T}+ee^{\mathsf T}
  =B(I+yy^{\mathsf T})B^{\mathsf T}.
$$
This is integer and positive definite. The determinant lemma and $\det B=1$ give $\det M=1+\|y\|_2^2=N$. The cokernel of $I+yy^{\mathsf T}$ is cyclic: each standard basis vector is congruent to $-y_j y$ modulo its corresponding column. Its order is its determinant. Equivalently the map $z\mapsto y^{\mathsf T}z\bmod N$ is surjective since $y_0=1$ and has kernel the image of $I+yy^{\mathsf T}$. The unimodular matrices $B,B^{\mathsf T}$ preserve the cokernel up to isomorphism.

Each row of $B$ is supported in its own coordinate and at most one earlier coordinate within distance $4$. Thus the bandwidth of $BB^{\mathsf T}$ is also at most $4$: rows farther apart cannot share a nonzero column. The maximum absolute row sum of $B$ is at most $3$, and its maximum absolute column sum is at most $6$ (a primary column can feed the next primary and at most three duplicates). It follows that $\|M\|_{\infty}\leq3\cdot6+1=19$, bounding the largest eigenvalue.

For the lower bound, write an arbitrary real vector $v$ in the same primary/duplicate coordinates, and put $w=B^{\mathsf T}v$. On each duplicate $w_{i,j}=v_{i,j}$. On primary positions put $\widetilde w_i=w_i+\sum_jw_{i,j}$, so that $\widetilde w_i=v_i-2v_{i+1}$, with $v_{k+1}=0$. Since each group has size at most $4$,
$$
\|\widetilde w\|_2\leq2\|w\|_2.
$$
The recurrence $v_{i+1}=(v_i-\widetilde w_i)/2$ gives
$$
\|(v_i)_{i=0}^k\|_2
 \leq \sqrt{4/3}\,|v_0|+\|\widetilde w\|_2 .
$$
Indeed the part propagated from $v_0$ has squared weight sum at most $4/3$, and the remaining convolution has weights $2^{-1},2^{-2},\ldots$ with sum $1$. Adding the duplicate norm and using $(a+b)^2\leq2a^2+2b^2$ gives
$$
\|v\|_2^2\leq(8/3)|v_0|^2+9\|w\|_2^2
          \leq9\,v^{\mathsf T} M v.
$$
This proves the claimed uniform spectral bounds. The base-$4$ calculation and matrix construction use binary integers of polynomial length; the dimension is at most $4(k+1)=O(1+\log N)$.

## Scope

Broad determinantal representations of short arithmetic expressions are classical; see [Grenet, Kaltofen, Koiran and Portier](https://doi.org/10.4230/LIPIcs.STACS.2011.543). The point here is the simultaneous integral, bandwidth, positive-definiteness, spectral and cyclic-cokernel guarantees for a scalar input, not a priority claim about general determinantal representations. Exact integer checks verified the determinants for $1\leq N\leq1024$ and all 2,140 leading principal minors of $9M-I$ for $1\leq N\leq256$.

This does **not** factor $N$. It shows that the general arithmetic issue remains present even for factoring the positive determinants of a uniformly conditioned, fixed-bandwidth family. Finding their Smith invariants yields only $1,\ldots,1,N$, and the construction itself supplies no new information separating the primes.
