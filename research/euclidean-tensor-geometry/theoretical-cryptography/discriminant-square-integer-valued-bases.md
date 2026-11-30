# Exact integer-valued bases for periodic discriminant-square rows

Let $N$ be any positive odd integer, $\mathcal P$ a finite list of distinct primes, and $a_p\ge1$ for $p\in\mathcal P$. The row at $p$ accepts $s$ if $s^2-4N$ is a square modulo $p^{2a_p}$, including zero as a square. Let $S\subset\mathbb Z$ be the intersection of the periodic rows on the whole integer line. This note calculates the entire degree filtration of the rational polynomials that take integer values on $S$. It uses no factorization of $N$. In particular coefficients can have denominators at primes outside the panel. The result is about polynomial arithmetic on the finite-row model, not an algorithm to choose an element of $S$ in the original large real window.

## 1. Filtration and the joint basis

Write $F_p(j)=v_p(j!)$, $A_p(j)=j+F_p(j)$, and let $E_p\subseteq\mathbb Z_p$ be the inverse image of the accepted residue set. For $p\notin\mathcal P$ put $E_p=\mathbb Z_p$. Let $e_p(j)$ be the valuation of the product of distances to the first $j$ points, at the next point in a greedy $p$-ordering of $E_p$. Such an ordering always exists: all sets here contain a ball, and the minimum valuation for a finite prefix is a finite nonnegative integer and is attained.

The precise joint answer is
$$
 D_j=j!\prod_{p\in\mathcal P}p^{\,e_p(j)-F_p(j)},\qquad
 \operatorname{Int}(S,\mathbb Z)_{\le d}
  =\bigoplus_{0\le j\le d}\mathbb Z\,G_j(X)/D_j
 \tag{1}
$$
for monic integer polynomials $G_j$ of degree $j$ which can be constructed by coefficient CRT. In particular the possible leading coefficients in exact degree $j$ are the nonzero elements of $D_j^{-1}\mathbb Z$. Formulas below give the $e_p$ directly.

To verify (1), $S$ is nonempty (it contains $N+1$). CRT shows it is dense in each $E_p$, and dense in $\mathbb Z_q$ for $q$ outside the panel. Rational polynomials are continuous locally, so being integer-valued on $S$ is equivalent to being $p$-integral on every $E_p$. If $x_i$ is a local greedy ordering, $p^{-e_p(j)}\prod_{i<j}(X-x_i)$ is locally integer-valued, and its value at $x_j$ is a $p$-adic unit. Successive evaluation at $x_0,\ldots,x_j$ gives a triangular Newton expansion with all coefficients in $\mathbb Z_p$ for every locally integer-valued polynomial of degree at most $j$. Thus its leading coefficient has valuation at least $-e_p(j)$; the bound is achieved by that local basis element. In particular the sequence is independent of choices. At each prime with $e_p(j)>0$, take $G_j$ congruent coefficientwise to that local monic product modulo $p^{e_p(j)}$; CRT gives integral $G_j$. The resulting $G_j/D_j$ takes integer values on $S$ and has the maximum possible leading denominator. Induction on degree proves (1). The covolume in ordinary coefficient coordinates is $\prod_{j=0}^dD_j^{-1}$.

All sequence indices below are zero-based; a merge sorts the multiset of entries of its component sequences, retaining every multiplicity. If two points in different branches have distance valuation $b$, count $bj$ common to every candidate at step $j$, then merge the residual sequences from the branches. Scaling a branch by $p^r$ adds $rj$ to its own index-$j$ cost. This follows directly from the greedy choice, so the recursion is exact. The sequences are nondecreasing: adding another point increases every remaining candidate cost, and the next minimum cannot decrease. A full residue ball modulo $p^r$ has sequence $rj+F_p(j)$; consecutive integers give the ordering for $\mathbb Z_p$ by integrality of $\binom{X}{j}$.

## 2. True squares and truncation

Let $f_{p,h}$ denote the ordering sequence of the square residues modulo $p^{2h}$ lifted to $\mathbb Z_p$, with $h=0$ meaning all of $\mathbb Z_p$. Let $f_{p,\infty}$ correspond to true $p$-adic squares. Then $f_{p,0}=F_p$ and
$$
 f_{p,\infty}(0)=0,\qquad f_{p,\infty}(j)=F_p(2j)-v_p(2)\quad(j\ge1).
 \tag{2}
