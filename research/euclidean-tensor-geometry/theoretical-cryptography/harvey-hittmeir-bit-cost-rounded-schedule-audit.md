# Harvey–Hittmeir bit-cost scope and the rounded schedule

[Harvey–Hittmeir, Math. Comp. 91 (2022), Theorem 1.1](https://doi.org/10.1090/mcom/3708), [author preprint v1](https://arxiv.org/pdf/2105.11105v1), state a deterministic upper bound for **full prime factorization** on each binary input $N>2$, on a fixed finite number of linear Turing tapes. In terms of $b=\lfloor\log_2 N\rfloor+1$, their bound is
$
                 O\!\left(2^{b/5}b^{16/5}/(\log b)^{3/5}\right).
$
This is an exponential *upper bound* in input length, not a polynomial-time theorem or an exponential lower bound. It is neither an average over inputs nor a bound in unit-cost arithmetic with unbounded words. The prime-or-distinct-semiprime premise after the introduction is an internal branch, not a promise on the original input. The introduction refers to [Harvey (2021), Proposition 2.5 and proof of Theorem 1.1](https://arxiv.org/pdf/2010.05450): the necessary bounded-divisor subroutine has stated bit cost, and the preliminary reduction costs $N^{1/6+o(1)}$, including repetitions, with a square remainder handled separately. The large-order branch hypothesis is also checked and charged inside the paper (Proposition 4.7), not supplied as an oracle to Theorem 1.1. Its exact cost claim should not be ported to another machine by appealing only to the polynomial equivalence of the models.

Two independent mathematical clarifications follow. They concern (i) accounting for repeated sizes in the bit-time bound and (ii) the count of indices in the published rounded schedule. They do not change the factoring algorithm, improve its advertised complexity class, or implement any factor-finding subroutine.

## 1. From costs on proper pieces to the original input

Consider a binary multiplication tree with integer labels at least $2$, meaning that the two child labels multiply to the parent label. This is just a model of already given size labels; it does not specify how to produce such a tree. Take fixed $\alpha>0$ and real $\beta,\gamma$, and define a cost envelope
$
       G(x)=x^\alpha(\log x)^\beta(\log\log x)^\gamma,\qquad x\ge3,
$
with any fixed positive value at $x=2$. Logs here and below are natural. Let $N$ denote the label at the root. Uniformly over trees with that root,
$
 \sum_v G(n_v)\ \le\
       \left(\frac{1}{1-2^{-\alpha}}+O_{\alpha,\beta,\gamma}(1/\log N)\right)G(N).
 \tag{1}
$
The leading constant cannot be decreased for this unrestricted size-accounting model, even when charging only internal nodes. For an antichain of nodes (no one an ancestor of another), the corresponding bound is $(1+o(1))G(N)$; if the root is excluded, it is $(2^{-\alpha}+o(1))G(N)$. These antichain constants are also sharp in the model.

To prove (1), choose the path which always follows the larger child. The $j$-th label on the path is at most $N/2^j$. Every subtree off the path starts at a smaller child and so has all labels at most $\sqrt N$. The whole tree has at most $2\log_2N-1$ nodes, since the product of its leaf labels is $N$. Thus all nodes below $\sqrt N$, including off-path nodes, together cost at most $O(\log N\,G(\sqrt N))=o(G(N)/\log N)$, allowing for a finite initial nonmonotone range of $G$. For $0\le j\le \frac12\log_2 N$, elementary expansion of the two logarithmic factors gives
$
 \frac{G(N/2^j)}{G(N)}=2^{-\alpha j}\left(1+O_{\beta,\gamma}\!\left(\frac{j}{\log N}\right)\right);
$
the estimate is uniform, since the log sizes in this range differ by at most a factor two. Sum this geometric bound, using $\sum_{j\ge0}j2^{-\alpha j}<\infty$. For sharpness use the purely synthetic labels $N=2^s$ with internal nodes $2^s,2^{s-1},\dots,2^2$ on one path. For the antichain statements, the product of the selected labels is at most $N$; at most one can exceed $\sqrt N$, and without the root the largest permitted label is at most $N/2$. Charge all smaller labels as before. The singleton consisting of the root or of a child of label $N/2$ shows the respective sharp limits.

In particular the $O(\log N)$ count of preliminary stages in Harvey's proof is sufficient but not sharp as multiplication of a worst-case per-stage budget: for the $N^{1/6}$ times logarithmic envelope, geometric shrinkage already keeps the aggregate within a constant multiple of the original envelope. It remains a lower-order term for the published theorem. The argument does **not** preserve an unmodified leading bound for arbitrary bit-polynomial envelopes. For example, for $G(x)=(\log x)^\beta$, fixed $\beta\ge0$, the same synthetic chain of internal labels on $N=2^s$ costs asymptotically $sG(N)/(\beta+1)$, by the sum of powers. This is why one should keep the size parameter and the exponent regime explicit. All the constants in (1) are for cost envelopes, not for actual running times of any cited routine.

## 2. Exact first-passage laws for the ceiling recurrence

Only the index count in Step 11 of Algorithm 4.3 is at issue here. Abstract it as
$
     x_0=1,\qquad  x_{k+1}=\left\lceil(1+1/m)x_k\right\rceil,
      \qquad T_m(X)=\min\{k:x_k\ge X\},
 \tag{2}
$
where $m\ge2$ may even be real and $X>1$. The source uses integer $m=m_0$, stop threshold $X=\sqrt N$, and a valid upper bound $O(m_0\log N)$ (proof of Proposition 4.4). Equation (2) counts the iterations of that index schedule, not integer lookups, matches, or bit operations. Its integer interval convention is exact: for integer $u$ and real $y$, $u<\lceil y\rceil$ iff $u<y$.

Write $H_j=\sum_{i=1}^j i^{-1}$, $H_0=0$, and let $\gamma_{\mathrm E}$ be Euler's constant. Then the short-scale and long-scale laws are:
$
\begin{split}
 T_m(X)&=mH_j+\frac{X-jm}{j+1}+O(1+\log(1+j)),
         \quad 1<X\le m^2,\quad j=\lfloor X/m\rfloor ;            \tag{3}\\
 T_m(X)\log(1+1/m)
   &=\log(X/m)+\gamma_{\mathrm E}
           +O\!\left(\frac{\log m}{m}+\frac{m}{X}\right),
                            \quad X\ge m .                     \tag{4}
\end{split}
$
The constants in both errors are absolute, with no upper restriction on $X$ in (4). In particular if $m\to\infty$ and $X/m\to\infty$, the additive constant inside the logarithmic scale in (4) is $\gamma_{\mathrm E}$, not zero. At constant $X/m$ the piecewise-linear harmonic profile in (3) gives the correct transition instead.

**Band accounting.** In the real band $((j-1)m,jm]$ the increment $x_{k+1}-x_k$ equals $j$. For $j\le\lfloor m\rfloor$, the iteration visits every such band: the overshoot from the preceding band is at most $j-1<m$, so the next band is reached without skipping it. Let $e_j$ be the overshoot past $jm$ at first strict exit, so $0<e_j\le j$, and put $e_0=1$. Time spent in band $j$ is exactly $(m+e_j-e_{j-1})/j$. Thus time to first strict exit from the first $J$ bands, for $1\le J\le\lfloor m\rfloor$, is
$
       mH_J+\frac{e_J}{J}-1+\sum_{j=1}^{J-1}\frac{e_j}{j(j+1)} .
 \tag{5}
$
In particular the accumulated rounding error is only $O(1+\log J)$; the offsets telescope with decreasing weights, rather than contributing $O(J)$. For a partial final band, the entry overshoot changes its time by at most a constant, since its step is $J+1$ and the overshoot is at most $J$; if it already reaches $X$ the predicted nonnegative partial time is itself at most one. When $X=Jm$ the strict-exit and first-$\ge$ stopping times differ by at most one. For $j=0$ the increment is one until $X$ is reached. These observations give (3), including endpoints.

**Exponential phase matching.** Put $a_m=1+1/m$ and $C_m=\lim_{k\to\infty}x_k/a_m^k$. The existence of this limit and a bounded remainder at fixed $m$ are the classical [Odlyzko–Wilf ceiling-iteration result (1991), Theorem 1 and Proposition 1](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/13435C4851F0CA24F64E08357C9D64F1/S0017089500008272a.pdf/functional-iteration-and-the-josephus-problem.pdf). For completeness, write $x_{k+1}=a_m x_k+r_k$ with $0\le r_k<1$. The sequence normalized by $a_m^k$ is nondecreasing and bounded by the geometric sum of the normalized rounding increments; the tail satisfies
$
                 0\le C_m a_m^k-x_k< m .
 \tag{6}
$
What is needed here is the dependence of this normalization on $m$ near the unit multiplier. Take $J=\lfloor m\rfloor$ and $k$ at strict exit from band $J$. By (5), $k=mH_J+O(1+\log J)$, and $x_k=mJ+O(J)$. Using (6), $m\log a_m=1+O(1/m)$, and $H_J=\log J+\gamma_{\mathrm E}+O(1/J)$, we obtain
$
        \log C_m=\log m-\gamma_{\mathrm E}+O((\log m)/m),
        \qquad C_m=e^{-\gamma_{\mathrm E}}m+O(\log m).
 \tag{7}
$
This is a joint-parameter estimate, not merely the fixed-$m$ asymptotic. Equivalently for the general real ceiling multiplier $a\downarrow1$, its growth constant $c(a)=\lim_k x_k/a^k$ satisfies
$
                 c(a)=\frac{e^{-\gamma_{\mathrm E}}}{a-1}
                         +O\!\left(\log\frac1{a-1}\right).
$
As a corollary, at the Josephus points $a=(m+1)/m$, the right-jump size in Odlyzko–Wilf Proposition 3 is $(a-1)c(a)\to e^{-\gamma_{\mathrm E}}$. This says nothing about their fixed-parameter rounding-distribution conjecture.

Finally $X\le x_{T_m(X)}<a_m X+1$. By (6) the ratio $C_m a_m^{T_m(X)}/X$ is $1+O(m/X+1/m)$; its logarithm has the same bound for $X\ge m$. Substitute (7) to prove (4).

For the actual choices in Proposition 4.7, equations (4.6)–(4.7) and the prime number theorem as used there give $\log m_0=(1/5-1/(30\log 2)+o(1))\log N$. Thus the index loop length alone satisfies
$
      \frac{T_{m_0}(\sqrt N)}{m_0\log N}
                      \longrightarrow \frac3{10}+\frac1{30\log2}.
$
An unrounded geometric schedule starting at $1$ gives the wrong constant on this scale. This refinement of the count does not modify the valid $O(m_0\log N)$ source estimate, and it says nothing about the total bit-time constant or about what other schedule would be correct.

## Checks and scope

Exact rational synthetic checks verified 3,452 normalization/band identities over 14,016 rounded steps and 2,876 threshold fixtures, including noninteger band widths. An independent small enumeration checked 980 already specified multiplication trees and 538,275 weighted antichain comparisons. The proofs are analytic, not empirical. The note audits only the published complexity and the two isolated mathematical accounting problems; it does not propose or test a factoring or recovery procedure.
