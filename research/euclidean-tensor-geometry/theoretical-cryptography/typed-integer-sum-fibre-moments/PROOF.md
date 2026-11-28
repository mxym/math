# Full fibre moment exponents for typed integer sums

This note considers abstract finite-alphabet integer observations. It complements a typical logarithmic fibre law by giving the exact annealed moment exponent for every fixed real order in \([-1,\infty)\). For fixed composition the exponent is linear in the order; its left endpoint is the Bayes success exponent and is sharp. With random composition the exponent is a type variational problem, reduces to a finite maximum of conditional Rényi expressions at positive orders, and yields a right-tail large-deviation rate, which can have an interior jump.

## 1. Statement and notation

Let \(S\) be a nonempty fixed finite subset of \(\mathbb Z^d\), with no repeated symbols. All entropies and logarithms are natural. Put \(\mathcal L=\{\operatorname{span}_{\mathbb R} E:E\subseteq (S-S)\setminus\{0\}\}\), including \(0\). For \(U\in\mathcal L\), \(x\in S^n\), and an \(m\)-by-\(n\) binary matrix \(A\), define
\[
 Z_U(A,x)=\big|\{y\in S^n:\operatorname{type}(y)=\operatorname{type}(x),
                  Ay=Ax,\ y_i-x_i\in U\ \forall i\}\big|.
\]
Each row uses the same scalar coefficients on the \(d\) coordinates of the letters. The probability space is the independent matrix and word; \(Z_U\ge1\) includes the planted word. Let the entries of \(A\) be independent Bernoulli of mean \(\theta_n\in(0,1)\), let \(\tau_n=\min(\theta_n,1-\theta_n)\), assume \(\log(n\tau_n)/\log n\to\gamma\in(0,1]\), and assume
\[
  c_n=m_n\log(n\tau_n)/n\longrightarrow c\in[0,\infty).
\]
Fix \(U\). Given a probability \(q\) on \(S\), write \(\pi_V(a)=a+V\) and set
\[
 h_q(V)=H_q(X\mid\pi_V X),\quad f_{q,c}(V)=h_q(V)-(c/2)\dim V,\quad
 \Phi_q=\Phi_{q,c}(U)=\max_{V\in\mathcal L,\ V\subseteq U}f_{q,c}(V).
\]
The term \(V=0\) gives \(\Phi_q\ge0\).

**Theorem 1 (fixed composition and Bayes endpoint).** If \(X\) is uniform of type \(q_n\), then for every fixed real \(\rho\ge-1\),
\[
           \frac1n\log\mathbb E Z_U(A,X)^\rho
           =\rho\,\Phi_{q_n,c}(U)+o(1),                                  \tag{1}
\]
uniformly over all \(n\)-types \(q_n\). This includes compositions with vanishing letters. At \(\rho=-1\), the expectation is the optimal exact Bayes success probability given \(A,AX,\operatorname{type}(X),\pi_U X\). The interval of orders in (1) cannot be extended uniformly to any \(\rho<-1\). Also, for every \(\epsilon>0\),
\[
  \limsup_n \frac1n\log\sup_{q_n}
       \Pr\big(\log Z_U/n\ge\Phi_{q_n,c}(U)+\epsilon\big)=-\infty.         \tag{2}
\]
The lower side obeys \(\Pr(\log Z_U/n\le t)\le \exp(n[t-\Phi_{q_n,c}(U)+o(1)])\), besides the trivial bound one.

**Theorem 2 (random composition).** Instead let \(X\) be i.i.d. with one-letter law \(p\), with its type used in the definition of \(Z_U\). Set \(S_p=\operatorname{supp}(p)\). For \(\rho\ge-1\),
\[
 G(\rho):=\lim_n \frac1n\log\mathbb E Z_U^\rho
    =\max_{q\in\Delta(S_p)}\{\rho\,\Phi_q-D(q\|p)\}.                     \tag{3}
\]
For \(\rho>0\) this has the explicit finite form
\[
 G(\rho)=\max_{\substack{V\in\mathcal L\\V\subseteq U}}
   \left\{\log\sum_{C\in S_p/V}
      \left(\sum_{a\in C}p_a^{1/(1+\rho)}\right)^{1+\rho}
                -\frac{\rho c}{2}\dim V\right\}.                        \tag{4}
\]
Here \(S_p/V\) means the nonempty coset classes on \(S_p\). At \(\rho=-1\) the rate is likewise the optimal Bayes success exponent without revealing the type.