$$
For (2) the ordering is $0^2,1^2,2^2,\ldots$. At degree $j\ge1$,
$$
 \frac{\prod_{i<j}(x^2-i^2)}{(2j)!/2}
       =\binom{x+j}{2j}+\binom{x+j-1}{2j}
$$
is an integer at every integer $x$, equals one at $x=j$, and extends by continuity to $\mathbb Z_p$. This is the classical squares factorial, not a new premise.

For odd $p$, set $m=(p-1)/2$. At each $h\ge1$ the kernel is the disjoint union of $m$ ordinary unit square balls (modulo $p$) and $p^2$ times the kernel at level $h-1$. Consequently
$$
 f_{p,h}=\operatorname{merge}\bigl(m\text{ copies of }A_p,\ (2j+f_{p,h-1}(j))_{j\ge0}\bigr).
 \tag{3}
$$
The first difference from (2) occurs at **exactly**
$$
 k_h=\frac{p+1}{2}\,p^h,\qquad
 f_{p,h}(k_h)=f_{p,\infty}(k_h)-1 .
 \tag{4}
$$
For $h=0$ this is the first $j$ with $2j\ge p$; here $j<p$ and $F_p(2j)=1$. Suppose the first index at depth $h$ is $k=k_h$. In the critical branch of (3), its new value at $k$ is $t=A_p(2k)-1$, while the old value is $t+1$. The ordinary branch has exactly $2k$ entries at most $t$, since $A_p$ is strictly increasing and $A_p(2k-1)\le t<A_p(2k)$. The old critical branch has exactly $k$ entries at most $t$: its entry at $k-1$ is at most $t-1$. Nothing in the merge changes below $t$, and the first newly added $t$ replaces $t+1$ at index $m(2k)+k=pk$. Later changes cannot reach below $t$, by monotonicity. This proves (4).

For $p=2$ the recurrence is the merge of the even branch $2j+f_{2,h-1}(j)$ and the odd branch $c_hj+F_2(j)$, with $c_1=2$ and $c_h=3$ for $h\ge2$. Indeed odd squares are the single coset $1$ modulo $4$ at depth one, and $1$ modulo $8$ thereafter. The first difference indices are $k_0=2$, and $k_h=3\cdot2^{h-1}$ for $h\ge1$, with the same one-unit difference. At depth one the two sequences coincide with $2j+F_2(j)$, giving the first difference at $3$. For $h\ge1$, put $k=k_h$ and use $f_{2,\infty}(k)=k+F_2(k)-1$. The changed branch value is $t=3k+F_2(k)-2$. The odd branch has exactly $k$ entries at most $t$, because its values at $k-1$ and $k$ straddle $t$, and the old even branch has exactly $k$. The new $t$ precedes its old $t+1$ at merge index $2k$. This proves all cases.

## 3. The actual discriminant rows, including the finite panel

For odd $p\nmid N$ with $N$ nonsquare modulo $p$, the row is exactly $m=(p-1)/2$ full balls modulo $p$. This counts the two-element orbits of $u\mapsto N/u$ on the nonzero residues: $u+N/u$ gives the same output exactly in an orbit. Equivalently these are the residues with nonzero square discriminant, whose lifts are unrestricted by Hensel. The ordering sequence is $e_p(i)=A_p(\lfloor i/m\rfloor)$ at every depth.

For odd $p\nmid N$ and $N=c^2$ in $\mathbb Z_p^\times$, the same orbit count leaves $m-1$ ordinary balls and two exceptional balls at the fixed points, with centers $s=\pm2c$. In either exceptional ball $s^2-4N=(s-2c)(s+2c)$; the second factor near $2c$ has fixed unit square class, and similarly with the signs reversed at the other center. A point with distance valuation one from its center is rejected if $a_p\ge1$. The accepted exceptional residues thus form, after translation and a unit scaling, $p^2$ times the truncated square kernel at depth $a_p-1$. Therefore
$$
 e_p=\operatorname{merge}\bigl((m-1)\text{ copies of }A_p,\ 
                  2\text{ copies of }(2j+f_{p,a_p-1}(j))_{j\ge0}\bigr).
 \tag{5}
$$
In the true-square version the two exceptional entries are $A_p(2j)$. Write $i=2mq+r$ with $0\le r<2m$. The exact true-square sequence is
$$
 e_{p,\infty}(i)=A_p\bigl(2q+\mathbf1_{\{r\ge m+1\}}\bigr).
 \tag{6}
