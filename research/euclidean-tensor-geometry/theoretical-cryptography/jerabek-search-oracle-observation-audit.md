# Any valid oracle answer versus a bounded-observation answer

This is a scope audit of [Jeřábek, *Integer factoring and modular square roots*, arXiv:1207.5220v3](https://arxiv.org/pdf/1207.5220v3), together with an exact information bound in a finite label model. It does not supply an implementation of a search oracle, a reduction to ordinary polynomial time, or a factorization or recovery procedure.

## 1. What the source reductions promise

The definitions in §2 of the inspected version fix the input $x$, then take probability over the reduction's random bits. A good tape must work for **every valid solution** of the resulting search query; in the adaptive definition every sound run on that tape must work. Thus the existential output guaranteed by a total search problem is not a random answer sampled independently of the reduction's private tape. A bound for some independently implemented oracle need not imply a bound in this stronger model, as the paper expressly notes after Lemma 3.3.

Theorem 3.7 gives unconditional controlled-error randomized many-one reductions of both the one-proper-divisor problem and complete prime factorization to PPA. The one-divisor problem is also reducible in that sense to PWPP; the full problem is stated with $\mathrm{FP}^{\mathrm{PWPP}}$ on the right. These are reductions to total search classes or specified oracle computations, not ordinary classical bit-polynomial solvers. The deterministic statements in Theorem 3.8 instead assume the paper's $\mathrm{GRH}_q$ for quadratic Dirichlet characters and still retain the indicated search-class interfaces. None of these statements is an average over integers or a claim that a randomized reduction works on every tape.

In the particular discussion after Lemma 3.3, a public square label does not specify the original square-root label. On odd moduli, among unit roots of a fixed attainable square, there are $2^{d-1}$ classes up to a simultaneous negation, where $d$ is the number of distinct prime divisors. This follows because each odd prime-power component has two unit roots, independently under the Chinese remainder theorem. For an original uniform unit the class is uniform conditional on the public square. If the answer only sees the public square and independent randomness, its matching probability is therefore $2^{1-d}$. If arbitrary choices from the valid fibre are permitted with full access to the original class, that probability can be one. These are different quantifiers, not different bounds for the same oracle model.

## 2. Exact joint alphabet and information constraint

Abstract away the modular problem. Let $Y$ be finite public information and, conditional on $Y=y$, let the original label $X$ be uniform on a specified set $F_y$ of size $t_y\ge1$. A response rule also sees an observation $S$ with at most $M$ possible values for each $y$. It makes one label guess in $F_y$; any private coins used in guessing are conditionally independent of $X$ given $(Y,S)$. Suppose the index budget is imposed together with a separate information budget $I(X;S\mid Y)\le I_0$, measured in bits. This is a one-use finite observation model, not a claim about what side information any concrete system provides.

For a fixed fibre with size $t$, put $m=\min(M,t)$ and $u=m/t$. For match probability $P\in[1/t,m/t]$, the exact minimum information among the allowed observation laws and response rules is
$$
                  u\,D_2(P/u\ \Vert\ 1/m),
\tag{1}
$$
when $m\ge2$. Here $D_2(s\Vert b)$ is the binary relative entropy $s\log_2(s/b)+(1-s)\log_2((1-s)/(1-b))$, with endpoint limits. If $m=1$ the optimum match probability is $1/t$ with no information. The model is about matching the original label, so the probability of a *different* label is one minus the match probability. In particular a fixed small alphabet may prevent a rule from matching with certainty even if its information budget is unrestricted.

For the converse under a budget, a deterministic rule choosing a posterior mode is at least as successful as any randomized rule on the same $(Y,S)$. Fix a fibre, and pad the range of its deterministic guesses $G$ to a set $A$ of $m$ labels. Let $B=1_{\{X\in A\}}$. The match event requires $B=1$, so $P=u\,\Pr(G=X\mid B=1)$. Also
$$
 I(X;S)\ \ge\ I(X;G)
       =I(B;G)+I(X;G\mid B)
       \ \ge\ u I(X;G\mid B=1).
$$
The joint law of $(X,G)$ conditional on $B=1$ and the product of its marginals differ by the latter relative entropy. Under the product law $X$ is uniform on $A$ and $G$ belongs to $A$, so the reference match probability is exactly $1/m$. Apply data processing for relative entropy to the match indicator to obtain (1). This proves the lower bound also for a randomized original rule achieving $P\ge1/t$: deterministic posterior guessing can only increase $P$, and the right side is increasing on that interval.

For attainability, on the abstract labels fix any $m$-set $A$, and let the observation be the guess itself in $A$. For $X\in A$ put probability $s=P/u$ on its matching label and spread the rest equally over the other $m-1$ labels. For $X\notin A$ take the guess uniform in $A$. In both cases the unconditional guess given the value of $B$ is uniform, so $I(B;G)=0$, and the guess is independent of $X$ in the outside case. On the inside case the relative entropy reduces exactly to the binary match divergence. This is a finite joint law exhibiting equality, not a computational method for acquiring an observation.

When $M\ge t$, (1) is the usual uniform-source Hamming case with unrestricted reproduction alphabet, an instance of the information minimization in [Shannon's fidelity-criterion paper](https://gwern.net/doc/cs/algorithm/information/1959-shannon.pdf). The additional restriction and the two budgets matter here: a one-bit observation, for instance, can match a uniform $t=8$ source with probability at most $1/4$ even with no information budget beyond its alphabet bound. In that example, with information budget $\tfrac14 D_2(3/4\Vert1/2)$, the optimum is exactly $3/16$, not $1/4$.

## 3. Unequal public fibres and a shared mean budget

Write $\pi_y=\Pr(Y=y)$, $m_y=\min(M,t_y)$, $u_y=m_y/t_y$. The optimum in the finite public model is obtained by maximizing $\sum_y\pi_y u_y s_y$ subject to
$$
 \sum_{y:m_y\ge2}\pi_y u_yD_2(s_y\Vert 1/m_y)\le I_0,
 \qquad 1/m_y\le s_y\le1 ;
\tag{2}
$$
put $s_y=1$ when $m_y=1$. This follows by conditioning the preceding converse and construction on $Y$. There is no loss from restricting to match at least $1/t_y$ in each fibre for a budget optimization: a branch with lower match can be replaced by an independent guess. The law can use the same $M$ observation symbols in different fibres since $y$ is public.

At budget zero the optimum is $\sum_y\pi_y/t_y$. For budget at least $I_{\max}=\sum_y\pi_y u_y\log_2 m_y$ it is $\sum_y\pi_y u_y$. Between these endpoints there is a common tilt $z>1$ such that
$$
                          s_y=\frac{z}{z+m_y-1}
\tag{3}
$$
and (2) is tight. The cost of (3) is continuous and strictly increasing from zero to $I_{\max}$ when some positive-weight fibre has $m_y\ge2$, so this $z$ is unique. For optimality, the derivative of $D_2(s\Vert1/m_y)$ at the given $s_y$ is $\log_2 z$, the same across fibres. The convex tangent bound summed with the weights $\pi_y u_y$ shows that any higher match total has strictly larger cost. This proves (3) without interchanging a worst-fibre requirement with an average information budget. If $I_{\max}=0$, the two endpoints coincide.

For example, let two equiprobable fibres have $t_1=2,t_2=5$ and let $M=3$. At the budget defined by $z=3$, the conditional inside-match rates are $3/4,3/5$, and the overall optimum is $111/200$. This is not an allocation of equal conditional information to each fibre.

## 4. Checks and limits

Exact finite checks enumerated 9,417 rational observation channels, verifying the bound by comparing products of rationals after clearing denominators in the logarithmic coefficients. Fifteen finite equality fixtures and the heterogeneous $111/200$ example were also checked. The labels in these checks were finite abstract symbols, not residues of an unknown integer or observations from a system.

The source's quantifier over all valid oracle answers corresponds to **no** assumption of the stated observation cap or information bound. Neither a per-fibre alphabet bound nor an average mutual-information budget follows from a search relation or from polynomial verifier size. The formulas give a mathematical boundary between response models, not a new reduction, a probability guarantee about a real oracle, or any statement about forming or using factorization queries.
