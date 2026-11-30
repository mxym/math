# Signed complement products: a bare-integer block decomposition

This is a deterministic bit-complexity result for a restricted, purely arithmetic promise. It recovers an ordinary proper divisor, not merely a congruence or an inferred parameter. It gives no algorithm for unrestricted factorization and no claim about deployed systems.

## 1. Promise and conclusion

Fix nonnegative integers $A,B$ once for the family. The sole input is the integer $N\ge2$, of bit length $n$. Write $H=(n+2)^A$ and $J=(n+2)^B$. The promise is that there exist **unknown** integers $r\ge3$, $k\ge2$, $P\ge2$, positive $x_1,\ldots,x_r$, and nonzero signed offsets $c_1,\ldots,c_r$ such that
$
 R=P^k=\prod_{i=1}^r x_i,\qquad y_i=R/x_i,\qquad
 N=\prod_{i=1}^r(y_i+c_i).
\tag{1}
$
All displayed quotients are integers. Require
$
 y_i+c_i\ge2,\qquad 2|c_i|\le y_i,\qquad
 P|c_i|\le H y_i,\qquad 0<\left|\prod_i c_i\right|\le J.
\tag{2}
$
Only the **aggregate** of the $x_i$ must be a power. They need not individually be powers, prime, pairwise coprime, distinct, comparable in size, or described by a given formula. Individual signs and the aggregate offset product are not supplied.

**Theorem.** Under (1)–(2), an ordinary proper divisor of $N$ can be found in deterministic $n^{O_{A,B}(1)}$ bit time from $N$ alone. On other inputs the same algorithm either returns a verified proper divisor or reports failure; its small-denominator branch need not decide membership.

The subclass admitting a witness with
$
 x_i>4r\left|\prod_j c_j\right|\quad\text{for every }i
\tag{3}
$
is recognizable in the same bit bound, and on membership one can return a full valid list of the blocks $y_i+c_i$. This is not a prime decomposition unless all those blocks are prime. The total number of distinct inputs at most $X$ in (1)–(2) is $X^{1/4+o(1)}$; the same exponent holds for (3). Thus no density-one or general-input claim is implicit in the unbounded number of parameters.

## 2. Construct a short list of the common bases

Set $d=k(r-1)$. Every block is at least 2, so $r\le n$. Also
$
 P^d=R^{r-1}=\prod_i y_i\le 2^r N,
$
giving $d\le 2n$. For a correct representation let $\eta=\max_i |c_i|/y_i\le1/2$. From the product of the relative factors $1+c_i/y_i$,
$
 P(1-\eta)^{r/d}\le N^{1/d}\le P(1+\eta)^{r/d}.
$
Here $r/d\le1$. On $0\le\eta\le1/2$, the left power is at least $1-\eta$ and the right one at most $1+\eta$. It follows that $|N^{1/d}-P|\le P\eta\le H$.

Consequently enumerate $3\le r\le n$, $2\le k\le2n/(r-1)$, and the integers $P\ge2$ within $H+1$ of $\lfloor N^{1/d}\rfloor$, which is obtained by integer exponent comparisons. Discard $P^d>2^rN$. The remaining $R=P^k$ have $O(n)$ bits and the list includes the true parameters. The algorithm does not first approximate either factor block, and it does not search over a whole numerical interval of length $N^\varepsilon$.

## 3. Small versus large hidden denominators

For each candidate tuple enumerate a nonzero candidate $C$ for $\prod_i c_i$, with $1\le |C|\le J$.

If a true $x_i\le4r|C|$, then a genuine block is found in the finite check
$
 1\le x\le4r|C|,\quad x\mid R,\quad
 |c|\mid |C|,\quad 1\le |c|\le |C|.
$
Compute $b=R/x+c$; only $1<b<N$ and $b\mid N$ are accepted. The range is polynomial in $n$; a false guess that nevertheless yields a proper divisor is harmless. No factoring of $R$ is assumed.