$$
(This includes $m=1$, when there are no ordinary branches.) The original finite row first differs from (6) at index $(p^2-1)p^{a_p-1}/2$, and its value there is one less. This is the same calculation as (4) with $k=k_{a_p-1}$, now with $m-1$ ordinary branches contributing $2k$ entries each and two critical branches contributing $k$ each. The old value is $A_p(2k)$ at that index, by (6).

If odd $p$ divides $N$, every unit $s$ is accepted. When $v_p(N)=1$ no nonunit is accepted, giving $p-1$ copies of $A_p$. When $p^2\mid N$, the nonunit branch is $p$ times the row for $N/p^2$ at depth $a_p-1$, with its sequence shifted by $j$. At depth zero accept all. This finishes all odd rows without computing the global factorization of $N$.

At $p=2$ for odd $N$, depth one accepts all $s$, and depth two accepts one residue ball modulo $4$, corresponding respectively to $F_2(i)$ and $2i+F_2(i)$. For $a=a_2\ge3$ the sequence is:
$$
\begin{array}{c|c}
\text{condition}&e_2(i),\quad j=\lfloor i/2\rfloor\\\hline
N\equiv3\pmod4 & 3i+F_2(i)\\
N\equiv5\pmod8 & 2i+cj+F_2(j),\quad c=2\ (a=3),\ c=3\ (a\ge4)\\
N\equiv1\pmod8 & 2i+2j+f_{2,a-3}(j).
\end{array}
$$
To check the table, odd $s$ yields discriminant $5$ modulo $8$, so take $s=2u$ and work with $u^2-N$ modulo $2^{2a-2}$. For $N\equiv3$ modulo $4$, $u$ must be even and the odd discriminant must be one modulo $8$: exactly one class of $s$ modulo $8$ qualifies. When $N\equiv5$ modulo $8$, $u$ must be odd. Then $v_2(u^2-N)=2$ and the necessary unit condition is equivalent to $u^2\equiv N+4$ modulo $16$ if $a=3$, modulo $32$ thereafter. This gives two classes of $s$ modulo $16$ or $32$, respectively, with cross valuation $2$. Finally for $N\equiv1$ modulo $8$, put $N=c^2$ with odd $c\in\mathbb Z_2$. In the branch $u\equiv c$ modulo $4$, $u=c+4x$ gives $u^2-N=8x(c+2x)$, so $x$ must be even. Write $u=c+8y$ to get $u^2-N=16y(c+4y)$. The map $y\mapsto y(c+4y)$ is an onto isometry: differences have a unit multiplier, hence it permutes every finite quotient. Thus the branch has the same ordering sequence as a scaled square kernel. The other sign is identical, and their cross valuation in $s$ is $2$. For $a=2$ the test $u^2-N\bmod4$ selects exactly one parity of $u$, giving the stated depth-two ball.

## 4. Explicit complexity and size

For the original panel, $L$ is the bit length of $N$, $B=L^{32}$, and $a_p$ is the first power exponent with $p^{a_p}\ge B$. Hence each $p^{2a_p}\le B^4$. All these moduli and the index bound $d$ are charged: complexity is polynomial in $L$ and the **explicit output degree** $d$, not in $\log d$ alone. Formula (1) and the sorted merges give the exponent sequence without enumerating long windows or prime power rows. To construct the monic polynomials without relying on $p$-adic computations, one may enumerate every accepted residue $r\bmod Q$, $Q=p^{2a_p}$, by a finite square table. After choosing $j_r$ representatives in this class, use $r+Qj_r$ as its next candidate. Its valuation contribution within this class is $2a_pj_r+F_p(j_r)$; all cross terms depend only on class labels. The candidates hence give a correct greedy sequence, and the chosen integers have $O(\log Q+\log(d+1))$ bits. For the primes outside the panel there is no residue test: simply use consecutive integers for primes at most $d$. The list of relevant primes can be generated by sieving up to $\max(B,d)$. Multiplying the monic local products modulo the required prime powers and applying CRT yields an exact basis in deterministic bit-polynomial time in $(L,d)$; all integer powers, products and coefficients have polynomial bit length by (7) below. This construction does not enumerate the combined period.

For every $d\ge1$ and $\mathcal P\subseteq\{p:p\le B\}$ there is an absolute $C$ with
$$
 D_d^{1/d}\le C\,d\min(B,d+1)\quad(B\ge2).
 \tag{7}
