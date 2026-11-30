# Sharp numerical separation in the Gu–Martin squarefreeness criterion

[Gu and Martin, *Canadian Mathematical Bulletin* 62 (2019), 81–97](https://doi.org/10.4153/CMB-2018-035-0), Theorem 1.3/Corollary 1.4, give a squarefreeness characterization from a **supplied** automorphic count $A(k,N)$ and a simple comparison value $G(k,N)$. Their Proposition 2.5 gives the exact formula, and their §3 gives estimates for possible square divisors and an order-of-magnitude example with $N=Ep^2$. The paper does not give an oracle-free polynomial-bit algorithm to compute $A(k,N)$. Its Theorems 1.5 and 1.10 concern different, additional **exact supplied values** and probabilistic polynomial-time conclusions; these are not inferred from the scalar approximation considered here.

This note quantifies the separation in the one-value criterion. It gives the best leading and additive constants for every fixed weight, classifies sequences at the leading constant even if the weight varies, and describes the bit cost of comparing an already supplied approximate value. It is only an audit of the numerical characterization, not a way to evaluate the count or compute a divisor.

## 1. Uniform gap and stability

Let $N\ge2$ and let $k\ge2$ be even. Use Gu–Martin's notation $\Delta(k,N)=G(k,N)-A(k,N)$. Put
$$
X=(k-1)N,\qquad s=(X/3)^{1/3},\qquad
C_k=1+|c_2(k)|+|c_3(k)|,
$$
where $c_2(k)$ takes the values $1/4,-1/4$ for residues $0,2\bmod4$, and $c_3(k)$ takes $1/3,0,-1/3$ for residues $0,1,2\bmod3$.

For every **nonsquarefree** $N$,
$$
\Delta(k,N)\ \ge\ \frac34s-C_k.\tag{1}
$$
This estimate also holds at the two small exceptional pairs of the source's exact sign theorem; it need not be positive there. More precisely, for each prime $p$ with $p^2\mid N$, write $x=p/s$. Then
$$
\Delta(k,N)-\left(\frac34s-C_k\right)
\ \ge\
s\frac{(x-1)^2(2x+1)}{4x^2}.\tag{2}
$$
To verify this, let $D^2$ be the largest square dividing $N$. The published equation (2.1), with
$$
s_0^*(N)=\prod_{p^2\mid N}(1-p^{-2}),\qquad \nu_\infty^*(N)=\phi(D),
$$
is
$$
\Delta=\frac{X}{12}(1-s_0^*(N))
          +\frac{\phi(D)-1}{2}
          +c_2(k)(\chi_{-4}(N)-\nu_2^*(N))
          +c_3(k)(\chi_{-3}(N)-\nu_3^*(N)).
$$
The two parenthesized local differences have absolute value at most one, as in the proof of the source's Lemma 2.7. For $p^2\mid N$, the nonnegative terms give $1-s_0^*(N)\ge p^{-2}$ and $\phi(D)\ge p-1$. The latter follows directly from the prime-power formula for $\phi$ since $p\mid D$. Thus $\Delta+C_k\ge X/(12p^2)+p/2$, and the identity
$$
\frac{1}{4x^2}+\frac{x}{2}-\frac34
=\frac{(x-1)^2(2x+1)}{4x^2}
$$
proves (1)–(2). This uses a *prime* square divisor, not the lower estimate for $\phi(d)$ at general $d$ used in the source's Proposition 3.5. The source's displayed example already shows the significance of the cube-root scale; the extra conclusions here are the exact constants and the extremal conditions.

In a sequence with $X\to\infty$ and nonsquarefree $N$, the equality asymptotic $\Delta/s\to3/4$ holds **if and only if**, eventually, there is a single repeated prime $p$, it has exponent $e=2$ or $3$, and $X/p^3\to3$. For necessity, the exact nonnegative function on the right of (2) after division by $s$ vanishes only at $x=1$ and is bounded away from zero off each neighbourhood of $1$. Thus **every** repeated prime satisfies $p/s\to1$ uniformly along the sequence. Two of them would give $N\gg s^4$, as would a repeated prime to exponent at least four; this contradicts $N\le X=3s^3$. For sufficiency, in this shape $s_0^*(N)=1-p^{-2}$ and $\phi(D)=p-1$, so that the two main terms are exact and the local correction is bounded. If $e=3$ on a subsequence, write $N=p^3E$ with $E$ squarefree and $p\nmid E$. Then $(k-1)E\to3$ implies the integer equality $(k-1)E=3$ eventually on that subsequence. The two possibilities there are $(k,E)=(2,3)$ and $(4,1)$.

As a bound in the different regime $k-1\ge3\sqrt N$, the same inequality before minimizing can use $p\le\sqrt N\le s$; the function $X/(12p^2)+p/2$ is decreasing on $(0,s]$. This gives $\Delta\ge (k-1)/12+\sqrt N/2-C_k$ in that regime. This is a numerical observation about changing the **supplied** weight, not a claim that its count can be supplied at low cost.

## 2. Sharp additive constant at each fixed even weight

For each fixed even $k\ge2$,
$$
\liminf_{\substack{N\to\infty\\N\ {\rm nonsquarefree}}}
\left(\Delta(k,N)-\frac{3^{2/3}}4 X^{1/3}\right)=-C_k.\tag{3}
$$
Choose a unit residue $r\bmod12$ on which $c_2(k)\chi_{-4}(r)=-|c_2(k)|$ and $c_3(k)\chi_{-3}(r)=-|c_3(k)|$. This is possible because the signs at moduli 4 and 3 can be chosen independently, and a zero coefficient imposes no condition. For a prime $p$ tending to infinity, put $Y=3p/(k-1)$. There exists a squarefree $E\equiv r\bmod12$, $p\nmid E$, in $(Y,Y+Y^{2/5}]$ for all sufficiently large $p$.

Here is an elementary justification of the last existence assertion, including the short interval needed for the **additive** sharpness. In $(Y,Y+H]$ with $H=Y^{2/5}$, use $\mu^2(n)=\sum_{d^2\mid n}\mu(d)$ and split at $J=\lfloor Y^{1/3}\rfloor$. For $d\le J$ only $(d,12)=1$ can contribute, and the simultaneous congruence contributes $H/(12d^2)+O(1)$ by the Chinese remainder theorem. This gives
$$
\frac{H}{12}\prod_{\ell\ge5,\ \ell\ {\rm prime}}(1-\ell^{-2})+O(J+H/J).
$$
For $d>J$, the absolute tail is bounded by counting $n=d^2m$ after dropping the residue condition. There are $O(Y/J^2)$ possible $m$. For each $m$ the interval in $d$ has length at most $H/(2\sqrt{Ym})$, so summing this length plus one gives $O(H/J+Y/J^2)$. The error $O(Y^{1/3})$ is $o(H)$. The main term is positive, and deleting the $O(1+H/p)$ multiples of $p$ does not exhaust it. No unproved prime-gap assumption is used.

Now set $N=p^2E$ as an existential near-equality family. For $p\ge5$, $p^2\equiv1\bmod12$, so $N\equiv r\bmod12$, $\nu_2^*(N)=\nu_3^*(N)=0$ and the local terms attain the prescribed negative values. The exact formula reduces to
$$
\Delta+C_k=\frac{X}{12p^2}+\frac p2.
$$
Here $s=p(1+O_k(p^{-3/5}))$, and the right side of (2), which is now the exact gap above $3s/4-C_k$, is $O_k(p^{-1/5})$. This proves sharpness in (3); (1) gives the other direction. In particular the leading constant is $3^{2/3}/4$, without a logarithmic loss. For a fixed exact equality example at weight $4$, if $p\ge7$ is prime and $p\equiv3\bmod4$, then $N=p^3$ gives $s=p$, $C_4=5/4$, and $\Delta=(3p-5)/4$ exactly.

## 3. Meaning for a supplied value and its bit length

At squarefree $N$ the published formula gives $\Delta=0$. Let $a$ be an already supplied rational with a guarantee $|a-A(k,N)|\le\eta$. If $\eta<(\frac34s-C_k)/2$, then one uniform comparison separates the two numerical ranges: $G-a\le\eta$ in the squarefree case, and $G-a\ge\frac34s-C_k-\eta$ otherwise. The midpoint test uses exact rational arithmetic without evaluating a real cube root: compare $F=G-a+C_k/2$ to $(3/8)s$ by requiring $F>0$ and $512F^3>9X$. For a string encoding $a$ with $b$ bits, this comparison has deterministic bit cost polynomial in $b+\log N+\log k$. In particular the guarantee concerns additive error of order $X^{1/3}$ as $X$ grows. Equation (3) shows the numerical gap itself cannot be strengthened uniformly at fixed $k$, even by a positive additive improvement to (1). It is not a lower bound on any algorithm that may use $N$ in other ways.

The claim is conditional on the signed-error guarantee for the supplied count. Neither the dimension formula nor the comparison provides that approximation from $N$, and the paper's factoring implications using exact multiple counts remain separate. The data size for a rational answer, the cost of receiving it, and the arithmetic on it are thus distinguished.

## 4. Fixed formula checks

The arithmetic check uses given prime-power profiles only; it checks the published formula and the cubed version of (1), not the production of any automorphic data.

~~~~python
from fractions import Fraction as F
from itertools import product
from math import prod

def compare_on_given_profile(k, profile):
    n = prod(p**e for p,e in profile)
    s0 = prod(1-F(1,p*p) for p,e in profile if e>=2)
    nu = prod((p-1)*p**(e//2-1) for p,e in profile if e>=2)
    a2 = F(1 if k%4==0 else -1,4)
    a3 = F({0:1,1:0,2:-1}[k%3],3)
    sqf = all(e==1 for _,e in profile)
    chi2 = lambda x: {0:0,1:1,2:0,3:-1}[x%4]
    chi3 = lambda x: {0:0,1:1,2:-1}[x%3]
    v2 = chi2(n) if sqf else -chi2(n//4) if n%4==0 and all(
        (e-2 if p==2 else e)<=1 for p,e in profile) else 0
    v3 = chi3(n) if sqf else -chi3(n//9) if n%9==0 and all(
        (e-2 if p==3 else e)<=1 for p,e in profile) else 0
    x = (k-1)*n
    g = F(x,12)-F(1,2)+a2*chi2(n)+a3*chi3(n)
    a = F(x,12)*s0-F(nu,2)+a2*v2+a3*v3
    d = g-a
    c = 1+abs(a2)+abs(a3)
    assert a.denominator==1 and a>=0
    if sqf:
        assert d==0
    else:
        assert d+c>0 and 64*(d+c)**3 >= 9*x
    if not sqf and (k-1)**2>=9*n:
        z=d+c-F(k-1,12)
        assert z>=0 and 4*z*z>=n
    return d

count=0
for es in product(range(5),repeat=4):
    profile=[(p,e) for p,e in zip((2,3,5,7),es) if e]
    if not profile:
        continue
    for k in (2,4,6,8,10,12,14,16,62,250):
        compare_on_given_profile(k,profile)
        count+=1
assert compare_on_given_profile(2,[(2,2)])==F(-1,2)
assert compare_on_given_profile(2,[(3,2)])==0
assert compare_on_given_profile(4,[(7,3)])==4
assert compare_on_given_profile(2,[(7,1),(43,1),(101,2)])==74
assert compare_on_given_profile(62,[(5,2)])==6
print("PASS:",count,"fixed factor profiles/weights; 5 boundary fixtures")
~~~~
