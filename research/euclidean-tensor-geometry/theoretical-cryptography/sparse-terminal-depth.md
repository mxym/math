# Sharp terminal-depth transition for products of sparse finite-field matrices

At the terminal depth of a product of \(n\times n\) random matrices over \(\mathbb F_q\), its rank is of order one, and extinction occurs on the scale \(q^n\). For independently sampled entries which are uniform on nonzero values and biased toward zero, the exact sparsity boundary is \(np=\log n\). Above that boundary the terminal rank process is universal. Inside the \(O(1)\) window there is a different, explicit speed. The speed has two equal exponential contributions: direct annihilation of a dense line, and annihilation just after that line takes a low-weight intermediate value.

This is a forward result about specified random matrices. No matrix is inferred from an output, and the result concerns no cryptosystem or implementation.

## 1. Statements and conditions

Fix a finite field \(\mathbb F_q\), \(q\ge2\), and set \(a_0=1-1/q\). A *lazy-uniform* entry with parameter \(p\in[0,a_0]\) is zero with probability \(1-p\), and each of the \(q-1\) nonzero values with probability \(p/(q-1)\). Equivalently it is the mixture
\[
               \rho\delta_0+(1-\rho)U_q,\qquad
                         \rho=1-\frac p{a_0}\in[0,1].
      \tag{1}
\]
Let \(M_1,M_2,\ldots\) be \(n\times n\) matrices with such entries, which are **independent within each new matrix conditional on the past**. More precisely, given the entire history before matrix \(M_j\), its entries have a product law with parameters \(p_{j,ik}\) which may be measurable functions of that history. The deterministic bounds below are uniform in \(j,i,k\) and all permitted histories. Write
\[
        R_n(t)=\operatorname{rank}(M_{\lfloor q^n t\rfloor}\cdots M_1),
            \qquad
        \mathcal T_n=q^{-n}\inf\{j:M_j\cdots M_1=0\}.
\]
For an empty product use the identity. All logarithms in the sparsity conditions are natural.

**Theorem.**

1. **Above the window.** Suppose \(n p_{j,ik}-\log n\ge s_n\) uniformly, for some deterministic \(s_n\to+\infty\). On each fixed interval \(0<\epsilon\le t\le T\), \(R_n\) converges in the Skorokhod \(J_1\) topology to the pure-death process entering from infinity, with transitions
   \[
                      r\longrightarrow r-1,\qquad
                      \lambda_r=[r]_q=\frac{q^r-1}{q-1}.
      \tag{2}
   \]
2. **Inside the window.** Suppose \(n p_{j,ik}-\log n=s+o(1)\) uniformly for a fixed real \(s\). The same convergence holds, but with transition rates
   \[
                  \lambda_r=[r]_q\exp\bigl(2(q-1)e^{-s}\bigr).
      \tag{3}
   \]
3. **Below the window.** Suppose \(n p_{j,ik}-\log n\le-s_n\) uniformly for some \(s_n\to+\infty\). Then \(\mathcal T_n\to0\) in probability and in every fixed positive moment.

In parts 1–2, the extinction time \(\mathcal T_n\) converges in law and all fixed positive moments to \(\sum_{r\ge1} E_r\), with independent \(E_r\) exponential of rate \(\lambda_r\). In particular its Laplace transform is
\[
                         \prod_{r\ge1}\frac{\lambda_r}{\lambda_r+u}
                 \qquad (u\ge0).
      \tag{4}
\]
For any deterministic initial subspace of bounded dimension \(r\), the same conclusions about the rank process in parts 1–2 hold on \([0,T]\) with the pure-death process started at \(r\); the comparison is uniform over that subspace and the allowed histories and future entry laws. This includes the boundary case where the given initial orientation is supported on one coordinate.

## 2. Product domination by Haar, at every sparsity

