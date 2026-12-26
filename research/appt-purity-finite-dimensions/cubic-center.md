# The centered cubic comparison and the absolute PPT radius through exponent 3/2

**Yongxian Zhang** · AI-assisted research draft. No independent review, formal verification or priority claim. The [previous common-radius result](centered-schatten.md) uses the full block-positive cone. Here we solve the cubic optimization for pure partial transposes and give restrictions on any obstruction to the corresponding separability radius.

## 1. Result

On $\mathbb C^m\otimes\mathbb C^n$ with $2\le m\le n$, set $d_q(X)=\min_{a\in\mathbb R}\|X-aI\|_q$ for the Schatten norm. Write $1/p+1/q=1$.

**Theorem 1.** For $1<q\le3/2$, the largest $L$ such that **every** $I+X$ with $X\succeq0$ and $d_q(X)\le L$ is absolutely PPT equals
$$
                 L=\frac{2}{(1+3^{1-p})^{1/p}}. \tag{1}
$$
For $q=1$ take the limit $L=2$. At $q=3/2$ this gives $(36/5)^{1/3}$. Both Schmidt ranks two and three give equality at this endpoint when available. For $1<q<3/2$ only rank two gives equality in the dual optimization.

For general $m\ge3$ the AS guarantee at (1) for $4/3<q\le3/2$ remains open here. Section 5 gives necessary conditions for a detecting block-positive operator. In particular, neither marginal of such an operator can be proportional to a projection.

## 2. Capping the positive eigenvalues

Use $W=(\psi\psi^*)^\Gamma$ for a unit vector $\psi$ with squared Schmidt coefficients $h_i$, so $\sum_i h_i=1$. By [the pure-state test](https://arxiv.org/abs/quant-ph/0502170), all such $W$ in all global unitary orientations test APPT. Its negative magnitudes $\mu$ and positive entries $\xi$, allowing zeros, are
$$
       \mu=(\sqrt{h_i h_j})_{i<j},\qquad
       \xi=(h_i)_i\ \sqcup\ (\sqrt{h_i h_j})_{i<j}.
$$
Let $\nu=\sum\mu_i=\sum\xi_i-1$. For $\nu>0$ take $t$ such that $\sum_i(\xi_i-t)_+=1$ and put $b_i=\min(\xi_i,t)$. For $\nu=0$ use $t=0$. Then $\sum b_i=\nu$ and $b$ minimizes every convex power sum among $0\le b'_i\le\xi_i$ of this same sum. Indeed the supporting line inequality reduces the claim to $\sum_i b_i^{p-1}(b'_i-b_i)\ge0$ for $p>1$. Subtract $t^{p-1}$ from each coefficient, after which each product is nonnegative.

For any trace-one Hermitian $W$ the same construction, with $B$ diagonal on its positive subspace with entries $b_i$, gives
$$
 -\mathrm{Tr}(WX)\le\mathrm{Tr}[(W_--B)(X-aI)]
 \le F_p(W)^{1/p}\|X-aI\|_q,\qquad
 F_p(W)=\sum\mu_i^p+\sum b_i^p . \tag{2}
$$
The first inequality uses $X\succeq0$ and $\mathrm{Tr}(W_--B)=0$. For $p=\infty$ use the maximum entry of both lists. We will prove
$$
        \max_{\psi} F_p((\psi\psi^*)^\Gamma)
                      = 2^{-p}(1+3^{1-p})\qquad(3\le p<\infty). \tag{3}
$$

## 3. A choice of entries with the required sum

Put $R(x)=(1-x)/(1+x)$. Allocate a part of each edge magnitude $\sqrt{h_i h_j}$ to each endpoint. The positive entries retained in this construction are
$$
  b'_{ii}=h_i R(h_i),\qquad
  b'_{ij}=\sqrt{h_i h_j}-\frac{h_i h_j}{1+h_i}-\frac{h_i h_j}{1+h_j}
           \quad(i<j).
$$
These lie between zero and the corresponding entries of $\xi$ since $\sqrt{h_i h_j}\le1/2$. The contributions to endpoint $i$ sum to $h_i(1-h_i)/(1+h_i)$. Hence $\sum b'=\nu$ exactly.

For $x,y\ge0$, $x+y\le1$, set $v=\sqrt{xy}$, $u=(\sqrt x-\sqrt y)^2$. We claim
$$
 v\left[1+\left(1-\frac v{1+x}-\frac v{1+y}\right)^3\right]
 \le \frac{x(1+R(x)^3)+y(1+R(y)^3)}{2}. \tag{4}
$$
On multiplying the right side minus the left by $(1+x)^3(1+y)^3$ the result is
$$
\begin{aligned}
 u\big[&
 (v^4-3v^3+3v^2-2v+3)u^2\\
 &+v(3v^4-6v^3-3v^2+10v+12)u\\
 &+(1+v)(3v^5-9v^4+28v^2-7v+1)\big].