Now assume the true parameters satisfy (3). Write $z_i=c_i x_i$ and use $e_j$ for elementary symmetric functions of the $z_i$. Because $\prod_i x_i=R$, the key exact identity is
$
 N-C
 =R^{r-1}+\sum_{j=1}^{r-1} e_j(z_1,\ldots,z_r)\,R^{r-1-j},
 \qquad e_r(z_1,\ldots,z_r)=C R .
\tag{4}
$
To see the identity, expand $\prod_i(R+z_i)=R N$ and subtract the constant term before dividing by $R$. The reciprocal symmetric bound, with $\mu_i=|z_i|$, is
$
 \frac{|e_j(z)|}{R}
 \le |C|\, e_{r-j}(1/\mu_1,\ldots,1/\mu_r)
 \le |C|\left(\frac r{\min_i\mu_i}\right)^{r-j}<\frac14
 \qquad(1\le j<r).
\tag{5}
$
The last inequality uses $\mu_i\ge x_i>4r|C|$ and $r-j\ge1$. In particular every intermediate coefficient in (4) is a centered base-$R$ digit, including negative ones. Taking the unique representative in $[-\lfloor R/2\rfloor,\lceil R/2\rceil-1]$ at each division recovers exactly $e_{r-1},\ldots,e_1$. The quotient left after $r-1$ divisions must be $1$; otherwise discard the tuple. There are no carries crossing the centered digit boundaries for a true witness.

