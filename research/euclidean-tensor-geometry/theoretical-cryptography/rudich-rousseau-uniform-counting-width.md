# Exact width and cost of the Rudich–Rousseau uniform counting command

**Scope.** This is a quantitative analysis of a public, fixed proof implementation, not a new method for integer factorization. It concerns `Cmd.run (uniC UP)` and its literal enumeration at the public Lean commit [c91cc3f4947caca8977e81a5d14244f73b5ae2b1](https://github.com/IsaacRudich/SubexponentialDeterministicFactoring/tree/c91cc3f4947caca8977e81a5d14244f73b5ae2b1). It gives no lower bound for the mathematical divisor-prefix problem, the best counting method, or integer factorization. There are no target-dependent data, and no contraction or factor-search implementation here.

Isaac Rudich and Louis-Martin Rousseau's [Deterministic Factoring in Time $N^{o(1)}$, v1](https://hexagonmath.org/pdf/2610.00600v1) proves a qualitative rate for a single machine. Its account of the contraction already identifies the $11/12$ crossing gain. The result below identifies the **two-sided cost order of the particular uniform schedule and command**, using their exact integer recurrences and actual loop, rather than converting the qualitative theorem into a general rate. Joseph M. Shunia's [An Improved Subexponential Bound for Deterministic Integer Factorization, v1](https://hexagonmath.org/pdf/2610.00711v1) already gives the stronger $2^{O(n/\sqrt{\log n})}$ bit-time bound by a different contraction; nothing here supersedes it.

## Statements

Let $n$ be the binary input length, $K_0=48$, $G_i=3K_i^8$, and $K_{i+1}=G_i^2=9K_i^{16}$. For sufficiently large $n$ the schedule is
$
\ell=\max\{i:K_i^{40}\le n\},\qquad
s=\min\{h\ge0:n\le 2^{4h+2}\},\qquad S=2^s .
$
Let $L_j$ be the padded label width at depth parameter $j$, with $j=\ell$ at the top and $j=0$ at the bottom, and put $w_j=K_j^2 L_j$. Write
$
r=11/12,\qquad
A_* = \prod_{i\ge0}\left(1+\frac{1/K_i+1/G_i}{r}\right),\qquad
\delta=\frac{\log(12/11)}{\log16}.
$
The product converges to a finite positive value. As $n\to\infty$,
$
w_\ell=320S^4+o(n),\qquad
w_0=(1+o(1))\,320S^4 r^\ell A_*
    =\Theta\!\left(\frac{n}{(\log n)^\delta}\right).
\tag{1}
$
For fixed $n$ these widths are independent of the modulus, the prefix and contents of the tables. In the formal command-cost model, for the valid input states of the uniform counting command,
$
\operatorname{cost}(\texttt{uniC UP})
    = 2^{\Theta\left(n/(\log n)^\delta\right)} .
\tag{2}
$
Its lower bound already applies to one literal bottom call. For all sufficiently large $n$, the bottom cost exponent $e_{\rm Br}$ is the exact maximum in the proof's $\mathtt{chainMax}$ expression, and the explicit formal budget $Z_u$ satisfies $Z_u/w_0\to1$. The original compiler's bounds also give the same order as an upper bound on bit time for the paper's compiled algorithm; we do not deduce a Turing-machine lower bound from the source cost model.

The exact positive scaling integer $D=\mathtt{deepMult}$ and the bound exponent $A=\mathtt{mlogN}$ satisfy
$
\log_2 D=(1+o(1))w_\ell,\qquad A=(8+o(1))w_\ell.
\tag{3}
$
In particular the formal outer sweep has $\Theta(n)$ modulus iterations and already deals with numerical moduli $O(n)$. Neither reducing the modulus sweep to one call nor compacting the scaling factor changes the bottom term count in the unchanged command.

## 1. Exact recurrence, including rounding

The source parameters are [`UniParams.lean`, lines 24–68](https://github.com/IsaacRudich/SubexponentialDeterministicFactoring/blob/c91cc3f4947caca8977e81a5d14244f73b5ae2b1/FactoringAux/UniParams.lean#L24-L68), [`EngineTop.lean`, lines 27–57 and 127–133](https://github.com/IsaacRudich/SubexponentialDeterministicFactoring/blob/c91cc3f4947caca8977e81a5d14244f73b5ae2b1/FactoringAux/EngineTop.lean#L27-L57), and [`EngineGroup.lean`, lines 98–104 and 150–182](https://github.com/IsaacRudich/SubexponentialDeterministicFactoring/blob/c91cc3f4947caca8977e81a5d14244f73b5ae2b1/FactoringAux/EngineGroup.lean#L98-L104). We use the following real expansions only after respecting the two integer floors.

On a step $j\to j-1$, put $K=K_{j-1},G=G_{j-1},L=L_j$, and
$
T=12G^3L+11G^4L+24G^4,quad U=\lfloor T/12\rfloor,quad Y=KU+G^4 L.
$
Then $L_{j-1}=\lfloor Y/K^3\rfloor$. With $u=T\bmod12$ and $v=Y\bmod K^3$, the identity $K_j=G^2$ gives
$
w_{j-1}=(r+1/G+1/K)w_j+2G^4-u/12-v/K .
\tag{4}
$
In particular the additive term $2G^4-u/12-v/K$ lies in $[0,2G^4]$: the rounding loss is less than $1+K^2$, and $G\ge K\ge48$. This identity uses the child's $K$ in the floors but the parent's width $G^4L$; using the same $K$ on both sides would give a different exponent.

For the top let $P=K_\ell$ and $g=G_\ell$. Its formal width is
$
L_\ell=\left\lfloor
\frac{10p_A^2f_w+(g/P)\,\mathrm{clP}}{P^2}
\right\rfloor,qquad p_A=2S,quad f_w=8S^2+1 .
$
The source's [`clP_mul_le`](https://github.com/IsaacRudich/SubexponentialDeterministicFactoring/blob/c91cc3f4947caca8977e81a5d14244f73b5ae2b1/FactoringAux/EngineCostRate.lean#L68-L80) bounds $g\mathrm{clP}$ by $O(S^4+g S^3)$. Since $P^{40}\le n<9^{40}P^{640}$, we have $P\to\infty$, $P^2\le n^{1/20}$, and $g=O(n^{1/5})$. Also $n/4\le S^4<4n$ when $s>0$. Therefore the $\mathrm{clP}$ contribution to $w_\ell$ is $o(n)$; the outer floor loses less than $P^2$. The main term is $10p_A^2 f_w=320S^4+40S^2$, proving the first assertion of (1).

Now $K_i\ge48\cdot2^i$, and $G_i\ge K_i$, so the corrections relative to $r$ in (4) are summable. Any consecutive product of $k$ of the coefficients in (4) is between $r^k$ and $A_*r^k$. With $G_{j-1}^4=K_j^2\le P^2$ this implies, uniformly in $j$,
$
w_j=w_\ell\prod_{i=j}^{\ell-1}(r+1/G_i+1/K_i)+O(\ell P^2).
\tag{5}
$
In particular the bottom error is negligible on scale $w_\ell r^\ell$: solving the scalar growth recurrence gives
$
\log K_j = 16^j(\log48+(\log9)/15)-(\log9)/15,
$
so $\ell=\log_{16}\log n+O(1)$ and $r^\ell=\Theta((\log n)^{-\delta})$. This proves (1), including the prefactor relative to the discrete top and level parameters. It does not assert a single leading coefficient after replacing both discrete parameters by real-valued asymptotic expressions.

## 2. The lower bound is on the command, not merely on an upper-bound expression

By [`setup_spec`](https://github.com/IsaacRudich/SubexponentialDeterministicFactoring/blob/c91cc3f4947caca8977e81a5d14244f73b5ae2b1/FactoringAux/UniSetupSpec.lean#L142-L149), the command writes the widths and a positive path count [`NPof`](https://github.com/IsaacRudich/SubexponentialDeterministicFactoring/blob/c91cc3f4947caca8977e81a5d14244f73b5ae2b1/FactoringAux/UniChain.lean#L37-L39). By [`pathBody`, `countM`, `modBody`, and `uniC`](https://github.com/IsaacRudich/SubexponentialDeterministicFactoring/blob/c91cc3f4947caca8977e81a5d14244f73b5ae2b1/FactoringAux/UniEngine.lean#L79-L132), it enters the counting body at least at modulus 2 and executes at least one path. The level updates along the path set the bottom width from the same width recurrence, irrespective of table values. [`bruteE`](https://github.com/IsaacRudich/SubexponentialDeterministicFactoring/blob/c91cc3f4947caca8977e81a5d14244f73b5ae2b1/FactoringAux/EngineDeepEx.lean#L72-L84) is a modular sum over precisely $2^{48^2 L_0}=2^{w_0}$ indices. Equalities internal to the summand may give zero; they do not shorten this sum. The compiler [`Ex.comp`, sum case](https://github.com/IsaacRudich/SubexponentialDeterministicFactoring/blob/c91cc3f4947caca8977e81a5d14244f73b5ae2b1/FactoringAux/Ex.lean#L209-L212) emits a loop over its evaluated bound, and [`loopCost`](https://github.com/IsaacRudich/SubexponentialDeterministicFactoring/blob/c91cc3f4947caca8977e81a5d14244f73b5ae2b1/FactoringAux/Copied/PlibCore.lean#L165-L174) pays at least one per iteration. Consequently this is a lower bound on the stated program's command cost, not an inference from the potentially loose upper bound `Ex.cost`.

## 3. All original upper-bound requirements fit the same scale

Set $F=n r^\ell$. The formal requirements are controlled by $Z_u=z_T+z_C+z_P$, as in [`UniExp.lean`, lines 419–502](https://github.com/IsaacRudich/SubexponentialDeterministicFactoring/blob/c91cc3f4947caca8977e81a5d14244f73b5ae2b1/FactoringAux/UniExp.lean#L419-L502). This same *explicit* witness can be used here. In the inequalities below, $\mathsf{mb}$ is the original upper envelope for the numerical modulus, not its bit length. The coarse formal bounds give $\mathsf{mb}=n^{O(1)}$ and $W_n=O(n)$ asymptotically; the stronger statement $\mathsf{mb}=O(n)$ is shown in §4.

* The [`eTop_split`](https://github.com/IsaacRudich/SubexponentialDeterministicFactoring/blob/c91cc3f4947caca8977e81a5d14244f73b5ae2b1/FactoringAux/UniExp.lean#L204-L217) majorants are $O(n/P)$, $O(g n^{3/4})$, and $O((g+4)\log n)$. Here $P>9^{-1/16}n^{1/640}$ and $g=O(n^{1/5})$, so $z_T=o(F)$.
* In [`eLev` and `ePolyL`](https://github.com/IsaacRudich/SubexponentialDeterministicFactoring/blob/c91cc3f4947caca8977e81a5d14244f73b5ae2b1/FactoringAux/EngineCostReq.lean#L31-L43) the level $j\to j-1$ is at most $(13w_j+w_{j-1})/K_{j-1}+7+e_{\rm PolyL}$. Indeed the first three terms are at most $(2+1+3)w_j/K_{j-1}$, $t_B(L)\le L+1$, $G\ge K$, and the $L_{\rm next}K$ term is exactly $w_{j-1}/K_{j-1}$. The nonnegative additive part of (4) gives $w_j\le r^{-j} w_0$. Since $K_{j-1}\ge48\cdot2^{j-1}$,
  $
  \frac{13w_j+w_{j-1}}{K_{j-1}}\le \frac{13/r+1}{48}(2r)^{-(j-1)}w_0\le\frac{167}{528}w_0 .
  $
  The auxiliary terms are $O((P^2+1)\log n)=o(w_0)$ uniformly. The bottom exponent [`eBr`](https://github.com/IsaacRudich/SubexponentialDeterministicFactoring/blob/c91cc3f4947caca8977e81a5d14244f73b5ae2b1/FactoringAux/EngineCostReq.lean#L123-L130) is $w_0+O(\log n)$ and at least $w_0$. This strictly dominates all other level exponents eventually; thus $z_C=e_{\rm Br}=w_0+O(\log n)$.
* The largest auxiliary factor in $z_P$ is bounded by $O((\ell+1)G_\ell^4\log n)=O((\ell+1)n^{4/5}\log n)$ from its definition. The other terms are no larger at this scale. Hence $z_P=o(F)$. Together these three bounds give $Z_u\sim w_0$.

The constructor for `UniReq` in [`UniMain.lean`](https://github.com/IsaacRudich/SubexponentialDeterministicFactoring/blob/c91cc3f4947caca8977e81a5d14244f73b5ae2b1/FactoringAux/UniMain.lean#L24-L35) takes $V=2^{16Z_u+127}$. The existing [`uniC_cost`](https://github.com/IsaacRudich/SubexponentialDeterministicFactoring/blob/c91cc3f4947caca8977e81a5d14244f73b5ae2b1/FactoringAux/UniCost.lean#L239-L247) gives cost at most a fixed polynomial in $V+1$. This proves the upper bound in (2). The polynomial simulation overhead in [`UniFinal.lean`, lines 83–95](https://github.com/IsaacRudich/SubexponentialDeterministicFactoring/blob/c91cc3f4947caca8977e81a5d14244f73b5ae2b1/FactoringAux/UniFinal.lean#L83-L95) then preserves the *upper* order $2^{O(F)}$. This note reuses the published semantic and compiler correctness statements, not a new formalization.

## 4. Scaling does not account for the stretched exponential

For any fixed nonnegative $k$, $w_{\ell-k}/w_\ell\to r^k$ by (5); the factors of the last $k$ levels have indices converging to infinity. The bound $A_*r^k+O(\ell P^2/n)$ shows that the geometric tail is uniformly negligible after summing, since $\ell^2P^2/n\to0$. It follows that
$
\sum_{j=1}^{\ell} w_j=(1+o(1))\frac{w_\ell}{1-r}=(12+o(1))w_\ell.
\tag{6}
$
At each level $t_B(L)=\lfloor(L+2)/3\rfloor=L/3+O(1)$, so the bound exponent from [`EngineMain.lean`](https://github.com/IsaacRudich/SubexponentialDeterministicFactoring/blob/c91cc3f4947caca8977e81a5d14244f73b5ae2b1/FactoringAux/EngineMain.lean#L60-L79) is $A=\tfrac23\sum_{j=1}^\ell w_j+O(\ell P^2)$.

For the actual $D$, let $R_G=\binom G2^2$, the rectangle count by [`rects`](https://github.com/IsaacRudich/SubexponentialDeterministicFactoring/blob/c91cc3f4947caca8977e81a5d14244f73b5ae2b1/FactoringAux/Level.lean#L53-L61) and [`card_pairs`](https://github.com/IsaacRudich/SubexponentialDeterministicFactoring/blob/c91cc3f4947caca8977e81a5d14244f73b5ae2b1/FactoringAux/Level.lean#L274-L276). The per-level contribution to $\log_2D$ is
$
R_G t_B(L)+(G^4-R_G)\log_2(t_B(L)+1).
$
The second part summed over the chain is $O(\ell P^2\log n)=o(n)$. The first part is $w_j(1-1/G)^2/12+O(P^2)$. In the normalized sum of these first parts, the fixed $k$ terms counted from the top have $G\to\infty$, and the remaining tail has the same bound as in (6). This proves (3). The exact scale can include non-dyadic factors from $t_B(L)+1$; its size estimate does not justify treating it as a power of two. This is a distinction between the mathematical scale in the uniform code and a simplified description, not a failure of the formal theorem.

The code visits every integer modulus from 2 through $2(n+A+4)$ without a short-circuit. Equation (3) gives the stated $\Theta(n)$ sweep size. Even a separately justified compression of that sweep or of the normalization arithmetic would leave the mandatory bottom sum in the literal program.

## Reproducibility and limits

The identities can be checked using only integer arithmetic on the schedule, with no numeric input to a factoring problem. The following checks 4,096 synthetic triples against the cleared-denominator expansion of (4) and 16 synthetic schedule lengths up to level 3. These are arithmetic consistency checks, not evidence for asymptotic estimates or actual large program runs. The proofs above, not the checks, establish (1)–(3). No priority claim is made beyond the pinned-program analysis; the source contraction, compiler proof, and $11/12$ crossing identity are credited to their existing sources.

```python
from random import Random

def width_step(k, g, l):
    x = 12*g**3*l + 11*g**4*l + 24*g**4
    u, a = divmod(x, 12)
    w, b = divmod(k*u + g**4*l, k**3)
    assert 0 <= a < 12 and 0 <= b < k**3
    # Independent cleared-denominator expansion of the two floors.
    assert 12*k**3*w == k*(x-a) + 12*g**4*l - 12*b
    assert 12*k*k*w >= 11*g**4*l
    return w

rng = Random(2048)
for _ in range(4096):
    k = rng.randrange(1, 100_004)
    g = rng.randrange(k, k+900_001)
    width_step(k, g, rng.randrange(3_000_021))

K = [48]
for _ in range(4):
    K.append(9*K[-1]**16)
for depth in range(4):
    for j in [0, 1, 5, 23]:
        n = ((2**28) if depth == 0 else K[depth]**40) << j
        assert depth == 0 or K[depth]**40 <= n < K[depth+1]**40
        s = max(0, ((n-1).bit_length()-2+3)//4)
        S = 2**s
        assert n <= 4*S**4 and (s == 0 or 4*(S//2)**4 < n)
        p, f, P, g = 2*S, 8*S*S+1, K[depth], 3*K[depth]**8
        c = 7*(p//g+2)*p*f + 3*(p*p//g+2)*f
        L = (P*10*p*p*f+g*c)//P**3
        top = K[depth]**2*L
        assert top >= 320*S**4 - P**2
        for i in range(depth-1, -1, -1):
            L = width_step(K[i], 3*K[i]**8, L)
        numerator = K[0]**2*L*12**depth
        denominator = top*11**depth
        assert denominator <= numerator and 1000*numerator < 1024*denominator
print("4096 floor checks; 16 schedule checks")
```