\end{aligned}
$$
All three parenthesized polynomials are positive for $0\le v\le1/2$. For the first two this follows by bounding the negative terms at $1/2$. For the last use $9v^4\le9v^2/4$ and the negative discriminant of $(103/4)v^2-7v+1$.

By minimality of $b$ we can use $b'$ for an upper bound. Multiply (4) by $xy$, sum over pairs and add all diagonal cubes. This yields
$$
 F_3(W)\le\sum_i\phi(h_i),\qquad
 \phi(x)=\frac{x^2(1-x)(1+x^2)}{(1+x)^2}. \tag{5}
$$
Here $\frac12 x^2(1-x)(1+R(x)^3)+x^3R(x)^3=\phi(x)$.

**The simplex maximum.** We show $\sum_i\phi(h_i)\le5/36$. First,
$$
 \frac{5x}{36}-\phi(x)
   =\frac{x(2x-1)(3x-1)(6x^2-x+5)}{36(1+x)^2}.
$$
Thus only entries strictly between $1/3$ and $1/2$ can contribute an excess. Also,
$$
 \phi'''(x)=-\frac{6(x^5+5x^4+10x^3+10x^2-9x+3)}{(1+x)^5}<0
 \quad (0\le x\le1),
$$
using $10x^2-9x+3>0$. At a maximum on a simplex, within the face spanned by its positive entries all first derivatives agree by transferring mass between entries. Strict concavity of $\phi'$ leaves at most two positive values. If there are two, the smaller has $\phi''>0$, hence occurs only once by the second derivative test between two identical entries.

Equal entries alone satisfy the bound by the factored identity. Otherwise let $x$ be the single smaller value and $r$ the multiplicity of the larger one $(1-x)/r$. For $r\ge3$ all entries are at most $1/3$. For $r=1$ the larger entry exceeds $1/2$ and the smaller is below $1/3$ since $\phi''(1/3)<0$ and $\phi''$ is decreasing. For $r=2$ use
$$
 \frac5{36}-2\phi((1-x)/2)-\phi(x)
 =\frac{x(3x-1)^2(3x^4-25x^3+46x^2-37x+33)}
 {36(3-x)^2(1+x)^2}\ge0 .
$$
Indeed $0\le x\le1/3$ here. This proves (5) with bound $5/36$. Equality requires two or three equal positive entries, and both choices give equality in the original capped comparison.

## 4. The cap and all higher powers

For pure partial transposes one has
$$
                  \sum_i(\xi_i-1/6)_+\le1,\qquad t\le1/6. \tag{6}
$$
Let $l$ count the $h_i>1/6$ and $s$ be the sum of the remaining $h_i$. Among the diagonal slots the left side receives $1-s-l/6$. For $l\ge3$ use $(z-1/6)_+\le(3/2)z^2$ on the edges. Their contribution is at most
$$
         \tfrac34(1-\sum_i h_i^2)
         \le\tfrac34(1-(1-s)^2/l).
$$
The total is nonincreasing in $s$ and at $s=0$ is at most one since $(2l-3)(l-3)\ge0$. For $l=1,2$, the edges from the large entries to the small ones contribute at most $(3/2)s(1-s)$ and edges between small entries contribute nothing. For $l=2$ the single internal edge adds at most $(1-s)/2-1/6$. The total is then at most $1-3s^2/2$. For $l=1$ it is at most $5/6+s/2-3s^2/2<1$. The case $l=0$ is immediate.

In particular $I-X$ is APPT whenever $X\succeq0$ and $\|X\|+\mathrm{Tr}(X)/6\le1$, using the operator norm. Pair $X$ with $W$ by bounding its diagonal entries by $\|X\|$ on the excess in (6) and using $\mathrm{Tr}(X)/6$ on the rest. The coefficient $1/6$ cannot be reduced, by projection onto the three positive slots of the equal rank-two example.

Write $N_3=\sum_i\mu_i^3$. By $2\sqrt{h_i h_j}\le h_i+h_j$,
$$
          N_3\le\tfrac12\sum_i h_i^2(1-h_i)\le1/8 .
$$
For $p\ge3$ use $\mu_i\le1/2$ and (6) to get
$$
 \begin{aligned}
  2^p F_p(W)
  &\le 8N_3+8\cdot3^{3-p}(F_3(W)-N_3)\\
  &\le 1+3^{1-p}.
 \end{aligned}
$$
When $p>3$ equality needs $N_3=1/8$, which forces exactly two equal positive $h_i$. That choice attains (3) for all these $p$.

For sharpness of (1), take any attaining $W$, let $Z=W_- -B$ and set
$$
                  X=\frac{\mathrm{sign}(Z)|Z|^{p-1}+t^{p-1}I}{F_p(W)} .
$$
Then $X\succeq0$ and $X$ vanishes on all positive slots with $\xi_i>t$. It follows that $-\mathrm{Tr}(WX)=\mathrm{Tr}(ZX)=1$, and subtracting the displayed scalar gives $d_q(X)\le F_p(W)^{-1/p}$ with equality by (2). Scaling $X$ up breaks PPT. For $q=1$ use the negative projection of the rank-two example multiplied by two. Its trace norm distance to scalars is two, and (2) bounds the dual norm by $1/2$. This finishes Theorem 1. $\square$

## 5. What could still obstruct absolute separability?

**Theorem 2.** Let $W$ be trace-one block-positive and let $r$ be the smaller rank of its two marginals. Define $v=\sum\mu_i^2$, $z=\mathrm{Tr}(W^2)$ and
$$
   U=\frac{r-1}{2r},\qquad d=\min\{3,(r-1)/2\},\qquad C=\frac{d^3}{(1+d)^4}.
$$
For $r\ge3$, no such $W$ can detect entanglement anywhere in the balls (1) if
$$
 \mu_1\le \min\left\{\frac13,\frac{5/36-C(1-U)^2}{U}\right\}. \tag{7}
$$
Here $\mu_1$ is the largest negative magnitude or zero. In particular $\mu_1\le9/40$ suffices in every dimension, and $\mu_1\le1/3$ suffices when $r=3$. The conclusion holds without (7) if either marginal is proportional to a projection, or if $r\le2$.

**Proof.** Zero rows of a marginal can be removed by the [block trace norm inequality](en/triangular.md#1-local-marginals). A compression of an APPT operator to local subspaces is APPT on those subspaces, since each global unitary there extends by the identity and PPT is preserved by local compression. Thus $r\le2$ follows from [Johnston's two-row theorem](https://arxiv.org/abs/1309.2006) and the elementary one-row case.

We have $z\le1$, $\nu\le(r-1)/2$ and $v\le U$ by the [negative moment estimates](en/moments.md). For $\nu>0$, put $w=\sum_i b_i^2$, $A=z-v$, and let $j$ be the number of $\xi_i>t$. The excess above $t$ sums to one, and $w\ge jt^2$. Hence
$$
 A\ge w+2t+1/j\ge w+2t+t^2/w .
$$
So $t\le\sqrt{Aw}-w$ and $w\le t\nu$ implies $y=\sqrt{w/A}\le\nu/(1+\nu)$. Consequently
$$
 \sum_i b_i^3\le tw\le A^2 y^3(1-y)\le C A^2 ,
$$
by maximizing at $y=\min(3/4,(r-1)/(r+1))$ over the allowed upper interval. In particular
$$
                  F_3(W)\le\mu_1 v+C(z-v)^2 . \tag{8}
$$
This also holds for $\nu=0$. Replacing $z$ by one yields a convex quadratic in $v\in[0,U]$. The zero endpoint is at most $27/256<5/36$, and (7) deals with $U$. For a universal test use $C\le27/256$ and $0\le v\le1/2$. At $v=1/2$, $9/80+27/1024<5/36$. Direct substitution in (7) works for $\mu_1=1/3$ at $r=3$ and for $\mu_1=1/4$ at $r=4$.

We have $t\le A/4\le1/4$. Thus when (7) holds, for $u=p-3\ge0$,
$$
        2^p F_p(W)\le (2/3)^u\cdot10/9\le 1+3^{1-p}.
$$
For the last step use $2/3\le3^{-1/10}$ and weighted AM–GM with weights $9/10,1/10$ on $1,3^{-u}$. The maximum entry bound handles the limit. Now apply (2).

Finally suppose a marginal has rank $s$ and equals $I_s/s$ on its support. In the row Schmidt basis of a negative eigenvector all row traces then equal $1/s$, so the [row estimate](joint-bound.md) gives $\mu_1\le1/s\le1/r$. For completeness, write the vector as $\sum_i a_i e_i f_i$ in tensor notation with nonnegative coefficients. The phase average of the projector onto $(\sum_i a_i\zeta_i e_i)\otimes(\sum_j\bar\zeta_j f_j)$ adds to its projector the diagonal terms $a_i^2|e_i f_j\rangle\langle e_i f_j|$ for $i\ne j$, using independent uniform unit phases. The added pairing with $W$ is at most $\sum_i a_i^2/s=1/s$. This proves the assertion by (7) for ranks three and four and the universal test above for larger ranks. $\square$

The proof gives a restriction on possible witnesses in the new interval. A general witness need not have flat marginals. The equality of the two cones on all spectra does not follow.

The [exact arithmetic checker](cubic-center-check.py) checks the polynomial identities and the endpoint comparisons used here.