On a prescribed \(r\)-dimensional input space \(W\), a row of a new matrix restricts to a random linear functional on \(W\). At any character \(v\in W\) its Fourier coefficient is the product of the nonnegative parameters \(\rho_{ik}\) over the support of \(v\). Hence for any linear subspace \(L\) of the row space \(W^*\),
\[
                        \Pr\{\text{row}\in L\}\ge \frac{|L|}{q^r}.
      \tag{5}
\]
This is just finite character orthogonality on the annihilator of \(L\). Expose the \(n\) independent rows of the new matrix, conditional on its input history. When their span has dimension \(d\), its chance of growing at the next row is at most \(1-q^{d-r}\), the uniform row growth probability. The span-count chains can be coupled monotonically: when counts are equal use this probability comparison, and when they differ each increases by at most one. We conclude that the actual rank on \(W\) is stochastically at most the rank of a uniform \(n\times r\) matrix. The uniform rank transition is stochastically nondecreasing in \(r\), by adding columns. Consequently **the entire product rank chain** is dominated by the Haar rank chain under the same initial rank, even when the actual parameters are predictable.

The Haar chance of losing rank at \(r>0\) is
\[
                  1-\prod_{i=0}^{r-1}(1-q^{i-n})\ \ge\ q^{r-1-n}.
      \tag{6}
\]
Let \(\tau_{n,R}\) be the unscaled first time the rank is at most \(R\). For any history, the expected additional time to this event is at most
\[
                         \sum_{r>R}q^{n-r+1}\le C_q q^{n-R}.
      \tag{7}
\]
In particular the scaled time to extinction has an exponentially decaying tail uniformly in \(n\) and the input laws: apply conditional Markov with bound (7) for \(R=0\) in consecutive intervals of a fixed multiple of \(q^n\). This uniform integrability will also justify moment convergence.

For the below-window part, without weakening its conclusion, replace \(s_n\) in the upper bound on \(p\) by \(\min(s_n,\sqrt{\log n})\), still denoted \(s_n\), for sufficiently large \(n\). Given a nonzero vector in any current image, apply a new matrix to it. The supported output coordinates have independent nonzero indicators with probabilities at most \(a_0\). Thus with probability \(1-\exp(-\Omega(n^{1/3}))\) the weight is at most \(a_0 n+n^{2/3}\). If the output is zero, rank has dropped. Otherwise, on the next step its probability of being annihilated is at least
\[
 q^{-n}\bigl(1+(q-1)(1-(\log n-s_n)/(a_0 n))^{a_0 n+n^{2/3}}\bigr)^n
              = q^{-n}\exp\bigl((q-1)e^{s_n}(1+o(1))\bigr).
\]
Here the elementary logarithmic expansion is uniform because of our cap on \(s_n\). Thus, in two steps from any image of positive rank, there is a rank drop with probability at least \(h_n q^{-n}\), for deterministic \(h_n\to\infty\). Start this estimate after reaching rank at most a fixed \(R\). By (7), the scaled expected total time is at most \(C_q q^{-R}+2R/h_n\). Take \(n\to\infty\) and then \(R\to\infty\); the exponential tail above gives the asserted moments.

## 3. Small-weight excursion estimates at and above the window

