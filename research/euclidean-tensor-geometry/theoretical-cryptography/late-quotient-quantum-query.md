# Exact quantum query bounds for a random quotient revealed after querying

A uniformly random table is available through an abstract addition oracle. All queries must finish before a randomly selected set of positions is disclosed; the answer must give every requested symbol. The optimum is not the average of the optima for the individually known requests. It is the largest eigenvalue of one explicit positive matrix. The same claim holds for a general abelian oracle and a randomly selected quotient. Adaptivity before the request is announced does not improve this value.

The model has independent, freshly uniform mathematical inputs and a specified ideal oracle interface. The statements concern query complexity only, not operations against deployed systems or a claim about a particular delay construction.

## 1. General abelian quotient theorem

Let \(A\) be a finite abelian group. For each uniformly random \(x\in A\), the oracle is a specified unitary representation \(U_x\) on a finite-dimensional space. A query is one application of this representation; a direct-sum trivial action may be included to allow padding or a controlled no-op. If inverse queries are permitted, include the conjugate representation as an additional allowed direct-sum block. In all cases use the resulting specified representation as the query model. Let \(\mathcal F_q\subseteq\widehat A\) be the set of characters occurring in its \(q\)-fold tensor power. Assume the trivial character is available whenever a protocol may use fewer than \(q\) queries. Equivalently in that case \(\mathcal F_q\) is the set of products of at most \(q\) available characters.

After all \(q\) calls, a subgroup \(H\le A\) is drawn from a specified distribution independently of \(x\) and of the algorithm. The task is to return \(x+H\) upon learning \(H\). Define the real symmetric matrix on \(\mathcal F_q\) by
\[
        K_H(\alpha,\gamma)
          =\frac{|H|}{|A|}\,{\bf1}_{(\alpha\gamma^{-1})|_H=1}.
\tag{1}
\]
Then the exact optimal average success probability is
\[
                      \lambda_{\max}\big(\mathbb E_H K_H\big).
\tag{2}
\]
Already one batch of \(q\) simultaneous calls attains (2). The optimal readout may even be performed before the subgroup is announced: it produces a tentative element \(y\in A\), and then only the coset \(y+H\) is needed. The state used to prepare the queries depends on the distribution of \(H\), not its realized value.

For a fixed subgroup, (1) is a direct sum of all-ones blocks divided by the index, recovering the established coset-identification optimum in the abelian setting. In (2) it is essential that one state must be chosen for the distribution of requests; in general taking the mean of the largest eigenvalues of the separate \(K_H\)'s is only an upper bound.

### Proof

Purify an arbitrary adaptive query algorithm, deferring any intermediate measurements by recording their outcomes coherently. By induction on the number of calls, before learning \(H\) its state has a Fourier expansion
\[
          |\psi_x\rangle=\sum_{\alpha\in\mathcal F_q}
                         \alpha(x)\,|v_\alpha\rangle,
           \qquad
          \sum_\alpha\|v_\alpha\|^2=1 .
\tag{3}
\]
Indeed a single oracle application multiplies the component in each oracle eigenspace by its character; intervening oracle-independent operations do not add frequencies. Parseval in \(x\) gives the normalization. No orthogonality of the \(v_\alpha\)'s is assumed.

For a fixed \(H\), average the density matrix over \(x\) in each coset of \(H\). Only terms with the same character restriction to \(H\) survive. Fix one restriction class \(B\subseteq\mathcal F_q\), representatives \(x_t\) of the cosets \(t\in A/H\), and an arbitrary POVM \(M_t\) for the answer. This class contributes
\[
 \frac{|H|}{|A|}
 \sum_t \left\|\sum_{\alpha\in B}
               \alpha(x_t)M_t^{1/2}v_\alpha\right\|^2
     \ \le\ \frac{|H|}{|A|}\left(\sum_{\alpha\in B}\|v_\alpha\|\right)^2.
\tag{4}
\]
For the inequality apply the triangle inequality in the direct sum over all \(t\), and then \(\sum_t M_t=I\). Thus the average success is at most \(a^{\mathsf T}(\mathbb E_H K_H)a\) with \(a_\alpha=\|v_\alpha\|\) and \(\|a\|_2=1\). This gives the spectral bound even if the readout measurements are different for each \(H\).