Write \(Y_n=n^{-1}\log Z_U\), and define
\[
 I_{\ge}(x)=\inf_{\Phi_q\ge x}D(q\|p),\qquad
 I_{>}(x)=\inf_{\Phi_q>x}D(q\|p),                                       \tag{5}
\]
where \(q\in\Delta(S_p)\) and \(\inf\varnothing=\infty\). Then
\[
 -I_{>}(x)\le \liminf_n \frac1n\log\Pr(Y_n\ge x)
        \le \limsup_n\frac1n\log\Pr(Y_n\ge x)\le -I_{\ge}(x).             \tag{6}
\]
In particular the limit is \(-I_{\ge}(x)\) outside the finite set of possible walls
\[
 \left\{\log\!\max_{C\in S_p/V}|C|-\frac c2\dim V:
          V\in\mathcal L,\ V\subseteq U\right\}.                        \tag{7}
\]
The side bounds in (6) refer to the right tail, not a full large-deviation principle for both tails. They may differ at a wall. Section 5 gives an explicit interior jump.

We use the pinned predecessor's typical law: for every sequence of fixed types \(q_n\to q\), \(n^{-1}\log Z_U\to\Phi_q\) in probability under the present Bernoulli hypotheses. See [UPSTREAM](UPSTREAM.md) for the fixed source. Since \(\Phi_q\) is continuous in \(q\) and the simplex is compact, the statement around \(\Phi_{q_n,c}(U)\) is uniform over all \(n\)-types. In detail, any failure of uniformity gives a subsequence of offending types, then a further convergent subsequence, a contradiction to the same law and continuity. The typical law suffices for the lower exponential bound on every moment in (1), by restricting to \(|Y_n-\Phi_{q_n,c}(U)|\le\epsilon\), and letting \(\epsilon\downarrow0\). It does not supply the upper exponential bound; we prove that separately on each side of zero.

## 2. Positive orders: sequential projection of the simultaneous difference span

Fix a positive integer \(k\), and let \(x\) be any word of the given type \(q_n\). The power \(Z_U^k\) counts ordered \(k\)-tuples \(y^{(1)},\ldots,y^{(k)}\) with replacement, each in the same fibre. At every coordinate make the joint difference vector
\[
 z_i=(y_i^{(1)}-x_i,\ldots,y_i^{(k)}-x_i)\in(\mathbb R^d)^k .
\]
Let \(b=\max(1,\lfloor n/(\log n)^2\rfloor)\) for large \(n\). Let \(W\subseteq U^k\) be the span of those nonzero values of \(z_i\) occurring at least \(b\) times. At most \((|S-S|^k-1)b=o(n)\) coordinates have \(z_i\notin W\); all possible \(W\)'s come from a fixed finite vector set for each fixed \(k\). If \(W\) has dimension \(r\), select \(r\) independent frequent values and disjoint groups of \(b\) occurrences of each. Revealing other positions of a row leaves a sum of these \(r\) independent directions with independent \(\operatorname{Bin}(b,\theta_n)\) coefficients. At most one tuple of counts can hit the target. The largest binomial atom is \(O((b\tau_n)^{-1/2})\), for instance by Fourier inversion and the bound
\[
 |1-\theta+\theta e^{it}|^b
 \le \exp[-2b\theta(1-\theta)\sin^2(t/2)] .
\]
Thus the probability that all \(k\) words match every row is at most
\[
                \exp[-n(c/2)\dim W+o(n)],                              \tag{8}
\]
uniformly in the tuple. The \(r=0\) formula uses the trivial bound one. The error is uniform because \(k,S\) are fixed, \(m=O(n/\log n)\), and \(\log(b\tau_n)=\log(n\tau_n)-O(\log\log n)\).

Let \(W_j\) be the projection of \(W\) to its first \(j\) coordinates, with \(W_0=0\). Define the last-coordinate kernel space
\[
 V_j=\{v\in U:(0,\ldots,0,v)\in W_j\},\qquad
 \widetilde V_j=\operatorname{span}((S-S)\cap V_j).
\]
The kernel of \(W_j\to W_{j-1}\) identifies with \(V_j\). Therefore \(\sum_{j=1}^k\dim V_j=\dim W\), and each \(\widetilde V_j\in\mathcal L\cap[0,U]\) has dimension at most \(\dim V_j\). On the alphabet the partitions from \(V_j\) and \(\widetilde V_j\) agree: their pairs of equal cosets are exactly the pairs with a difference in \(V_j\). It is not necessary that \(V_j\) itself be generated by alphabet differences.

