# A three-site prime tensor for the full target, with exact values at every scale

Take $N$ even and $m\ge2$. Write $V(x)=1$ for a prime $2\le x\le N-2$ and $V(x)=0$ otherwise. Use the three sites $A=(0,0)$, $B=(1,0)$, $C=(2,0)$. At $A,B$ the labels run independently over $1,\ldots,m$. At $C$ use all integer pairs
$$
             (b,h),\qquad |b|\le(m+1)N,\qquad 1\le |h|\le N .
$$
Define the integral tensor
$$
        T_{i,j,(b,h)}=V(b+ih)V(N-b-jh).                              \tag{1}
$$
Its two tests always use genuine primes. All decompositions in the strong Goldbach question are included. In contrast with the smaller grid of [Proposition 109](PrimeIncidenceRank.md), the placements are fixed and the following result is independent of the scale.

**Theorem 112.** For every even $N\ge6$ when $m=2$, and for all sufficiently large even $N$ uniformly for $2\le m\le N^\alpha$ at any fixed $0<\alpha<5/31$, let $\Pi$ be any geometric or local tensor functional in the [simultaneous comparison](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L122-L304). At **every** prime, at **every** scale and for the geometric value,
$$
        \Pi(T)=
        \begin{cases}
          3\log m,& N\text{ is a sum of two primes},\\
          2\log m+\log(m-1),& N\text{ is not a sum of two primes}.
        \end{cases}                                                 \tag{2}
$$
The matrix with rows $(i,j)$ and columns $(b,h)$ has rank $m^2$ in the first case and $m(m-1)$ in the second, over **every field**. The two assertions use the same integral restrictions. The only number theory input for growing $m$ is an upper bound for the least prime in a reduced class. The case $m=2$ is elementary.

Thus $(\Pi(T)-2\log m-\log(m-1))/\log(m/(m-1))$ is exactly a zero-one test for representation. It is different from the score $S$ for composite graph labels in [Theorem 6](PrimeTensor.md). Its exact separation comes with **zero adelic loss in both cases**. The global height inequality cannot distinguish the two outcomes by a positive lower bound on that loss for (1).

## 1. Integral extraction of the nonzero rows

Call a label $x_i=b+ih$ active for the first test if $V(x_i)=1$, and active for the second if $V(N-x_i)=1$. For fixed $(b,h)$ the column of (1) is the indicator of the Cartesian product of the two active sets.

If $N=p+q$ in primes, the column $h=N$, $b=p-iN$ has just the diagonal entry $(i,i)$, because every other $x_j$ is outside $[2,N-2]$. If $N$ has no representation, all diagonal rows vanish.

We will use the following elementary condition for the off-diagonal rows. For every $1\le d<m$ suppose there are primes $p_d,q_d$ with
$$
       p_d+q_d\equiv N\bmod d,\qquad
       D_d=(N-p_d-q_d)/d>\max(p_d-2,q_d-2),\qquad
                         V(N-p_d)=0.                                \tag{3}
$$
Here $D_d>0$. For $m=2$ use $p_1=q_1=2$, since $N-2$ is even and greater than two. For growing $m$ we prove (3) in Section 2.

For $(i,j)$ with $d=|j-i|\ge1$ take
$$
             h=\operatorname{sgn}(j-i)D_d,\qquad b=p_d-ih.
$$
Then $x_i=p_d$, $x_j=N-q_d$, and the $(i,j)$ entry is one. All indices strictly outside the segment between $i$ and $j$ give values outside $[2,N-2]$ by (3). Among ordered pairs in that segment only $(i,j)$ and $(j,i)$ have difference of absolute value $d$, and $(j,i)$ has entry zero because $V(N-p_d)=0$. Every other possible one has strictly smaller absolute difference. All chosen columns are in the stated ranges.

Order the nonzero rows by nondecreasing absolute difference, starting with any available diagonals. Take the indicated column for each row in that order. This gives a triangular minor with diagonal ones. In particular the columns are distinct and the determinant is 1.