Take a nonnegative unit top eigenvector \(a\), which exists by the nonnegative entries of the matrix. Prepare a superposition with these amplitudes on orthogonal character labels; in the branch \(\alpha\), run the \(q\) calls in parallel on an eigenvector tuple whose product character is \(\alpha\). After the queries, the label basis state has phase \(\alpha(x)\). On the label space use the Fourier POVM
\[
       M_y=\frac1{|A|}|f_y\rangle\langle f_y|,
       \qquad |f_y\rangle=\sum_{\alpha\in\mathcal F_q}\alpha(y)|\alpha\rangle,
                    \quad y\in A .
\]
Character orthogonality makes it a POVM. The chance that \(y-x\in H\) is exactly \(a^{\mathsf T}K_Ha\), by summing \(|A|^{-1}|\sum_\alpha a_\alpha\alpha(x-y)|^2\) over that subgroup. The same readout works for every possible \(H\), proving (2). This argument is about query cost, not gate complexity of preparing the eigenvector or performing the readout. \(\square\)

## 2. Late coordinate requests and an exact small matrix

Fix any finite abelian alphabet of size \(K\ge2\). There are \(N\) independent uniform symbols \(x_1,\ldots,x_N\), and the oracle adds the symbol at the selected address to a response register. In the response Fourier basis a call supplies one frequency on one address, so \(\mathcal F_q\) is exactly the Hamming ball of frequency words of weight at most \(q\), with \(0\le q\le N\). Let \(P_{N,K}(q,s)\) be the optimal chance to get all positions of a uniform \(s\)-subset correct, disclosed only after the last query. Distinct positions are required; \(0\le s\le N\).

For two frequency words \(\alpha,\gamma\), write \(d(\alpha,\gamma)\) for their Hamming distance. The entry of the matrix in (2) is
\[
      K^{-s}\,\frac{\binom{N-d(\alpha,\gamma)}{s-d(\alpha,\gamma)}}{\binom Ns}.
\tag{5}
\]
Indeed their differences must all lie in the request; the rest of the frequencies are fixed. The matrix is positive semidefinite since each (1) is. It commutes with coordinate permutations and with arbitrary permutations of the nonzero frequencies separately at each coordinate, because (5) depends only on distance and the truncation only on weight. Averaging a nonnegative top eigenvector over these symmetries leaves it nonzero and gives a vector constant on each weight sphere.

Let \(B_k=\binom Nk(K-1)^k\). The exact optimum is the top eigenvalue of a positive semidefinite \((q+1)\)-by-\((q+1)\) matrix \(R\), indexed by weights \(k,\ell\), with entries
\[
 R_{k\ell}
  =\sqrt{\frac{B_k}{B_\ell}}\,
    \frac{K^{-s}}{\binom Ns}
    \sum_{\substack{i,j,a\ge0\\ \ell=k-i+a\\ h=i+j+a\le s}}
    \binom{k}{i}\binom{k-i}{j}(K-2)^j
    \binom{N-k}{a}(K-1)^a
                       \binom{N-h}{s-h}.
\tag{6}
\]
Here \(i\) nonzero frequencies turn to zero, \(j\) other nonzero frequencies change value, and \(a\) formerly zero frequencies turn nonzero; out-of-range binomials are zero and \(0^0=1\). The square root factor converts the row sum into the matrix on normalized sphere indicators. This gives a finite computation in dimension \(q+1\), not \(K^N\); the unsymmetrized row-sum matrix has rational entries and is similar to \(R\) by a diagonal change. In the one-address case the radially compressed matrix, multiplied by \(NK\), has diagonal \(N+k(K-2)\) and adjacent entries \(\sqrt{(N-k)(K-1)(k+1)}\). The binary version matches the familiar expected-correct-bit calculation. For example, with two binary symbols and one query, a known single request can be answered with probability one, whereas a late uniformly selected single request has exact optimum \((2+\sqrt2)/4\).

The diagonal has the simpler form
\[
 D_k=R_{kk}
   =\frac{K^{-s}}{\binom Ns}
             \sum_m\binom{k}{m}\binom{N-k}{s-m}
                           \binom{s}{m}(K-1)^m .
\tag{7}
\]
For this formula fix the original weight-\(k\) word. If \(m\) of its nonzero frequencies are in the chosen request, a new word of that same total weight may place \(m\) arbitrary nonzero frequencies anywhere in the request. This is exactly the last two factors. Since \(R\) is positive semidefinite, one has the useful sharp-to-polynomial-factor comparison for all parameters
\[
       \max_{k\le q}D_k\ \le\ P_{N,K}(q,s)
                         \ \le\ (q+1)\max_{k\le q}D_k .
\tag{8}
\]