For rigorously counting a given joint empirical law, regard \(X_0,Y_1,\ldots,Y_k\) as its random letters at a uniform coordinate. Let \(B\) be the event that the joint difference at this coordinate is in \(W\), with failure probability \(\delta_n\le(|S-S|^k-1)b/n=o(1)\). Given \(X_0,Y_1,\ldots,Y_{j-1}\) and \(B=1\), all possible \(Y_j\)'s have the same \(V_j\) coset: any two allowed prefixes of \(W_j\) sharing their first \(j-1\) components differ by a vector of \(V_j\) in the last component. Thus
\[
 H(\pi_{V_j}Y_j\mid X_0,Y_{<j})\le H_{\rm bin}(\delta_n)+\delta_n\log |S|.
\]
This follows by first supplying \(B\); if \(B=0\), specify the quotient label at budget \(\log |S|\). Dropping conditioning on \(X_0,Y_{<j}\) after supplying \(\pi_{V_j}Y_j\) gives
\[
 H(Y_j\mid X_0,Y_{<j})\le h_{q_n}(\widetilde V_j)+o(1),
\]
since the \(j\)-th marginal has exactly the fixed type. Counting by multinomials separately within each symbol of the fixed word \(x\), the number of ordered tuples with this law is at most \(\exp(nH(Y_1,\ldots,Y_k\mid X_0))\). There are at most \((n+1)^{|S|^{k+1}}\) laws. Combining the conditional-entropy chain rule with (8) gives for every such law the expected contribution at most
\[
 \exp\!\left(n\sum_{j=1}^k[h_{q_n}(\widetilde V_j)-(c/2)\dim V_j]+o(n)\right)
                \le \exp(n k\Phi_{q_n,c}(U)+o(n)).
\]
All constants and errors are uniform in \(x\) and the type; the polynomial number of laws only changes \(o(n)\). This proves the positive integer moment upper bound. For \(\rho>0\) choose an integer \(k\ge\rho\) and apply monotonicity of \(L^p\) norms, so \(\mathbb E Z^\rho\le(\mathbb E Z^k)^{\rho/k}\). This and the typical lower bound prove (1) in this range. For (2) use the \(k\)-th moment with Markov to get exponent at most \(-k\epsilon\) for every fixed \(k\). No approximation uniform in growing \(k\) is required.

## 3. Negative orders: a whole-output budget at the correct exponential scale