Let $E$ be all ordered pairs in the represented case and all off-diagonal ordered pairs otherwise. Define
$$
                U_E=\sum_{(i,j)\in E} e_i\otimes e_j\otimes g_{ij}
$$
with a distinct basis element $g_{ij}$ at $C$ for each edge. The third-site map sending $g_{ij}$ to the corresponding row of (1) produces $T$. Projecting onto the triangular minor and inverting it at the third site produces $U_E$ from $T$. Both maps have **integer** entries, so $\Pi(T)=\Pi(U_E)$, even at primes dividing numbers in the grid.

## 2. Growing the number of labels

Use [Xylouris's bound with exponent $5.2$](https://arxiv.org/abs/0906.2749) for the least prime in a reduced class. For each $d<m$ choose two reduced classes $u,v$ modulo $d$ with $u+v=N\bmod d$. At 2 take $u$ odd. At every odd prime of $d$ avoid $0$ and $N$ when choosing $u$, then take $v=N-u$. This also works at prime powers. For $d=1$ the congruence is empty.

Take an odd prime $\ell\ll\log N$ missing $Nd$. Such a prime exists by the prime number theorem, since the product of the primes through $4\log N$ exceeds $2Nd$ for large $N$. Take the least primes
$$
    p_d\equiv u\bmod d,\quad p_d\equiv N\bmod\ell,\qquad
    q_d\equiv v\bmod d,\quad q_d\equiv 1\bmod\ell .
$$
Both combined classes modulo $d\ell$ are reduced. Uniformly,
$$
             p_d,q_d\ll(m\log N)^{26/5}=o(N/m)
$$
because $(31/5)\alpha<1$. Thus $N-p_d$ is a multiple of $\ell$ greater than $\ell$, and $D_d$ in (3) is larger than both primes. This proves the required condition. The use of positive and negative steps means that only primes near the small end are needed for either orientation.

## 3. Two restrictions using wires

The wire of dimension $u$ between sites distance $d$ apart has value $d\log u$ by the direct-sum rule. Values add under tensor product. All maps below are integral.

For the full support $U_E$ is the product of the $A,C$ and $B,C$ wires of dimension $m$. Thus its value is $3\log m$. For the off-diagonal support, use a wire of dimension $m$ on $A,B$ and a wire of dimension $m(m-1)$ on $B,C$. At $B$ send the basis element labelled by $(i,(i',j))$ to $\mathbf1_{i=i'} e_j$. This produces $U_E$, so
$$
                   \Pi(U_E)\le\log m+\log(m(m-1)).
$$

For the reverse inequality map the $m$ labels at $B$ to the following $m$ vectors in $\mathbb Z^{m-1}$,
$$
             v_1=e_1,\ldots,v_{m-1}=e_{m-1},\qquad
                       v_m=e_1+\cdots+e_{m-1}.
$$
Omitting any one vector leaves a unimodular basis, by expansion at the missing coordinate. For each $i$, let $V_i$ be the square matrix with columns $v_j$ for $j\ne i$ in increasing order. The third site knows $i$ as part of its label. On the block of basis elements $g_{ij}$ with this fixed $i$, apply $(V_i^{-1})^{\mathsf T}$ into a block indexed by $(i,k)$, $1\le k\le m-1$. The result is
$$
             \sum_{i=1}^m\sum_{k=1}^{m-1}e_i\otimes e_k\otimes g'_{ik},
$$
since $V_i V_i^{-1}=1$. Its value is $2\log m+\log(m-1)$ from the two wires meeting at $C$. This matches the upper bound, proving (2).

For either support $H(T)-P_{\lambda,p}(T)=0$ for every supported realization. Hence the simultaneous comparison on this tensor gives $0\le\lambda h_\infty(T)$ in both cases. The same remains true for tensor powers with the same placements. Obtaining a value strictly above $2\log m+\log(m-1)$ needs some further input.
