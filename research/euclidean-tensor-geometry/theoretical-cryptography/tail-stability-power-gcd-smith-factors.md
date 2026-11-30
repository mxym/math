# A sharp tail-stability threshold for local Smith factors of power GCD matrices

Let $a\ge1$, let $p$ be a prime, and let $e\ge1$. Write
$R=\mathbb Z/p^e\mathbb Z$. For $I\subseteq[1,N]$, use
$$
G_a(I)=(\gcd(i,j)^a)_{i,j\in I}.
$$
We view this integer matrix over $R$. Its **nonzero local Smith
factors** are $p^\sigma$ with $0\le\sigma<e$, including unit
factors; zero factors are omitted so the lists for different
matrix sizes can be compared. Define the image length
$\ell_e(M)=\log_p|\operatorname{im}(M:R^{\#\mathrm{cols}}\to
 R^{\#\mathrm{rows}})|$.

Let
$$
J_a(d)=d^a\prod_{q\mid d}(1-q^{-a}),\qquad
m=m(a,p,e)=\min\{d\ge2:\ d\text{ is squarefree and }p^e\mid J_a(d)\},
$$
where the product is over primes. Such an $m$ exists: a prime
$q\equiv1\pmod{p^e}$ suffices, by Dirichlet's theorem.
It need not be the smallest such prime.

**Theorem.** For $1\le L\le N$, if $(L-1)m\le N$, then
$G_a([L,N])$ and $G_a([1,N])$ have the same nonzero local
Smith factors. In particular for a fixed $0<\lambda\le1/m$,
the tail $[\lceil\lambda N\rceil,N]$ preserves these factors
for every $N$.

Conversely, suppose $(p-1)\nmid a$. For every fixed
$1/m<\lambda\le1$, the same tail loses image length for
all sufficiently large $N$. More quantitatively, with
$I_N=[\lceil\lambda N\rceil,N]$ and
$\kappa=1-\gcd(a,p-1)/(p-1)>0$,
$$
\liminf_{N\to\infty}\frac{\log N}{N}
    \bigl(\ell_e(G_a([1,N]))-\ell_e(G_a(I_N))\bigr)
    \ \ge\ \kappa(\lambda-1/m). \tag{1}
$$
Thus under that hypothesis the retained-tail cutoff
$\lambda=1/m$ is sharp. The preservation implication has no
restriction on $a$ modulo $p-1$; the sharpness implication does.

## 1. A local linear-algebra criterion

Put
$$
\mathcal D=\{d\in[1,N]:v_p(J_a(d))<e\},\qquad
Z_I=(\mathbf 1_{d\mid i})_{i\in I,\ d\in\mathcal D},\qquad
D=\operatorname{diag}_{d\in\mathcal D}(J_a(d)).
$$
The usual identity $\sum_{d\mid t}J_a(d)=t^a$ follows from
multiplicativity and telescoping on prime powers. In particular
the standard divisibility-incidence factorization, restricted
to nonzero diagonal entries over $R$, reads
$$
G_a(I)=Z_I D Z_I^{\mathsf T}\quad\text{over }R. \tag{2}
$$
For the full set $I=[1,N]$, the rows numbered by $\mathcal D$
form a lower triangular square submatrix of $Z_I$ with
diagonal $1$, when the indices are listed increasingly. This
is the familiar full-set diagonalization behind Smith's
determinant and does not use the new tail argument.

For arbitrary $I$, equality of its nonzero local Smith factors
with those of the full set is equivalent to the columns of
$Z_I\bmod p$ being independent. In one direction, full column
rank supplies a square minor invertible over $R$. Indeed a
minor nonzero modulo $p$ has unit determinant over $R$. Row
operations transform $Z_I$ to $\binom{\mathrm{Id}}{0}$, and
applying the transpose column operations in (2) produces
$D\oplus0$. This is precisely the form obtained for the full
set.

For the other direction, let $k=\dim_{\mathbb F_p}\ker(Z_I\bmod p)$.
Each vector of that kernel lifts, by multiplication by
$p^{e-1}$, to a distinct vector killed by $Z_I$ in
$(p^{e-1}R)^{\mathcal D}$. The lift does not depend on the
choice of representatives, and is injective since
$p^{e-1}\bar x\neq0$ in $R$ if $\bar x\neq0$ in $\mathbb F_p$.
All such vectors belong to $\operatorname{im}D$, because
each diagonal entry of $D$ has valuation less than $e$.
Consequently
$$
|\operatorname{im}(Z_I D Z_I^{\mathsf T})|
   \le|\operatorname{im}(Z_I D)|
   \le p^{-k}|\operatorname{im}D|. \tag{3}
$$
The full set has image size $|\operatorname{im}D|$. Hence any
rank defect $k>0$ makes the image length smaller, and in fact
the length loss is at least $k$. This proves the criterion.
It concerns the local modular factors, not the untruncated
integer determinant.

## 2. Tail preservation by a squarefree relation

The function $J_a$ has the divisibility property
$J_a(d)\mid J_a(t)$ if $d\mid t$: its prime-power factor
is $J_a(q^b)=q^{a(b-1)}(q^a-1)$ for $b\ge1$. Therefore
no $d\in\mathcal D$ is divisible by the excluded number
$m$. More generally, $\mathcal D$ is closed under taking
positive divisors.

Denote the divisibility row at $x$ by
$z_x=(\mathbf 1_{d\mid x})_{d\in\mathcal D}$. Whenever $xm\le N$,
we have the integer row relation
$$
\sum_{v\mid m}\mu(m/v)\,z_{xv}=0. \tag{4}
$$
To check the coefficient at a column $d$, put
$u=d/\gcd(d,x)$. The condition $d\mid xv$ is exactly
$u\mid v$. The sum of $\mu(m/v)$ over $v\mid m$ with $u\mid v$
is $1$ if $u=m$ and $0$ otherwise. But $u=m$ would imply
$m\mid d$, which is impossible for $d\in\mathcal D$.
This proves (4) with no assumption that $x$ and $m$ are coprime.

The coefficient of $z_x$ in (4) is $\mu(m)=\pm1$ because
$m$ is squarefree. Thus $z_x$ lies in the integer span of
rows $z_{xv}$ with $xv>x$. Under $(L-1)m\le N$ this applies
to every $x<L$. By descending induction, the rows with
indices in $[L,N]$ span all rows in $[1,N]$. This proves
full column rank modulo $p$, hence factor preservation.
For $L=\lceil\lambda N\rceil$, the required inequality
follows from $L-1<\lambda N$ if $\lambda\le1/m$.

## 3. Loss beyond the threshold

There is a finite sufficient witness for loss. Suppose there
is a prime $r$ with
$$
\max(\sqrt N,N/m)<r<L,\qquad r\ne p,\qquad r^a\not\equiv1\pmod p.
\tag{5}
$$
Then $J_a(r)=r^a-1$ is a unit modulo $p$. For each squarefree
$u\le\lfloor N/r\rfloor<m$, the minimality of $m$ gives
$p^e\nmid J_a(u)$. Also $\gcd(r,u)=1$ because $r>\sqrt N$.
Thus $ru\in\mathcal D$ for all these $u$. Assign coefficient
$\mu(u)$ to the column $ru$, and zero to all other columns.
These are well-defined coefficients in $\mathbb F_p$; the
coefficient at $r$ is $1$. At row $x$ their pairing with $z_x$
is
$$
\begin{cases}
0,&r\nmid x,\\
\sum_{u\mid x/r}\mu(u),&r\mid x.
\end{cases}
$$
This is nonzero only at $x=r$, absent from the tail by (5).
It therefore provides a nonzero kernel vector. For distinct
primes $r>\sqrt N$ the column supports are disjoint: an
index at most $N$ cannot be divisible by both. All these
vectors are independent, so (3) bounds the image-length loss
below by the number of primes satisfying (5).

Now suppose $(p-1)\nmid a$. The unit group of $\mathbb F_p$
is cyclic, so $\gcd(a,p-1)$ of its $p-1$ classes solve
$x^a=1$. For fixed $\lambda>1/m$, the primes in the other
classes in $(N/m,\lambda N)$ satisfy (5) for all sufficiently
large $N$, with $L=\lceil\lambda N\rceil$. Here $N/m>\sqrt N$
eventually and the excluded prime $p$ is fixed. The prime
number theorem for fixed arithmetic progressions
(see [Montgomery and Vaughan, §11.3](https://assets.cambridge.org/97805218/49036/frontmatter/9780521849036_frontmatter.pdf))
counts them as
$$
\bigl(\kappa(\lambda-1/m)+o(1)\bigr)\frac{N}{\log N}.
$$
This proves (1) and eventual strict loss. The use of primes
is in fixed residue classes and proportional intervals;
there is no uniform estimate when $a,p,e,\lambda$ vary.

## 4. Examples and the role of the hypothesis

1. **A composite threshold smaller than any single prime.**
   Take $(a,p,e)=(3,3,4)$. If a prime $q$ is $1$ modulo $3$,
   then $v_3(q^3-1)=v_3(q-1)+1$, by multiplying by
   $q^2+q+1$ (which has valuation $1$ for $q\equiv1\pmod3$).
   Other primes have valuation $0$. The two smallest contributing
   primes are $7$ and $13$, each of valuation $2$, so $91=7\cdot13$
   is excluded. No smaller squarefree integer includes both,
   and no single prime below $91$ is $1$ modulo $27$
   (the only candidates $28,55,82$ are composite).
   Thus $m=91$, whereas the smallest prime contributing four
   by itself is $109$. The sharp tail cutoff is $1/91$.

2. **Why the sharpness restriction cannot just be deleted.**
   Take $a=e=1$ and $p=2$. Then $m=3$, but
   $\mathcal D=\{1,2\}$ for $N\ge2$: $\varphi(n)$ is even for
   $n>2$, by pairing each unit with its negative.
   The two columns over $\mathbb F_2$ are the constant column
   and the indicator of an even row. Any interval containing
   an even and an odd row has both columns independent.
   In particular every fixed $\lambda<1$ preserves the
   nonzero factors for all sufficiently large $N$. The
   preservation bound $1/3$ is still valid but not sharp.

## Scope, precedents, and checks

[Smith (1875–76)](https://doi.org/10.1112/plms/s1-7.1.208)
established the full-set determinant formula. The factor-closed
Smith-form calculation for ordinary GCD matrices is
[Ilmonen and Haukkanen, Theorem 4.2](https://doi.org/10.1080/03081081003709819).
[Hong, Hu and Lin, *On a certain arithmetical determinant*](https://cfc.nankai.edu.cn/_upload/article/files/df/40/efc64af04e259f995bd362023756/85b2446b-2626-4de4-9877-149af7c87701.pdf)
give the determinant after deleting $1$.
[Lin and Hong, Theorems 1.1 and 1.3](https://doi.org/10.1017/S0004972717000788)
treat deletion of a single general index.
[Korkee and Haukkanen](https://www.pphmj.com/abstract/1717.htm)
study determinants and inverses for reduced meet-matrix sets.
These are the relevant precedents for the incidence and
deletion setting. The result above instead asks exactly how
much of a whole initial interval can be dropped without
altering any nonzero Smith factors at a fixed prime-power
modulus, and gives the sharp proportional threshold under
the stated hypothesis. It makes no claim about arbitrary
unfactored moduli or finding decompositions.

As finite checks independent of the proofs, local Smith
factors were computed directly from the reduced matrices and
compared with the incidence rank for 3,216 tuples of
parameters ($a=1,\ldots,4$, $p=2,3,5,7$, $e=1,2,3$,
$N=6,12,21,28$, and all possible $L$). In this range the
preservation criterion was tested in 586 cases and the
finite prime-witness obstruction in 993. The two distinct
minima $91$ and $109$ in the composite-threshold example
were also checked exactly.