Form the monic polynomial $F(U)=U^r-e_1U^{r-1}+\cdots+(-1)^r CR$. Its coefficients have $O(n+\log J)$ bits. Factor it over $\mathbb Q$, requiring all factors to give nonzero integer roots counted with multiplicity. This uses [Lenstra–Lenstra–Lovász, *Factoring polynomials with rational coefficients*](https://pub.math.leidenuniv.nl/~lenstrahw/PUBLICATIONS/1982f/art.pdf), not factorization of an integer constant term. Repeated roots are legal.

The signed roots are now known, but the decompositions $z_i=c_i x_i$ need not be unique or recoverable by taking a gcd with $R$. For each root, enumerate candidates $u$ dividing both $|C|$ and $|z_i|$, with $1\le u\le |C|$. Put $c_i=\operatorname{sgn}(z_i)u$, $x_i=|z_i|/u$, and check $x_i\mid R$, (2)'s local bounds, and (3). For global consistency, after each root keep reachable products $a$ of the chosen magnitudes $u$, requiring $a\mid |C|$. Start at $1$ and require the final product $|C|$. There are at most $J$ states, so this multiplicative dynamic program also reconstructs a consistent path in polynomial time. The product of the signs is $\operatorname{sgn} C$ because $\prod_i z_i=CR$. It follows that the chosen $x_i$ really satisfy $\prod_i x_i=R$. Verify all integer equalities and multiply the resulting blocks back to $N$; accept only on exact agreement.

For the large-denominator subclass run only the centered-digit branch, so its negative answer is exact for that subclass. A successful path gives a verified decomposition, with every factor between $2$ and $N-1$. In the splitting algorithm one can stop earlier if the finite small-denominator check succeeds. This proves both conclusions. The number of guesses for $r,k,P,C$, every finite enumeration, degree bound, and dynamic-program size is polynomial in $n$; the operations are on at most polynomially many bits. In particular neither the growing degree $r$ nor a permutation of the hidden roots is treated as constant cost.

## 4. Scope, examples, and distinct input count

For instance, for any $r\ge3$ take independent integers $u_1,\ldots,u_r\ge2$ in cyclic order and $x_i=u_i u_{i+1}$. Then $P=\prod_i u_i$ and $R=P^2$. Every $x_i\mid P$, so $y_i\ge P$, and arbitrary signs $c_i=\pm1$ satisfy (2) whenever $y_i+c_i\ge2$. No comparability of the $u_i$ is needed. More generally, take products of any subsets of hidden multiplicative variables with each variable appearing exactly $k$ times across the subsets. This ensures $R=P^k$ while no individual $x_i$ is required to be a power. With $k\ge2$ and no repeated variable inside one subset, $x_i\mid P$, so the relative localization bound for unit offsets is automatic. Taking the variables large gives (3), and the number of blocks need not be bounded by a fixed constant.

For a quantitative scope check, let $L=1+\lfloor\log_2 X\rfloor$ and count distinct $N\le X$. For each $r,k$ we have $r\le L$, $k(r-1)\le2L$, $P\le(2^r X)^{1/[k(r-1)]}$, and $\log_2 R\le2L/(r-1)$. The upper bound on the offset product is $(L+2)^B$.

* For each **fixed** $r\ge3$ and any $k\ge2$, the choices for $P$ number $O_r(X^{1/4})$ and each $R$ has at most $\tau(R)^{r-1}=X^{o(1)}$ ordered decompositions as in (1); offsets add only a polynomial in $L$. The uniform divisor bound for $R\le X^2$ follows, for example, by splitting its prime factors at $\sqrt L$: small primes contribute at most $(2L+1)^{\sqrt L}$; the sum of multiplicities of larger ones is at most $2L/\log_2\sqrt L$, and $e+1\le2^e$. Polynomially many choices of $k$ do not change the exponent.
* For **large** $r$, the number of ordered $x_i$ tuples is at most $r^{\Omega(R)}$, by assigning each labeled prime occurrence to one of $r$ positions. At most $\Omega(R)$ positions have $x_i>1$; signs on those positions give at most $2^{\Omega(R)}$ choices. Nonunit offsets occupy at most $O_B(\log L)$ positions, and specifying their positions, magnitudes, and signs costs $2^{O_B((\log L)^2)}$ choices. Among the remaining positions with $x_i=1$ and unit offsets, only the count assigned $+1$ matters, as their blocks are all $R+1$ or $R-1$. Counting possible outputs therefore contributes a factor at most $r+1$, not $2^r$. Including $P$, the base-two logarithm of the number of outputs at fixed $r,k$ is at most
$
 \frac{2\log_2 r+3}{r-1}L+O_B((\log L)^2).
$
For all sufficiently large fixed $r$ the coefficient of $L$ is below $1/4$. The remaining $r$ belong to a fixed finite range handled in the preceding item. Summing over $r,k$ gives $X^{1/4+o(1)}$ as an upper bound.

For the matching exponent choose $r=3,k=2$, fixed integers $a,b\ge2$ with $ab>12$, and $u=(a,b,t)$ with $t$ growing. Then $x=(ab,bt,at)$, with all signs $+1$. For large $t$ we satisfy (3), and
$
 N=(ab t^2+1)(a^2 b t+1)(a b^2t+1)
$
is strictly increasing of degree four in $t$. It produces $\Omega(X^{1/4})$ distinct inputs. This lower bound and the upper bound also apply to the restricted subclass in (3).

## 5. Attribution and finite checks

The symmetric-polynomial expansion and centered radix decoding are classical operations. The claim concerns their combination with locating an unknown common base and with the bounded aggregate offset product, not a novel polynomial factorization routine. Nearby repository results are [successive moments at a fixed number of levels](https://github.com/mxym/math/blob/0dfce3949c19127561ffaaa5904535a82ae35dd6/research/euclidean-tensor-geometry/theoretical-cryptography/factor-bare-n-successive-moments/PROOF.md) and [connected typed power relations](https://github.com/mxym/math/blob/0dfce3949c19127561ffaaa5904535a82ae35dd6/research/euclidean-tensor-geometry/theoretical-cryptography/factor-bare-n-typed-power-graphs/PROOF.md). Neither hypothesis supplies the unknown radix or mixed-sign offset product considered here. There is no claim that the sets of integers covered by these methods are disjoint. The earlier one-sided [Sam Blake rational-base method](https://arxiv.org/abs/2605.08846) is a different factor approximation and is not used.

The following fixed synthetic arithmetic checks use no input integer supplied from outside. They verify root localization, both theorem branches, signed digits against independent polynomial multiplication and subset coefficients, and the product-state reconciliation. The theorem uses general exact polynomial factorization for root discovery; these particular checks compare with the known generated roots rather than implementing that algorithm. The 334 fixed cases include 116 small-denominator and 218 centered checks, reconstruction degree up to 64, and 62 cases with repeated signed roots.

```python
from collections import Counter
from itertools import combinations
from math import prod
from random import Random

def floor_root(n, d):
    lo, hi = 0, 1 << (1 + n.bit_length()//d)
    while hi-lo > 1:
        mid = (lo+hi)//2
        if mid**d <= n:
            lo = mid
        else:
            hi = mid
    return lo

def conv_roots(zs):
    out = [1]
    for z in zs:
        out = [out[0]] + [out[i]-z*out[i-1] for i in range(1,len(out))] + [-z*out[-1]]
    return out

def decode(n, R, r, C):
    v = n-C
    inner = []
    for _ in range(1,r):
        v,b = divmod(v,R)
        if 2*b >= R:
            v,b = v+1,b-R
        inner.append(b)
    assert v == 1
    e = [1]+inner[::-1]+[C*R]
    return [(-1)**j*x for j,x in enumerate(e)]

def reconcile(zs, R, C, P):
    states = {1: []}
    for z in zs:
        nxt = {}
        for d in range(1,abs(C)+1):
            if abs(C)%d or abs(z)%d:
                continue
            x = abs(z)//d
            if x==0 or R%x:
                continue
            y=R//x
            c=d if z>0 else -d
            if 2*d>y or P*d>3*y or y+c<2:
                continue
            for a,w in states.items():
                if abs(C)%(a*d)==0:
                    nxt.setdefault(a*d,w+[(x,c)])
        states=nxt
    return states[abs(C)]

rng=Random(523)
counts=Counter()
ambiguity=0
for r in [3,4,5,6,7,8,33,64]:
    for ix in range(55 if r<10 else 2):
        k = 2 if r>10 else rng.randrange(2,min(5,r))
        xs0 = [6*rng.randrange(9,32) for _ in range(r)]
        if ix%3==0:
            for t in range(k):
                xs0[t] = 2
        xs=[prod(xs0[(i+j)%r] for j in range(k)) for i in range(r)]
        P=prod(xs0)
        R=P**k
        assert prod(xs)==R
        ys=[R//x for x in xs]
        cs=[(-1)**rng.randrange(2)*(2 if i==0 else 3 if i==1 else 1) for i in range(r)]
        if ix%2==0:
            cs=[(-1)**rng.randrange(2) for _ in range(r)]
        C=prod(cs)
        zs=[x*c for x,c in zip(xs,cs)]
        if len(set(zs)) < len(zs):
            counts['repeated roots'] += 1
        N=prod(y+c for y,c in zip(ys,cs))
        d=k*(r-1)
        assert d<=2*N.bit_length()
        assert R**(r-1)<=N*2**r
        assert all(P*abs(c)<=3*y for c,y in zip(cs,ys))
        assert abs(floor_root(N,d)-P)<=4
        if min(xs)<=4*r*abs(C):
            ixm=xs.index(min(xs))
            b=R//xs[ixm]+cs[ixm]
            assert 2<=b<N and N%b==0
            counts["small certified"]+=1
        else:
            p=decode(N,R,r,C)
            assert p==conv_roots(zs)
            if r<10:
                ei=[sum(prod(a) for a in combinations(zs,j)) for j in range(r+1)]
                assert p==[(-1)**j*t for j,t in enumerate(ei)]
            ys_rec=reconcile(zs,R,C,P)
            assert prod(x for x,c in ys_rec)==R
            assert prod(c for x,c in ys_rec)==C
            assert prod(R//x+c for x,c in ys_rec)==N
            ambiguity+=sorted(ys_rec)!=sorted(zip(xs,cs))
            counts["centered decoded"]+=1
print(dict(counts), "ambiguous but valid assignments",ambiguity)
```