For the rest of the proof fix a bound \(R\) on the rank; it will be removed in §6. In the critical case let the deterministic lower and upper rates be
\[
             p_\pm=(\log n+s\pm o(1))/n,
\]
with a deterministic sandwich uniform in the permitted histories. Above the window it suffices to use the lower bound \(p_-=(\log n+\min(s_n,\sqrt{\log n}))/n\), and no matching upper bound. In both cases \(p_-=O(\log n/n)\) and \(np_-\ge\log n-O(1)\). Write \(s_- = np_--\log n\). Let
\[
               A=\begin{cases}
                    (q-1)e^{-s},&\text{critical case},\\
                    0,&\text{above the window}.
                  \end{cases}
\]
For a fixed input vector of weight \(w\) (number of nonzero coordinates), (1) gives the conditional law of each output coordinate: it is the mixture with lazy coefficient \(\prod_{k:v_k\ne0}\rho_{ik}\), independently over rows \(i\). In particular its nonzero probability is at least
\[
               u(w)=a_0(1-\rho_-^w),\qquad \rho_-=1-p_-/a_0.
\]
Let \(W'\) be the homogeneous auxiliary weight-chain transition from \(w\), namely \(\operatorname{Bin}(n,u(w))\). This transition is monotone in \(w\), and the actual next weight, conditional on *any* history and any vector of that weight, stochastically dominates it. Thus by successive monotone coupling, the actual probability of reaching zero before a specified upper weight threshold is no larger than for this auxiliary chain. At criticality, the actual one-step probability of zero is at least its homogeneous counterpart at \(p_+\).

Choose a sufficiently small positive constant \(a<a_0\) throughout the proof, and call a vector of weight \(0<w<a n\) *thin*. A subspace is thin if it contains any thin vector, and in particular the zero subspace is not thin. Denote
\[
             N_w=\binom nw(q-1)^w,\qquad
             V_a=\sum_{0\le w<a n}N_w,\qquad
             H_q(x)=-x\log x-(1-x)\log(1-x)+x\log(q-1).
\]
For \(0<a<a_0\), \(V_a\le\exp((H_q(a)+o(1))n)\), by the usual binomial coefficient bound; \(H_q(a)\to0\) as \(a\downarrow0\). We impose \(2H_q(a)<\log q\) and some further fixed smallness conditions below.

### Duration of a thin excursion

For any \(0<\beta<1\) choose small constants \(\theta,\zeta>0\) such that
\((1-\theta+\theta\log\theta)(1-e^{-\zeta})/\zeta>\beta\).
The usual exponential Markov bound for a sum of independent Bernoulli variables of mean at least \(n u(w)\) gives
\[
 \Pr\{W_{\rm next}<\theta n u(w)\}
         \le \exp[-(1-\theta+\theta\log\theta)n u(w)].
      \tag{8}
\]
The case \(p_- w/a_0\le\zeta\) has \(n u(w)\ge (1-e^{-\zeta})n p_- w/\zeta\). Thus, by an arbitrarily small narrowing of the above strict choices and for large \(n\), the failure probability in (8) is at most \(n^{-\beta w}\). On success the weight at least doubles. In the other case \(u(w)\ge a_0(1-e^{-\zeta})\), so by choosing \(a<\theta a_0(1-e^{-\zeta})/2\) it reaches weight \(\ge a n\) on success, with failure probability \(\exp(-\Omega(n))\). Every weight \(\ge a n\) itself lies in the latter case for large \(n\), so stays there on success. Consequently over \(L=\lceil\log_2 n\rceil+2\) steps the chance of failure for each starting nonzero vector is \(O(L n^{-\beta})\), uniformly. Tracking all fewer than \(q^R\) original nonzero vectors shows that within this block, with probability \(1-o(1)\), the image retains its rank and becomes non-thin. Repeating conditional on the past gives expected time at most \(2L\) to become non-thin from any rank \(\le R\). It also proves that a prescribed initial thin image has no rank drop during its initial recovery with probability \(1-o(1)\).

### Exact thin killing mass, including the second step

Let \(g(w)=(1-u(w))^n\) for \(1\le w<a n\), and \(A_w=N_w g(w)\). The auxiliary weight chain gives the probability \(g(w)\) of direct annihilation. Then for fixed \(w\ge1\),
\[
                 A_w\longrightarrow A^w/w!,\qquad
                 \sum_{1\le w<a n} A_w\longrightarrow e^A-1,
      \tag{9}
\]
and the tails in this last summation go to zero uniformly after a fixed cutoff tends to infinity. To see this, for \(w\le n/\log^2 n\), the expansion \(n\log(1-u(w))\le -np_-w+O(n(p_-w)^2)\) has an error bounded by \(Cw\). Hence \(A_w\le C_0^w/w!\), uniform since \(s_-\) is bounded below. For \(n/\log^2 n<w\le \zeta a_0/p_-\), \(nu(w)\ge c w\log n\) for constant \(c>0\), whereas \(\log N_w\le w(2\log\log n+O_q(1))\); the whole sum here is \(o(1)\). For larger \(w<a n\), \(g(w)\le e^{-c' n}\) for a fixed \(c'>0\), so choose \(H_q(a)<c'/2\). The fixed-weight expansion itself is \(A_w\sim (q-1)^w e^{-s_-w}/w!\) for each fixed \(w\). This proves (9), and it also works at \(p_+\) in a finite critical window.

Let \(H(w)\) be the auxiliary probability of hitting zero before ever reaching weight \(\ge a n\), starting at \(w\in\{1,\ldots,\lceil a n\rceil-1\}\). All paths not killing or exiting on the next step pass to another positive thin weight. If \(K(w,v)\) is that substochastic transition and \(\vartheta_w=u(w)/((q-1)(1-u(w)))\le1\), its conjugation by \(g\) has the exact form
\[
                         \widetilde K(w,v)
                        =\frac{K(w,v)g(v)}{g(w)}
                        =A_v\vartheta_w^v .
      \tag{10}
\]
The \(\widetilde K\) row sums are bounded by \(\sum A_v=O(1)\). Take \(B_n\to\infty\) with \(p_-B_n\to0\), for example \(\lfloor\sqrt n/\log n\rfloor\); rows with \(w\le B_n\) have sums \(o(1)\) since \(\vartheta_w=o(1)\), and all rows put \(o(1)\) mass in \(v>B_n\) by (9). It follows that \(\|\widetilde K^2\|_{\infty\to\infty}=o(1)\), by first splitting the intermediate weight at \(B_n\). Also \(\sum_w A_w(\widetilde K1)_w=o(1)\) by the same split of \(w\). Because \(H=\sum_{j\ge0} K^j g\) is the sum of disjoint first-absorption paths, we obtain
\[
           \sum_{1\le w<a n}N_w(H(w)-g(w))
                    =\sum_{j\ge1}\sum_w A_w(\widetilde K^j1)_w=o(1).
      \tag{11}
\]
Indeed the remaining powers after the first are summable with uniformly bounded row sums by the two-step contraction. This is a weighted bound for *all longer paths*, not a per-matrix total-variation estimate. It accommodates \(e^A-1>1\), where a first-step row-sum contraction would fail.

## 4. Rank transition at non-thin checkpoints

Use the process's actual natural filtration, with all allowed predictable parameters. A non-thin rank-\(r\) subspace, \(r\le R\), goes to the next such checkpoint by taking one matrix step and, if the resulting image is thin, waiting until that thin excursion ends. By §3 the duration has expected excess over one at most \(2L\) times the chance of becoming thin, uniformly. All statements below are conditional on the full history at the current checkpoint; the process of ranks itself need not be Markov.

For a current basis of the image, each row of its \(n\times r\) mapped frame is a distribution on \(\mathbb F_q^r\) with every nontrivial Fourier coefficient bounded by \(\rho_-^{a n}\). Thus the pointwise density relative to uniform of the full mapped frame is at most \(\exp(C_R n^{1-\kappa})\) for some \(\kappa>0\) depending on \(a,q\), for example \(\kappa=a/(2a_0)\) for all large \(n\). This follows from Fourier inversion at each row and multiplication over independent rows. The same bound applies to the outputs of one nonzero vector or of a pair of distinct projective lines. For independent lines, their two output vectors are uniform on the product of two independent uniform values *in the Haar comparison*. The actual density bound holds because every nonzero linear combination of the line representatives lies in the input subspace and is non-thin.

Choose \(0<\tau<\kappa/2\), and call a non-thin image *balanced* if every nonzero word has weight within \(n^{1-\tau}\) of \(a_0 n\). At a balanced checkpoint the row Fourier bound instead is \(O_R(1/n)\), since
\[
 n\rho_-^{a_0 n+O(n^{1-\tau})}
                   =\exp(-s_-+o(1)).
\]
The entire conditional density relative to uniform is then bounded by a constant \(C_R\). Moreover, for each fixed nonzero current vector \(v\) and each output \(y\) of fixed weight, uniformly in choices of all their coordinates and all balanced histories,
\[
                           q^n\Pr\{Mv=y\}\longrightarrow e^A .
      \tag{12}
\]
In the finite window each row has lazy coefficient \(n^{-1}e^{-s}(1+o(1))\) uniformly, by the two bounds on entry probabilities and the weight of \(v\). The \(n-w(y)\) zero positions contribute factors \(1+(q-1)n^{-1}e^{-s}(1+o(1))\) to the likelihood ratio; the remaining, finitely many, contribute \(1-n^{-1}e^{-s}(1+o(1))\). Above the window all lazy coefficients are \(o(1/n)\), giving (12) with \(A=0\) (in fact then uniformly for all \(y\)).

Here are explicit error controls for using individual projective lines to compute the rank transition. With a fixed rank bound \(R\), the chance that in the first matrix step two distinct lines map to weight \(<a n\), **including zero**, is at most \(C_R q^{-2n}V_a^2 \exp(C_R n^{1-\kappa})\), by the preceding two-vector density bound. This is \(o(q^{-n})\). A rank loss of two or more on that step, or rank loss combined with a nonzero thin output, is included in this exception. If there is a single nonzero thin output line and no direct loss, track all its other initial lines until the end of the excursion. While those other lines remain non-thin, the per-step probability that any of them becomes thin or zero is at most \(C_R q^{-n}V_a\exp(C_R n^{1-\kappa})\); this bound uses their individual weight, not the minimum weight of the full image. Stop at the first such event or the end of the excursion. By the duration bound of §3 and the conditional probability \(C_R q^{-n}V_a\exp(C_R n^{1-\kappa})\) of beginning such an excursion, the unconditional probability of this additional exception per checkpoint is at most \(C_R L q^{-2n}V_a^2\exp(2C_R n^{1-\kappa})=o(q^{-n})\). These bounds also apply to unbalanced but non-thin checkpoints.

Off the exceptional paths, exactly one rank level is lost if either a line dies on the first step, or a single thin intermediate line dies before it grows above the thin threshold. The latter probability for a given starting image of that line is squeezed from above by \(H(w)\) and, in a finite window, from below by \(g_+(w)=(1-a_0(1-(1-p_+/a_0)^w))^n\). The sandwich holds uniformly even if future entry probabilities depend on the whole history. Equivalently one can compute the hypothetical death events for each line, ignoring how the other lines evolve; outside the just-bounded exceptions they agree with the first rank loss in the next checkpoint transition. The single-line sums therefore have error \(o(q^{-n})\), with at most \(C_R\) lines involved.

For a balanced input, direct death contributes \(q^{-n}e^A(1+o(1))\) per line by (12). The contribution from a nonzero thin image is \(q^{-n}(e^A(e^A-1)+o(1))\): for fixed target weight use (12), and for the tail use the pointwise bounded density, the tight masses in (9), and (11). The upper and lower bounds match in the finite window by using (9) at both endpoints; above the window their common limit is zero, by (9) at \(A=0\) and (11). Thus the **conditional checkpoint transition** uniformly satisfies
\[
 \Pr\{r\longrightarrow r-1\}
             =q^{-n}[r]_q e^{2A}+o(q^{-n}),\qquad
 \Pr\{r\longrightarrow \le r-2\}=o(q^{-n})
                  \quad\text{on balanced checkpoints}.
      \tag{13}
\]
For any non-thin checkpoint (without balance), the weaker bound on either type of loss is \(q^{-n}\exp(C_R' n^{1-\kappa})\). This follows from the pointwise subexponential density bound, \(\sum N_w H(w)=O(1)\), and the same exceptional-path estimates. A zero rank has no possible loss and is regarded as balanced.

As a check on the mechanism, in the homogeneous critical model a single fresh uniform nonzero direction, unrelated to any previous product, dies with scaled probability tending to \(2e^A-1\), not \(e^{2A}\). In that case the scaled probability is \(q^n/(q^n-1)\) times \(\sum_{w\ge1}N_w g(w)\), with \(g(w)=(1-u(w))^n\) extended to all weights at the homogeneous rate. The thin weights contribute \(e^A-1\) by (9); for weights \(\ge a n\), balance gives \(e^A\) and the unbalanced contribution is negligible by the binomial tail and the non-thin subexponential likelihood bound. In the evolving product the positive thin intermediate values are already overrepresented by \(e^A\) on the previous step, which explains the difference.

## 5. Bounded-rank process convergence

The difficulty in applying (13) is that there are order \(q^n\) steps, so plain pointwise convergence of row laws would not suffice. Here the exceptional and non-balanced states pay only their actual rare rank-changing probability.

Conditional on any non-thin checkpoint, the probability that the next such checkpoint is unbalanced is at most
\[
 d_n=\exp(-c n^{1-2\tau}+C_R n^{1-\kappa})
                 + C_R q^{-n}V_a\exp(C_R n^{1-\kappa}).
      \tag{14}
\]
Indeed an immediate non-thin but unbalanced image contains a vector outside the balanced weight interval. Relative to the uniform scalar-output law, the probability for each of its line representatives is at most the density bound times the binomial concentration estimate \(\exp(-c n^{1-2\tau})\), by Chernoff or Hoeffding. A thin excursion contributes at most its entrance probability. Since \(2\tau<\kappa\), (14) goes to zero faster than \(\exp(-C n^{1-\kappa})\) for every fixed \(C\). Among the first \(\lfloor Tq^n\rfloor\) checkpoints, the expected number of unbalanced ones is at most \(1+Tq^n d_n\).

Compare the checkpoint ranks to the chain making a single downward jump from \(r\) with probability \(q^{-n}[r]_q e^{2A}\) each step, and otherwise staying put. These are valid probabilities for all large \(n\) on ranks \(\le R\). Use conditional maximal coupling of the next ranks whenever the two current ranks agree. The total chance of a mismatch over the horizon from balanced checkpoints is \(o(q^n q^{-n})=o(1)\), by (13). From unbalanced checkpoints it is bounded by \((1+Tq^n d_n)q^{-n}\exp(C_R' n^{1-\kappa})=o(1)\) by the weaker bound and (14). The initial recovery, if required, changes the bounded-rank initial state with probability \(o(1)\) as proved in §3. This coupling uses no Markov property of the original ranks, only conditional laws on the full history. The comparison-chain holding times at visited ranks are independent geometric variables, which, divided by \(q^n\), converge to independent exponentials of rates \([r]_q e^{2A}\).

It remains to restore the original time. Conditional on the start of each macro-step, its extra duration has expectation at most \(2L C_R q^{-n}V_a\exp(C_R n^{1-\kappa})\), by §3 and the one-vector bound. Thus over \(\lfloor Tq^n\rfloor\) macro-steps the extra duration is \(o_{\mathbb P}(q^n)\), as is the initial bounded-rank recovery. On coupling success there is at most one rank jump in each macro-step; its true time differs from the corresponding unit-step index by at most the total discarded time plus one. The finite number of jump times therefore converges jointly with no merging or endpoint atoms in the limiting exponential chain, which yields the claimed \(J_1\) convergence. The argument is uniform over the starting image and history. The same estimates apply to any deterministic shift of the original time origin because all parameter bounds are uniform.

## 6. Entrance from infinity and extinction

For rates \(\lambda_r=[r]_q e^{2A}\), let \(E_r\) be independent exponentials of those rates. Since \(\sum_r\lambda_r^{-1}<\infty\), the time to enter rank \(r\) from infinity is \(\sum_{j>r} E_j\); it decreases to zero as \(r\to\infty\). These arrival times and their holding increments define a path for every positive time, with absorption at \(\sum_{j\ge1}E_j\). A chain started at rank \(R\) converges at positive times to this entrance process as \(R\to\infty\), by using the same exponentials and shifting all arrival times by \(\sum_{j>R}E_j\). Arrival times at any finite rank have continuous laws.

For a lower comparison of the full \(n\)-dimensional process, trace any fixed \(R\)-dimensional subspace of the initial image through the same matrices. Its image rank is pointwise at most the actual rank and its path converges to the chain started at \(R\), by §5. For an upper comparison at time \(t>\eta>0\), with probability at least \(1-C_q q^{-R}/\eta+o(1)\) the actual rank at time \(\eta\) is already at most \(R\), by (7). Enlarge that image to an \(R\)-dimensional subspace at that time and trace it through the subsequent matrices. Its rank dominates the original. Conditional on the history its future path converges uniformly to the chain started at \(R\). Taking \(n\to\infty\), \(R\to\infty\), and then \(\eta\downarrow0\), the two comparisons give the entrance process's rank law at each positive time. The continuity of all finite-rank arrival times justifies the last limit.

At any positive start time \(\epsilon\) the actual ranks are tight by (7) and their laws converge as above. Conditional on the image and history there, apply §5 on the event of rank at most a fixed \(R\), then let \(R\) increase. This gives the path convergence on \([\epsilon,T]\) (one may shift from the nearest discrete start index by at most \(q^{-n}\)). The first hitting time of rank zero has distribution function \(\Pr\{R_n(t)=0\}\), so marginal convergence and continuity of the entrance extinction time prove its law convergence. The tail obtained in §2 gives uniform integrability of every fixed positive moment, and independence of the limit holding times gives (4). This completes the proof.

## 7. Literature and exact scope

[Van Peski, *Local limits in \(p\)-adic random matrix theory*, Theorem 1.2](https://arxiv.org/abs/2310.12275) gives much finer \(p\)-adic singular-number statistics for Haar matrices when the number of factors \(s_n\) and \(n-\log_p s_n\) both tend to infinity. Its stated regime excludes the terminal scale \(s_n\asymp p^n\) with bounded residual rank. [Nguyen and Van Peski, *Rank fluctuations of matrix products and a moment method for growing groups*](https://arxiv.org/abs/2409.03099v2), Theorem 1.1, prove universality for much shorter products of nonuniform iid-entry matrices, at most \(\exp((\log n)^{1-\varepsilon})\) up to a constant factor, via growing-group moments. The sparsity location \(np=\log n\) itself is classical for one-matrix rank in the lazy model [Blömer–Karp–Welzl](https://people.inf.ethz.ch/emo/PublFiles/RankSparseRandMatr_RSA10_97.pdf); [Lee](https://doi.org/10.1112/plms.70227) proves one-matrix upper universality in the more general balanced-entry class. Neither one-matrix result provides a terminal product process or its window speed. At the terminal scale, the scalar Haar pure-death comparison follows directly from the classical finite-field rank count. The additions here are the sharp lazy-uniform sparsity window, explicit critical rate multiplier, control of predictable heterogeneous probabilities, and the weight-excursion argument comparing actual dynamics after exponentially many steps. We do not claim a terminal limit for arbitrary mean-biased nonuniform entries with merely a balanced one-coordinate law. For \(q=2\) these statements apply directly to Bernoulli entries in the allowed parameter range.

## Exact replay

Run `node verify-sparse-terminal-depth.js`. The verifier uses exact rational arithmetic on finite instances: 252 thin-absorption systems, 1668 entrywise kernel conjugations, and 1008 weighted path identities. It also checks 6614 direct word probabilities, 594 row-span probabilities for heterogeneous supplied entry distributions, and 225 exact rank stochastic-domination comparisons. These are finite mechanism checks; the scaling limit and rate multiplier are proved by the uniform estimates above, not by simulating exponentially long products.