$$
If the panel includes all odd primes at most $B$ and $N$ is coprime to them, a reverse estimate holds with an absolute positive constant. For the upper bound in an odd unit row, (6) and the analogous nonsquare formula give $e_p(d)\le \frac{2p}{(p-1)^2}d$. A finite relaxation cannot increase leading denominator; and an odd ramified row contains $p-1$ full unit balls, with a smaller upper bound. All odd rows have $e_p(d)=0$ for $p>2d+1$ (there are then at least $d+1$ distinct residues in every row). The dyadic formulas give $e_2(d)=O(d)$. Writing $X=\min(B,2d+1)$, since $F_p(d)\ge d/p-1$, the correction to $\log(d!)/d$ from (1) is at most
$$
 \sum_{3\le p\le X}
 \left(\frac{2p}{(p-1)^2}-\frac1p+\frac1d\right)\log p+O(1)
 =\log X+O(1)
$$
by $\sum_{p\le X}\log p/p=\log X+O(1)$ and $\sum_{p\le X}\log p=O(X)$. For the lower bound, the number of occupied residue classes modulo an odd $p\nmid N$ is at most $(p+1)/2$. The monic product of one linear factor for each occupied class is pointwise divisible by $p$ on the whole row. Its powers, multiplied by a monic power of $X$ to fill the degree, show $e_p(d)\ge\lfloor 2d/(p+1)\rfloor$. Use $F_p(d)\le d/(p-1)$, $e_p(d)\ge F_p(d)$, and sum over $p\le\min(B,d)$; again the correction is at least $\log\min(B,d)-O(1)$. Stirling's formula, with bounded degrees absorbed in constants, proves (7) and the reverse estimate. The upper and lower estimates permit degrees much larger than the cutoff; they are not just asymptotics at fixed degree.

In particular, for a nonconstant allowed polynomial of degree $d$ and a real interval of length $W>0$, the leading-coefficient extremal property of the monic Chebyshev polynomial gives
$$
 \sup_I|P|\ \ge\ \frac{2(W/4)^d}{D_d}.
$$
For a fixed panel, this tests the uniform-real-sup-norm approach with the full rational integer-valued class, not merely selected LLL generators or denominators restricted to panel primes. In a window $W\asymp\sqrt N$ with $B$ a fixed power of $L$, a strict sup-norm contraction requires $d\ge W/(4CB)$, exponential in $L$ up to polynomial factors. Constants give no nonzero contraction either. This does not prohibit other multivariate, piecewise, discrete-real-norm or compressed-degree methods, nor does it establish any general lower bound on finding an integer survivor. Conversely, (1) is genuinely constructive in bounded explicit degree and computes the full coefficient lattice and its minimum leading increments without using a surviving point from the large window.

## Attribution and checks