The typical proof's union of widened single-row boxes by itself does not suffice for negative moments at speed \(n\). Use instead a global \(\ell^1\) budget in **unconditioned** Bernoulli rows. For any fixed word \(x\) of type \(q_n\), the center of a row output is
\(\mu_n=\theta_n\sum_i x_i\), the same for all words of that type. Put \(\sigma_n=\sqrt{n\tau_n}\). For each fixed sign vector \(\epsilon\in\{-1,1\}^d\) and any row \(R\), set
\[
 X_i'=(A_{Ri}-\theta_n)\,\epsilon\cdot x_i/\sigma_n .
\]
These centered independent scalars satisfy uniform bounds \(|X_i'|\le C_{S,d}\) for large \(n\), and \(\sum_i\mathbb E(X_i')^2\le C_{S,d}^2\). Using \(e^z\le 1+z+\tfrac12 e^C z^2\) for \(|z|\le C\), multiplication yields \(\mathbb E\exp(\sum_i X_i')\le C'\), independent of type, \(n\), and the signs. Because \(\exp(\|u\|_1)=\max_{\epsilon}e^{\epsilon\cdot u}\le\sum_\epsilon e^{\epsilon\cdot u}\), the standardized row norm has an exponential moment bounded by a constant \(C''\). Independence between rows gives
\[
 \Pr_A\left(\sum_{R=1}^m\|(Ax)_R-\mu_n\|_1>\sigma_n n\,g_n\right)
      \le (C'')^m e^{-n g_n}=\exp[-\omega(n)],                           \tag{9}
\]
uniformly in \(x\), with \(g_n=\log\log(n+e^e)\). This remains true after sampling \(X\); it is not an independence assertion conditional on a quotient and a fixed matrix.

Fix \(V\in\mathcal L\) with \(V\subseteq U\) and \(r=\dim V\). For a fixed matrix, fix also the entire word of coordinatewise \(V\) cosets and the type. Then each row's observation lies in a single affine \(V\)-coset. Projecting to \(r\) ambient coordinates with injective restriction on \(V\) preserves all distinctions among observations conditional on these data. If \(t=rm\ge1\), the good outputs from (9) have integers in those \(t\) coordinates in an \(\ell^1\) ball of radius \(R_n=\sigma_n n g_n\) around the corresponding real centers. For any center, their total number is at most
\[
 B_n=2^t\binom{\lfloor R_n+t\rfloor+t}{t}.
\]
Indeed move the center coordinatewise to its integer floor at \(\ell^1\) cost less than \(t\), count the nonnegative absolute coordinate sums up to the integer radius, and allow all \(2^t\) signs. If \(t=0\) take \(B_n=1\). The standard binomial bound and \(t=O(n/\log n)\) give uniformly
\[
 \log B_n\le t\log\sigma_n+o(n)=n(c/2)r+o(n),                            \tag{10}
\]
since \(t\log(n/t)=O(n\log\log n/\log n)\) on this range, \(\sigma_n\ge1\), and \(t\log g_n=o(n)\). This counts good outputs only. The bad contribution is nevertheless negligible at every fixed exponential rate by (9).

Conditional on the type and the \(V\)-quotient word, \(X\) is uniform in a stratum of cardinality \(T=\exp(n h_{q_n}(V)+O_{|S|}(\log(n+1)))\), a product of multinomial classes; this is uniform in the compatible quotient word. For the fixed design \(A\) let \(z_o\) be the number of words in the stratum giving output \(o\). For \(0<s\le1\) the conditional expectation over good outputs satisfies
\[
 T^{-1}\sum_{\mathrm{good}\ o:\ z_o>0} z_o^{\,1-s}\le (B_n/T)^s .
\]
For \(s<1\) this is the power-mean inequality with \(\sum_o z_o\le T\); for \(s=1\) it just counts nonempty good outputs. The left side equals \(\mathbb E[Z_V^{-s};\mathrm{good}\mid A,\pi_V X,\operatorname{type}(X)]\). As \(Z_U\ge Z_V\ge1\), the bad contribution for \(Z_U^{-s}\) is at most (9) after averaging. Use (10) and maximize \(f_{q_n,c}(V)\) over \(V\subseteq U\) in the resulting bound. This proves the upper rate \(-s\Phi_{q_n,c}(U)\) in (1). The case \(\rho=0\) is tautological. Markov applied to \(Z_U^{-1}\) gives the claimed lower-tail inequality.

For fixed composition the conditional posterior given \(A,AX,\operatorname{type}(X),\pi_U X\) is uniform in the actual fibre, so its largest atom is exactly \(1/Z_U\). Its expectation is optimal Bayes success, with no requirement of an efficient decision rule. Sharpness beyond order \(-1\) already occurs in the balanced binary type (\(S=\{0,1\}\), proportion of ones \(\lfloor n/2\rfloor/n\)), with \(U=\mathbb R\), one independent fair row and \(c=0\). For any \(x\), the row equals its indicator word with probability \(2^{-n}\); in that event equality of the observed sum and the fixed number of ones leaves only \(x\). Thus for any \(\rho<-1\), \(\mathbb E Z^\rho\ge2^{-n}\); also it is at most \(\mathbb E Z^{-1}=\exp(-n\log2+o(n))\) by (1) and \(Z\ge1\). The rate is \(-\log2\), not \(\rho\log2\).

## 4. Random types and Rényi optimization

For i.i.d. input, a supported \(n\)-type \(q\) has probability \(\exp(-n D(q\|p)+O_{|S|}(\log(n+1)))\), uniformly by the elementary multinomial type bound. Conditional on type the word is uniform. The number of types is polynomial. Apply the uniform (1), density of supported rational types and continuity on the supported simplex to obtain (3). For \(\rho>0\) we may exchange the two finite-dimensional maxima over \(q\) and \(V\). Fix a partition into \(V\)-cosets \(C\); write \(t_C=q(C)\) and \(r_C=q(\cdot\mid C)\) where \(t_C>0\). Then
\[
 \rho h_q(V)-D(q\|p)
   =H(t)+\sum_C t_C\left((1+\rho)H(r_C)+\sum_{a\in C}r_C(a)\log p_a\right).
\]
Each inner maximum is \((1+\rho)\log\sum_{a\in C}p_a^{1/(1+\rho)}\), attained by normalized weights \(p_a^{1/(1+\rho)}\) within \(C\). This follows by subtracting the nonnegative relative entropy to those weights, times \(1+\rho\). The remaining maximum over \(t\) is the logarithm of the sum of the exponentials of these class optima, by the same argument. Subtract the rank penalty to obtain (4). The class log-sum is the standard conditional Arimoto–Rényi expression, not a new entropy notion.

At order \(-1\) success given type is a Bayes maximum in each output class. Removing the type cannot improve success, and reduces it by a factor of at most the total number of types: for each fixed remaining observation, the sum of the largest joint probability over each type is at most the number of types times the largest joint probability over all types. Summing this elementary inequality over observations proves equality of the success exponent with or without the type. The positive moments (and all \(\rho\) in (3) with this notation) are still of the **same-type** fibre, not the unrestricted cardinality obtained when one counts competitors of every type.

## 5. The right-tail rate and an explicit wall jump

For an upper bound, choose \(\epsilon>0\). Types with \(\Phi_q<x-\epsilon\) can contribute only by a conditional upper deviation in (2), which is superexponential uniformly. For all other types use the type probability bound and their polynomial count. Letting \(\epsilon\downarrow0\) gives the closed-set rate of (6) by compactness and continuity, including the case of an empty feasible set. Conversely fix a supported distribution with \(\Phi_q>x\), approximate by supported \(n\)-types, and use typical convergence on that composition. Their occurrence gives the lower bound with cost \(D(q\|p)\); take the infimum over strict inequality. For any \(V\), \(h_q(V)\) is continuous and concave in \(q\) (conditional entropy on a fixed partition), with maximum \(\log\max_C |C|\) on the supported simplex. If \(x\) is not in (7) and \(q\) minimizes the closed cost with \(\Phi_q=x\), pick a maximizing \(V\). The maximum attainable value of this \(f_{q,c}(V)\) is strictly larger than \(x\), by (7). Mix \(q\) slightly with a maximizer of this branch; concavity produces \(\Phi>x\) and the same cost in the limit. Thus \(I_{>}=I_\ge\) away from the walls. The claim for an empty closed set is immediate.

To see a genuine difference at a possible wall, take the three-letter one-hot alphabet, \(U=L=\operatorname{span}(S-S)\), \(p=(99/200,99/200,1/100)\), and \(c/2=\log(5/4)\). The only flats have ranks \(0,1,2\); a rank-one flat merges a pair of letters and the rank-two flat merges all three. Put \(x_*=\log(8/5)\), the maximum of every rank-one branch. The composition \((1/2,1/2,0)\) attains this rank-one value at cost \(-\log(99/100)\), so \(I_\ge(x_*)\) and the rates at levels approaching from below are at most that cost. For any \(x>x_*\) only rank two can reach \(x\), and this requires \(H(q)>\log(5/2)\). In fact \(q_3>1/20\), since at \(q_3\le1/20\) one has
\[
 H(q)\le H_{\rm bin}(1/20)+(19/20)\log2<\log(5/2);
\]
the bound follows by maximizing the first two conditional masses uniformly and using monotonicity on \([0,1/20]\). The strict inequality follows from \(20(40/19)^{19}<(5/2)^{20}\). By projection onto the third-symbol indicator and monotonicity above \(p_3\),
\[
 D(q\|p)\ge D_{\rm bin}(1/20\|1/100)>-\log(99/100);
\]
equivalently for the last inequality, \(5(95/99)^{19}>(100/99)^{20}\). The rank-two maximum is strictly above \(x_*\), since \(3>5/2\). This gives an upward jump of the threshold rate strictly inside its finite domain, and at \(x=x_*\) shows \(I_>(x_*)>I_\ge(x_*)\). We do not claim the actual limit at the wall. In particular the positive moment envelope need not have a Legendre transform giving the full right-tail threshold rate; the latter need not even be convex.

## 6. Scope

These are annealed moments of **size-biased**, planted, fixed- or revealed-composition fibres under independent Bernoulli rows. The matrix parameters and type laws are those explicitly stated. Nothing asserts the same moment bounds uniformly over deterministic designs, computes posterior maxima efficiently, or addresses actual measurement targets. The counting principles, partition entropies, and Bayes success identity are standard. The additional mechanisms are the dimension-telescoping entropy bound for all simultaneous difference spans, and the whole-output budget that makes exceptional outcomes negligible on the inverse-moment exponential scale.
