# Two exact arithmetic screens from the banded determinant

Use the [banded determinant of a binary integer](./well-conditioned-integer-determinant-presentation.md) without altering the construction. Thus for $N\ge2$,
$$
N-1=\sum_{i=0}^k t_i4^i,\quad 1\le t_i\le4,\qquad
M=BB^{\mathsf T}+ee^{\mathsf T},\quad Be_*=e,
$$
where $e$ is the first standard basis vector and $e_*=B^{-1}e$ has $t_i$ copies of $2^i$ at level $i$. There is one primary and $t_i-1$ duplicates at each level; the primary recurrence doubles, and each duplicate equals its primary. Write $\chi_N(Z)=\det(ZI-M)$.

**First screen: exact constant-term blocks.** Compute the monic rational irreducible factors of $\chi_N$, written integrally by Gauss's lemma. The product of the absolute constant terms, with multiplicity, is $N$. In particular, for squarefree $N$ the nonunit constant terms are pairwise coprime, and if there are at least two, they give an exact proper decomposition of $N$. All operations are deterministic polynomial bit time: matrix dimension is $O(\log N)$, the spectral bound gives polynomial bit heights for the characteristic coefficients, and [rational polynomial factorization is polynomial time](https://doi.org/10.1007/BF01457454).

**Second screen: a derivative computed by a single reverse scan.** Define integers
$$
U_{k+1}=0,\qquad U_i=t_i2^i+2U_{i+1}\quad(i=k,k-1,\ldots,0),
\qquad
K(N)=\sum_{i=0}^k\bigl(U_i^2+(t_i-1)4^i\bigr).
$$
Then
$$
\gcd\bigl(N,\chi_N'(0)\bigr)=\gcd\bigl(N,K(N)\bigr).
$$
Thus the derivative criterion does not require computing the characteristic polynomial or its factors. The reverse scan involves $O(\log N)$ operations on integers of $O(\log N)$ bits: explicitly, $U_i=2^{-i}\sum_{j\ge i} t_j4^j$.

To prove the equality put $v=B^{-\mathsf T}e_*$. Since $M=B(I+e_*e_*^{\mathsf T})B^{\mathsf T}$ and $1+\|e_*\|_2^2=N$, the rank-one inverse formula gives
$$
\operatorname{adj}(M)=N B^{-\mathsf T}B^{-1}-vv^{\mathsf T}.
$$
The transpose triangular equations have $v=2^i$ in duplicate positions and $v=U_i$ in primary positions. Hence $\|v\|_2^2=K(N)$. Differentiating the determinant at zero gives $\chi_N'(0)=(-1)^{\dim(M)-1}\operatorname{tr}(\operatorname{adj}(M))$. Taking a gcd with $N$ proves the formula.

For squarefree $N$ and each $p\mid N$, the matrix over $\mathbb F_p$ has nullity exactly one, by its cyclic integral cokernel. Its characteristic polynomial has a multiple root at zero iff $p\mid K(N)$: zero is a root already, and the linear coefficient is the derivative. The derivative therefore tests algebraic multiplicity, not merely the nullity or the Smith factors. Those geometric nullities alone are identical at every prime of a squarefree $N$.

## A boundary observation about the real spectrum

Every eigenvalue other than $1$ is simple. For an eigenvector $a$ put $w=B^{\mathsf T}a$, and suppose that the last primary coordinate $w_k$ is zero. If the eigenvalue is $\lambda\ne1$, the duplicate equations are $(1-\lambda)a_{i,j}=w_i$. They give zero duplicates at the last level, and the definition of $w_k$ then gives $a_k=0$. The last noninitial primary equation, $w_k-2w_{k-1}=\lambda a_k$, gives $w_{k-1}=0$. Induct backwards, using $w_i=a_i-2a_{i+1}-\sum_j a_{i,j}$ at earlier levels. At the initial level no further step is needed. Thus $a=0$. The scalar boundary functional $a\mapsto w_k$ is injective on each eigenspace for $\lambda\ne1$, which proves the claim by real symmetry.

## Scope and exact checks

These are two sufficient tests, not a coverage theorem. Small exact integer controls give all three possibilities:

- $N=221$: the nonunit characteristic constant term is a single block of size $221$, but the derivative gcd is $13$.
- $N=323$: the nonunit characteristic constants are $17,19$, but the derivative gcd is $1$.
- $N=35$: the nonunit characteristic constant term is a single block of size $35$, and the derivative gcd is $1$.

As checks on scale, exactly 3 of 32 distinct odd prime pairs with both primes below $50$, ratio at most $2$, and product at most $1500$ were separated by the characteristic constant-term screen. With primes below $65$ and product at most $2200$, the same ratio bound gave 3 nontrivial derivative gcds among 45 pairs. These finite counts are only sanity checks and imply no asymptotic rate. Positive separation on some inputs is different from a proof that either test, or their union, works on general input. There is no implementation for a deployed system and no general integer factorization conclusion.