Bhargava's classical ordering and Newton basis are the prior framework; the ordinary squares factorial is already his [Example 19](https://gaurish4math.wordpress.com/wp-content/uploads/2015/11/2695734.pdf). [Takeda's original paper](https://arxiv.org/abs/2304.02946) studies images of integral polynomial maps and gives quadratic-image asymptotics; our rows are the different projection $u+N/u$ over units and its finite cutoffs. The idea of comparing local integer-valued bases to real sup norms is not new; see [Chinburg, Hemenway, Heninger and Scherr, §5.1](https://arxiv.org/abs/1605.08065). Here the additions are the exact finite-row profiles and first-change degrees, and the joint two-sided order of leading denominators for this specific finite panel. No general priority or factoring result is claimed.

The replay reports $(3721,2401,13395,248,22976)$ comparisons of individual indices, respectively kernel first-offset arrays, kernel definition checks, odd fixed-point rows, dyadic fixed-point rows, and definition-level row comparisons including ramification. The following optional Python replay is entirely synthetic. It enumerates small residue sets from the definition and compares the next valuation directly to the derived sequences. Inside a residue it uses the classical consecutive-integer ordering; it does not search for integer factors or a surviving point in any long real interval.

```python
from math import gcd

def val(x,p):
    assert x
    e=0
    while x%p==0:
        x//=p; e+=1
    return e

def vf(n,p):
    z=0
    while n:
        n//=p
        z+=n
    return z

def merge(K,*s):
    return sorted(x for seq,n in s for x in seq for i in range(n))[:K+1]

def sqinf(p,K):
    return [vf(2*j,p)-(p==2 and j>0) for j in range(K+1)]

def sqcap(p,h,K):
    w=[vf(j,p) for j in range(K+1)]
    f=w
    for i in range(1,h+1):
        d,m=(2 if i==1 else 3,1) if p==2 else (1,(p-1)//2)
        f=merge(K,([d*j+w[j] for j in range(K+1)],m),([2*j+f[j] for j in range(K+1)],1))
    return f

def row(p,N,a,K,inf=False):
    w=[vf(j,p) for j in range(K+1)]
    if a==0:
        return w
    if p!=2 and N%p==0:
        A=[j+w[j] for j in range(K+1)]
        if N%(p*p):
            return [A[j//(p-1)] for j in range(K+1)]
        f=row(p,N//(p*p),a-1,K)
        return merge(K,(A,p-1),([j+f[j] for j in range(K+1)],1))
    if p!=2:
        m=(p-1)//2
        A=[j+w[j] for j in range(K+1)]
        if pow(N%p,m,p)==p-1:
            return [A[j//m] for j in range(K+1)]
        f=sqinf(p,K) if inf else sqcap(p,a-1,K)
        return merge(K,(A,m-1),([2*j+f[j] for j in range(K+1)],2))
    assert N%2 and a>=1
    if a==1 and not inf:
        return w
    if a==2 and not inf:
        return [2*j+w[j] for j in range(K+1)]
    if N%4==3:
        return [3*j+w[j] for j in range(K+1)]
    if N%8==5:
        d=2 if a==3 and not inf else 3
        return [2*j+d*(j//2)+w[j//2] for j in range(K+1)]
    f=sqinf(p,K) if inf else sqcap(p,a-3,K)
    return [2*j+2*(j//2)+f[j//2] for j in range(K+1)]

def direct(p,k,N,K,squares=False):
    Q=p**k; S={v*v%Q for v in range(Q)}
    R=sorted(S) if squares else [r for r in range(Q) if (r*r-4*N)%Q in S]
    C=[0]*len(R); T=[0]*len(R); out=[]
    for i in range(K+1):
        j=min(range(len(R)),key=lambda j:(C[j]+k*T[j]+vf(T[j],p),j))
        out.append(C[j]+k*T[j]+vf(T[j],p))
        T[j]+=1; u=R[j]
        for a,r in enumerate(R):
            if a!=j:
                C[a]+=val(abs(r-u),p)
    return out

tot=[0]*5
for p,h_max in [(2,6),(3,4),(5,3),(7,2),(11,2),(13,2),(17,1)]:
    for h in range(h_max+1):
        critical=2 if p==2 and h==0 else 3*2**(h-1) if p==2 else p**h*(p+1)//2
        n=critical+12
        f=sqcap(p,h,n); g=sqinf(p,n)
        assert next(i for i,(a,b) in enumerate(zip(f,g)) if a!=b)==critical
        assert f[critical]==g[critical]-1
        tot[0]+=len(f)
        if h and p**(2*h)<=15625:
            assert f==direct(p,2*h,1,n,True),(p,h)
            tot[1]+=len(f)
for p,a_max in [(2,6),(3,4),(5,3),(7,2),(11,2),(13,2),(17,2),(19,1)]:
    for a in range(1,a_max+1):
        Q=p**(2*a)
        Ns=range(1,32,2) if p==2 else [i for i in range(1,min(Q,p*3)) if gcd(i,p)==1]
        for N in Ns:
            chi=pow(N%p,(p-1)//2,p) if p!=2 else None
            m=(p-1)//2
            k0=m*(p+1)*p**(a-1) if p!=2 else 2*(2 if a==3 else 3*2**(a-4)) if a>=3 and N%8==1 else 1
            K=k0+3 if k0<150 else 60
            x=row(p,N,a,K)
            if p!=2 and chi==1:
                g=row(p,N,a,K,True)
                def E(i):
                    j,r=divmod(i,2*m)
                    t=2*j+(r>=m+1)
                    return t+vf(t,p)
                assert g==[E(i) for i in range(K+1)]
                if K>=k0:
                    assert x[:k0]==g[:k0] and x[k0]==g[k0]-1
                tot[2]+=K+1
            if p==2 and a>=3 and N%8==1:
                g=row(p,N,a,K,True)
                assert x[:k0]==g[:k0] and x[k0]==g[k0]-1
                tot[3]+=K+1
            if Q<=4096 or N<=3:
                assert x==direct(p,2*a,N,K),(p,N,a,x,direct(p,2*a,N,K))
                tot[4]+=K+1
for p in [3,5,7,11]:
    for a in range(1,4):
        Q=p**(2*a)
        if Q>24000: continue
        for N in [p,p**2,3*p**2,2*p**3,p**(2*a),p**(2*a+1)]:
            assert row(p,N,a,48)==direct(p,2*a,N,48),(p,a,N)
            tot[4]+=49
print(tuple(tot))
```
