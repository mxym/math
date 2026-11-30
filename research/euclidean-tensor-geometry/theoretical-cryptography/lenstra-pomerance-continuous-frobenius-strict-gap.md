# A uniform endpoint gap in the continuous Frobenius lemma

## Source and scope

Lenstra and Pomerance, [*Primality testing with Gaussian periods*](https://ems.press/journals/jems/articles/16019), JEMS 21 (2019), 1229–1269 ([journal text](https://pure.mpg.de/rest/items/item_3185527/component/file_3451085/content)), Theorem 1, is a uniform deterministic primality **decision** theorem for every input integer $n>1$. Its time bound is in bit operations, $(\log n)^6(2+\log\log n)^{c_0}$ for an effectively computable $c_0$. The bounded-degree period system is constructed inside the result (Propositions 2.15 and 3.2), not supplied by an oracle or promised for the input. The output specified by the theorem is not a factorization. Theorem 3, attributed there to Daniel Bleichenbacher, is a continuous additive prerequisite in the proof of Proposition 10.1, which in turn enters the existence argument of §13. It is not itself a bit-time subroutine for factoring or a representation-search theorem.

The 2019 §9 proof gives a strict logarithmic measure bound for finitely many intervals and a non-strict limit for an arbitrary open set, leaving strictness in the latter case as a question in the remark before §10. Strictness was already reported in the [West Coast Number Theory 2002 notes, problem 002:01](https://westcoastnumbertheory.org/wp-content/uploads/2018/02/wcnt-problems-2002.pdf); an [earlier Lenstra–Pomerance draft](https://math.dartmouth.edu/~carlp/PDF/complexity072805.pdf), §7 after (7.8), and [Gauthier's thesis](https://www.math.u-bordeaux.fr/~ybilu/algant/documents/theses/gauthier.pdf), §3.2.3 after (3.34), also state the strict conclusion. In those displayed limit arguments, the preceding bound for the **linearized** widths was obtained at maximizing endpoints, and its direct use on the enumerated original intervals is not justified by that step. We do not assume that the linearized bound fails pointwise. The proof below instead gives a uniform explicit gap before taking the limit. The contributions are this quantitative endpoint gap and the sharp finite-component bound with its equality classification, not priority for the qualitative strict statement. Lev's [continuous postage stamp theorem](https://arxiv.org/abs/0911.5289) uses ordinary Lebesgue measure in its main theorem; Granville–Koukoulopoulos–Matomäki's [Hypothesis T](https://arxiv.org/abs/1205.0413) and Matomäki–Shao's [work](https://arxiv.org/abs/1509.02371) concern abundance or discretization of representations, not the endpoint gap proved here.

## Statement

Write $A^*$ for all nonempty finite sums from $A$, with repetitions allowed, and $M(A)=\int_A dx/x$. Let $A$ be a nonempty open subset of $(0,1)$ with $1\notin A^*$. For its connected components $(a_i,b_i)$ set
$$
B=\sup A=\sup_i b_i,\qquad \beta=\inf_i b_i,\qquad g(u)=u-\log(1+u).
$$
Then $\beta>0$ and
$$
\boxed{M(A)\le B-g(\beta)<B.} \tag{1}
$$
In particular the logarithmic measure is strictly below $t$ for $A\subset(0,t)$, $0<t\le1$, even with infinitely many components. If $\delta=t-M(A)$, then every nonempty admissible set satisfies $\beta\le\delta+\sqrt{\delta^2+2\delta}$. Indeed $g(\beta)=\int_0^\beta u/(1+u)\,du\ge\beta^2/(2(1+\beta))$.

If $A$ has exactly $m$ components, then
$$
\boxed{M(A)\le m\log(1+B/m).} \tag{2}
$$
There is equality in (2) exactly when for an integer $n\ge m$ one has $B=m/n$ and
$$
A=\bigcup_{j=1}^{m} \left(\frac{j}{n+1},\,\frac{j}{n}\right). \tag{3}
$$
These sets are the truncated bands of the classical sharpness example in §9. For $m=1$, (3) attains (1) exactly at $B=\beta=1/n$. Consequently the order and leading constant $\beta^2/2$ of the gap in (1) cannot be increased uniformly as $\beta\to0$ with $B$ free. This example does not determine the optimal gap when a positive cutoff $t$ is held fixed independently of $\beta$.

## Proof

**Positive distance from zero.** Fix an interval $(a,b)\subset A$ with $0<a<b\le1$. If $\inf A=0$, choose $x\in A$ with $0<x<b-a$. The open interval $((1-b)/x,(1-a)/x)$ has length greater than one and nonnegative lower endpoint. It has a positive integer $j$, giving $1-jx\in(a,b)$, contrary to $1\notin A^*$. Hence $0<\inf A\le\beta$. This observation concerns arbitrary open generators, not just a set already closed under addition.

**The finite maximizing system.** Order $m$ upper endpoints as $1\ge b_1>\cdots>b_m>0$; in this paragraph, as in the journal proof, maximize $\sum_i\log(b_i/a_i)$ over the lower endpoints with these upper endpoints fixed. The admissible endpoint ordering is $b_i\ge a_i\ge b_{i+1}$, where $b_{m+1}=0$; empty intervals are allowed. If a nonempty interval has upper endpoint $b$, then $h=\lfloor1/b\rfloor+1$ has $hb>1$. Thus $ha\ge1$, or that interval alone would represent $1$. In particular $a\ge b/(1+b)>0$, also true for an empty interval. Avoidance is a closed condition on this compact box: a violation has some nonnegative integer multiplicity vector $h$ supported on nonempty intervals with $h\cdot a<1<h\cdot b$, and such a strict violation persists nearby. Thus a maximum exists.

If a maximizing interval is empty it can be discarded. Two adjacent nonempty intervals abutting at an interior point $x$ can be merged without changing the logarithmic measure or losing avoidance. To see the latter, consider a purported representation using newly admitted copies of $x$. If at least one summand is from an old interval, move all copies of $x$ the same sufficiently small distance into one neighboring interval and compensate for their total displacement on that old summand. If all $k$ summands were newly admitted copies of $x$, then $k\ge2$ since $x<1$; move $k-1$ copies a small distance down and move the remaining copy $(k-1)$ times that distance up. Both alternatives contradict previous avoidance. Deleting or merging intervals reduces the number of components, never increases the largest right endpoint and never decreases the least right endpoint. In the all-empty case the bound is trivial. Induction on $m$ therefore reduces (1) and (2) to a nondegenerate maximizer, with all spacings $b_1>a_1>b_2>a_2>\cdots>b_m>a_m>0$. For (2), at a degeneration the induction bound is strictly below $m\log(1+B/m)$ for $B>0$: pad a shorter list of equal positive ratios summing to $B$ with zeros and apply strict concavity of $\log(1+x)$. For (1), $g$ is increasing, so the changes of endpoints can only decrease the proposed upper bound.

**The clipped dual inequality.** At a nondegenerate maximizer, set
$$
w_i=b_i-a_i,\quad r_i=w_i/a_i,\quad R=\max_i r_i,\quad
\Delta_i=b_i-b_{i+1},\quad
H_1=\{h\in\mathbb Z_{\ge0}^m:h\cdot a=1\}.
$$
If a direction $v$ has $h\cdot v\ge0$ for each $h\in H_1$, then for small $\epsilon\ge0$ the endpoints $a+\epsilon v$ remain feasible. Vectors with $h\cdot a<1$ already have $h\cdot b\le1$. For the others it suffices to check finitely many $h$ because we can require $a_i+\epsilon v_i\ge a_m/2$, so any violation has $\sum_i h_i<2/a_m$. Strict inequalities $h\cdot a>1$ among those finitely many persist. The derivative of the objective at the maximum therefore gives $\sum_i v_i/a_i\ge0$ for every such $v$. By the finite conic form of Farkas's lemma there are $p_h\ge0$ with
$$
\sum_{h\in H_1}p_h h_i=1/a_i\quad(1\le i\le m). \tag{4}
$$

If $h\in H_1$ and $h_i>0$, replace one occurrence of $i$ by $i+1$ (or drop it for $i=m$). The new left sum is less than one, so the new right sum is at most one by avoidance; for the zero multiplicity vector it is zero. Therefore $h\cdot w=h\cdot b-1\le\Delta_i$. Independently
$$
h\cdot w=\sum_i (a_i h_i)r_i\le R,
$$
since the coefficients sum to one. In particular the row bound can be clipped at $R$ **before** the same dual averaging as in §9. For each $i$ multiply the applicable bound by $a_i p_h h_i$ and sum over $h$. Summing over $i$ uses $\sum_i a_i h_i=1$ on the left and (4) on both sides:
$$
\sum_i r_i=\sum_{h\in H_1}p_h(h\cdot w)
    \le\sum_i\min(\Delta_i,R)
    \le B-(\beta-R)_+. \tag{5}
$$
This inequality is used only at the maximizing list of endpoints.

**Two consequences.** Subtracting the exact logarithmic deficit gives
$$
B-\sum_i\log(1+r_i)
   \ge (\beta-R)_+ + \sum_i g(r_i)
   \ge (\beta-R)_+ + g(R)
   \ge g(\beta).
$$
For $R\ge\beta$ the last inequality follows from monotonicity of $g$; for $R<\beta$ the last middle expression is $\beta-\log(1+R)\ge \beta-\log(1+\beta)$. This proves (1) for a finite list via the maximizing argument, even if the optimizer differs from the original set. For a countably infinite list, exhaust by finite unions of the original components. All finite unions have upper endpoints at most $B$ and least right endpoint at least $\beta$, so monotone convergence inherits the **same** positive gap.

For (2), Jensen and (5) give $\sum_i\log(1+r_i)\le m\log(1+B/m)$. Equality in the original set makes it a maximizer and rules out degeneration. Then all $r_i=R=B/m$ and $\sum_i\min(\Delta_i,R)=B=mR$. Each summand is at most $R$, hence all are $R$; since $\sum_i\Delta_i=B$, this forces $\Delta_i=R$ for every $i$. With $j$ indexing in increasing order, the intervals are $(jR/(1+R),jR)$. Repeated elements of the lowest interval would represent $1$ precisely if an integer lay in $(1/R,1/R+1)$. Thus $1/R$ is an integer $n$, and $m\le n$ follows from $B\le1$. Conversely in (3) any Minkowski sum lies in $(s/(n+1),s/n)$ for an integer $s\ge1$. No such interval contains $1$. Each logarithmic width is $\log(1+1/n)$ and the bands give the claimed equality.

## Exact finite checks

The following fixed-grid checks concern only rational intervals. They compare two independent interval-sum enumerations on the smaller grids and test (1) by bounding $\exp(B-\beta)$ from below using a truncated rational Taylor sum. This is a finite sanity check, not a bit-time enumeration claim for arbitrary denominators, and the asymptotic or infinite-set assertions are proved above.

~~~~python
from fractions import Fraction as F
from math import prod

def avoiding(iv,H):
    # Representations reaching H must have left sum < H; all lower ends positive.
    maxima=[-1]*H
    maxima[0]=0
    for u in range(H):
        if maxima[u] < 0:
            continue
        for a,b in iv:
            if u+a < H:
                if maxima[u]+b > H:
                    return False
                maxima[u+a]=max(maxima[u+a],maxima[u]+b)
    return True

def avoiding2(iv,H):
    # Enumerate Minkowski interval endpoint pairs rather than keeping only max.
    todo=[(0,0)]; seen=set(todo)
    for u,v in todo:
        for a,b in iv:
            x,y=u+a,v+b
            if x<H<y: return False
            if x<H and (x,y) not in seen:
                todo.append((x,y)); seen.add((x,y))
    return True

def cases(H,k,lo=1):
    if k==0:
        yield ()
        return
    for a in range(lo,H):
        for b in range(a+1,H+1):
            for tail in cases(H,k-1,b):
                yield ((a,b),)+tail

counts=[0,0,0,0,0]
for H in range(4,23):
    for k in range(1,4):
        for iv in cases(H,k):
            counts[0]+=1
            av=avoiding(iv,H)
            if H<=12:
                assert av==avoiding2(iv,H)
                counts[1]+=1
            if not av:
                continue
            counts[2]+=1
            # Combine intervals that abut to compute intrinsic components of
            # the interval model after filling point holes; test that filling is valid.
            merged=[]
            for a,b in iv:
                if merged and merged[-1][1]==a:
                    merged[-1]=(merged[-1][0],b)
                else:
                    merged.append((a,b))
            assert avoiding(merged,H)
            if merged!=list(iv): counts[3]+=1
            # beta is the lowest right endpoint of the ORIGINAL components.
            beta=F(iv[0][1],H); U=F(iv[-1][1],H)
            z=U-beta
            # exp(z) >= Taylor polynomial of degree 12 exactly.
            term=ex=F(1)
            for j in range(1,13):
                term*=z/j; ex+=term
            assert prod(F(b,a) for a,b in iv) <= (1+beta)*ex, (H,iv)
            p=prod(F(b,a) for a,b in iv)
            assert p <= (1+U/k)**k
            if p == (1+U/k)**k:
                counts[4]+=1
                R=U/k
                assert R.numerator==1
                n=R.denominator
                assert tuple((F(a,H),F(b,H)) for a,b in iv)==tuple(
                    (F(j,n+1),F(j,n)) for j in range(1,k+1))
sharp=0
for n in range(1,25):
    H=n*(n+1)
    for k in range(1,n+1):
        iv=tuple((j*n,j*(n+1)) for j in range(1,k+1))
        assert avoiding(iv,H)
        assert prod(F(b,a) for a,b in iv) == (1+F(1,n))**k
        sharp+=1
print(*counts,sharp)
~~~~

Output: 524970 candidates, 8718 independent paired sum-set checks, 24045 avoiding sets, 11961 abutting mergers, 22 equality cases on the main grids, 300 constructed equality instances.

## What this changes, and what it does not

The proof resolves the equality implication at the continuous interface: mass at least $t$ already forces a representation of $1$ for an open subset of $(0,t)$, and a known lower endpoint yields a quantitative margin. It does not give an input-bit bound for finding such a representation in an arbitrary open set. Nor is the margin a uniform constant when the allowed generators approach zero. The journal's analytic input, distribution of the eligible period parameters, and all costs of constructing and using the period system are separate. The primality theorem's bit bound and output are unchanged.