## 3. A proportional number of requests: the exact exponent

Fix \(K\), let \(N\to\infty\), and suppose \(q/N\to\alpha\in[0,1]\) and \(s/N\to\sigma\in(0,1]\). Use natural logarithms and the binary entropy function \(h(p)=-p\log p-(1-p)\log(1-p)\). Let \(u_0=(K-1)/K\), \(u=\min(\alpha,u_0)\), and use the continuous conventions for entropy perspectives at a zero denominator. Then
\[
\begin{split}
 \lim_{N\to\infty}\frac1N\log P_{N,K}(q,s)
  ={}&-\sigma\log K-h(\sigma)\\
   &+\max_{\max(0,u+\sigma-1)\le x\le\min(u,\sigma)}
       \left[
       u\,h(x/u)+(1-u)h((\sigma-x)/(1-u))
                    +\sigma h(x/\sigma)+x\log(K-1)\right].
\end{split}
\tag{9}
\]
In particular the exponent is strictly negative for \(\alpha<u_0\), and is zero for \(\alpha\ge u_0\). When \(\alpha>u_0\), the probability itself tends to one. The exact limiting probability in the boundary regime is not claimed here.

To prove (9), the sums in (7)–(8) introduce only polynomial factors in \(N\), and binomial entropy estimates have uniformly \(O(\log N)\) log error. The resulting maximum is initially over \(0\le u\le\alpha\) as well as \(x\); the feasible lattice points approximate that continuous compact polygon, including the boundary. The expression to maximize is jointly concave, since the first two terms are entropy perspectives. Its first two terms are at most \(h(\sigma)\), with equality exactly at \(x=\sigma u\) (when \(\sigma=1\), this is forced by the feasible set). Its last two terms are at most \(\sigma\log K\), with equality exactly at \(x=\sigma u_0\). Thus its profile maximizing over \(x\) is concave in \(u\) and has unique unrestricted maximum at \(u=u_0\); the maximum under \(u\le\alpha\) is at \(\min(\alpha,u_0)\). This proves the formula and the strict exponent below threshold. Above threshold the full-word request has success \(K^{-N}\sum_{k\le q}B_k\): in (5) the unnormalized matrix is all ones. This binomial probability tends to one, and it also lower-bounds success on any shorter request.

## 4. Sublinear requests: the exact per-position success threshold

Fix \(K\), let \(q/N\to\alpha\), and take any sequence \(1\le s=o(N)\), even \(s\) bounded. Define \(\bar\alpha=\min(\alpha,u_0)\) and
\[
                  p_*=
         \frac{(\sqrt{1-\bar\alpha}+\sqrt{(K-1)\bar\alpha})^2}{K}.
\]
Then
\[
                          P_{N,K}(q,s)^{1/s}\longrightarrow p_* .
\tag{10}
\]
The lower bound uses a product frequency state truncated to the allowed query ball. For \(0<\nu<\alpha\) choose its one-site amplitudes \(\sqrt{1-\nu}\) at the trivial character and \(\sqrt{\nu/(K-1)}\) at the others. Fourier readout is correct at a given site with probability \(p(\nu)=(\sqrt{1-\nu}+\sqrt{(K-1)\nu})^2/K\), independently across sites. The weight before Fourier readout is binomial of rate \(\nu\); projection onto the query ball and renormalization changes state norm by \(o(1)\), so the event of a correct fraction at least \(p(\nu)-\delta\) still has probability tending to one. For a guessed word with \(m\) correct positions, the payoff is \(\binom m s/\binom N s\), at least \(((m-s)/N)^s\) when \(m\ge s\). Taking roots, then \(\delta\downarrow0\) and \(\nu\uparrow\bar\alpha\), proves the lower bound for \(\alpha>0\). At \(\alpha=0\), guessing independent symbols gives \(K^{-s}\).

For the upper bound we give a uniform estimate on the tail of the correct fraction for all Fourier amplitudes supported in the query ball. Let \(P=I-|0\rangle\langle0|\) be the one-site nonzero-frequency projection, and \(Q=|\mathbf u\rangle\langle\mathbf u|\) the correct-readout projection in frequency coordinates with \(\mathbf u=K^{-1/2}(1,\ldots,1)\). On \(N\) coordinates their sums \(P^{(N)},Q^{(N)}\) count frequency weight and correct positions respectively. If \(\alpha\in(0,u_0)\) and \(c>p(\alpha)\), choose \(\gamma=p'(\alpha)>0\). For any state vector on one site, \(\langle Q\rangle\le p(\langle P\rangle)\) by Cauchy–Schwarz. The concavity of \(p\) gives
\(\lambda_{\max}(Q-\gamma P)\le p(\alpha)-\gamma\alpha\) (equality is available at the chosen positive amplitudes). For any \(t>0\),
\[
 \big\|{\bf1}_{Q^{(N)}\ge cN}{\bf1}_{P^{(N)}\le q}\big\|
  \le e^{-tcN+t\gamma q}\big\| e^{tQ}e^{-t\gamma P}\big\|^{N}.
\tag{11}
\]
Insert the positive exponentials alongside the two spectral projections; their inner product is the \(N\)-fold tensor product in the right-hand norm. As \(t\downarrow0\), the log of this one-site norm is \(t\lambda_{\max}(Q-\gamma P)+O(t^2)\): expand the product to first order, whose coefficient is self-adjoint. For \(t\) fixed sufficiently small and then large \(N\), (11) is \(\exp(-\Omega(N))\). If \(\alpha=0\), first dominate the query ball by a small positive-density one whose value of \(p\) remains below the chosen \(c>p(0)\). If \(\alpha\ge u_0\), the upper bound \(p_*=1\) is automatic.

By §1 an optimal protocol may use this single full Fourier readout, so (11) bounds its probability of a correct fraction greater than \(c\). On the remaining outcomes the uniform request payoff is at most \(c^s\). Thus \(P_{N,K}(q,s)\le c^s+\exp(-\Omega(N))\). Taking \(s\)-th roots with \(s=o(N)\), then \(c\downarrow p_*\), proves (10). This proof does not assume independence of errors in an optimal query state.

## 5. Fixed number of queries and requests, growing alphabet

If \(q,s\) are fixed and \(K/N\to\rho\in(0,\infty)\), there is also a finite matrix for the exact leading constant at the small success scale:
\[
           N^s P_{N,K}(q,s)\longrightarrow
                         \lambda_{\max}(C^{(\rho)}),
\]
where for \(0\le k,\ell\le q\) the entry is
\[
 C^{(\rho)}_{k\ell}
 = \rho^{-s}\sqrt{\frac{\ell!}{k!}}\!
   \sum_{\substack{i,j,a\ge0\\ \ell=k-i+a\\ h=i+j+a\le s}}
       \binom{k}{i}\binom{k-i}{j}\frac{(s)_h}{a!}\,
                                     \rho^{\,j+(i+a)/2}.
\tag{12}
\]
As usual a factor with \(i>k\) or \(j>k-i\) is zero. This follows by taking the limit entry by entry in (6): \(\binom{N-h}{s-h}/\binom Ns\sim (s)_h N^{-h}\), \(B_k\sim \rho^k N^{2k}/k!\), and the insertion and value-change terms supply \(N^{2a+j}\). These powers cancel the normalization apart from \(N^{-s}\). The matrix limit is real symmetric positive semidefinite by (6), and its dimension is fixed. Thus the order is \(N^{-s}\), with a nontrivial leading constant that is not obtained by treating each query as a known addressed classical symbol.

## 6. Relation to the query literature and limits

[Copeland–Pommersheim](https://quantum-journal.org/papers/q-2021-03-07-403/) solve fixed-subgroup coset identification, including nonabelian representations. Formula (2) concerns a different quantifier: the subgroup is random and is not available until all queries finish. In the abelian case a single Fourier readout attains the simultaneously optimized value. [Van Dam's oracle interrogation](https://arxiv.org/abs/quant-ph/9805006), especially §4 and Equation (18), gives the expected number of correct bits in binary approximate interrogation as a function of radial amplitudes. This is the one-address objective, not the exponentially small probability of simultaneously answering a late proportional request. The Fourier-ball construction and that one-address calculation are prior art. The entropy and spectral formulas above concern the late-request objective and include nonbinary alphabets.

In a sequential model, a requested label may depend on the same oracle, or the protocol may get additional calls after it learns the request. Those are not independent late requests as used here. The argument makes no claim about random permutations in place of independent symbols, quantum access to deployed data, or constructing a verifiable delay scheme.

The accompanying finite checker verifies the exact radial count, diagonal formula, and quotient-block Fourier identity on synthetic groups.
