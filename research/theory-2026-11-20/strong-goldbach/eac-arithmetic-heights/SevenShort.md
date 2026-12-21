# Seven prime factors in the multiplier with intervals inside the square

All references of the form KC refer to [Karalis and Cleveland, *A bilinear estimate at a Goldbach target*, version 4, 7 December 2026](https://doi.org/10.5281/zenodo.24915629), [PDF](https://zenodo.org/records/24915629/files/A-bilinear-estimate-at-a-Goldbach-target.pdf). In particular we use the **proofs** of KC Propositions 10.17, A.11 and C.1, including the separate bounds in the proof of C.2. The present argument addresses the combination left aside in KC Remark 17.5(ii). As with [Proposition 62](PairRegroup.md), this is an implication from the cited analytic inputs. We have not reconstructed all the upstream estimates independently.

**Proposition 67.** Assume the zero-free half-plane of KC Hypothesis 1.1, namely no Dirichlet zeros with real part greater than a fixed $\beta_0<1$. With the component bounds specified below, the short interval estimate of KC Theorem 1.14 holds for
$$
                       k>6+4\gamma,\qquad \gamma>0.
$$
More precisely, put $L=\log N$. For a sufficiently large constant $B$ depending on the fixed parameters form $\mathcal A$ from products of one prime not dividing $N$ in each of
$$
       (L^{7^{i-1}B},L^{2\cdot7^{i-1}B}]\qquad (1\le i\le k).
$$
Write $\mathfrak S(N)=2C_N$ with $C_N$ as in [Proposition 64](AllEven999.md). Set
$$
 E_a(J)=\sum_{\substack{p+aq=N,\ p\in J\\p,q\ {\rm prime}}}\log p\log q
       -\frac{\mathfrak S(N)|J|}{a}\prod_{r\mid a}\frac{r-1}{r-2},
$$
where $r$ runs over primes. For all sufficiently large even $N$, $T=[P_-,P_+]\subset[0,N]$ and $1\le l\le |T|$ one has
$$
   \sum_{a\in\mathcal A}\ \sup_{J\subset T,\ |J|\le l}|E_a(J)|
    \ll L^{-\gamma}\, l^{1/2}\big(P_+(N-P_-)\big)^{1/4}.                \tag{1}
$$
The supremum is inside the sum. In particular at $k=7$, almost every single multiplier works simultaneously for all intervals of length $\ge N/L^{D}$ for fixed $D<1/2$ and both end intervals of length $\ge N/L^d$ for fixed $d<1$, in the sense made precise in `4. In KC v4 the improved threshold for the full-interval result is in Theorem 1.20. Its shorter-interval counterpart still assumes $k>7+4\gamma$. The multiplier here is never 1.

## 1. The changed moment estimate

Use the notation of KC `10.7 and Appendices A.10 and C. Fix the parameters (2.2) there. The hypotheses of KC Proposition 10.17 include $F=E+4C-\zeta-\zeta_\beta>0$, the interval parameter $d_1\ge0$ and
$$
               \sigma=\upsilon_1\upsilon_2\ge L^{-2d_1}.
$$
Here $\upsilon_1$ bounds the mass of compatible multipliers for each allowed departing multiplier and $\upsilon_2=\min(1,l/X)$ bounds the relative cell length, $X=M_1M_2$. We prove the same square estimate
$$
                 \sum_{q\in\mathbb Z}|S^h_{Y,\mathcal T}(q)|^2
                        \ll XY L^{-E}\sqrt{\sigma}                    \tag{2}
$$
under the modified conditions
$$
             \iota k>2F,\qquad \iota k>F+d_1+\varrho.                  \tag{3}
$$
Use any $F<t\le F+1$ with $2t<\iota k$ and $t+d_1<\iota k-\varrho$. Take $A_0=t+d_1+3$, $E^\natural=E+d_1+3$, $A_1=E^\natural+17A_0+4C+5$ and $c_0=2k+3A_0+1$ as in KC 10.17. Require the mark exponent $B_*$ to exceed all of
$$
 \begin{split}
 &50(2k\iota+E^\natural+4C+3A_0+3),\quad A_1+2,\quad 10(c_0+t+d_1+2),\\
 &400(k+d_1+t+2),\qquad 200(2k+2d_1+3).
 \end{split}                                                       \tag{4}
$$
Enlargement only strengthens the lower bound on the marking primes. Retain all other hypotheses of KC 10.17 including its character assumptions at these parameters.

Keep the cell restrictions and test (G3) in KC A.11. On the first ratio replace (G1) by the stronger (G1$^\sharp$) of KC `17.1 and keep (G2). We claim that the operator for a single step of the model, including the bounded phase multipliers in KC A.9, now has norm at most $L^{-t}\sqrt{\sigma}$. The main issue is to retain **both** the cell factor and the gain of Appendix C in the same pair of operator blocks.

## 2. A count with a fixed departing divisor

Consider first a move storing all $k$ departing primes with all arriving primes new. Take $J_0=\lfloor L^\iota\rfloor$ pads in each range (KC's $J$) and $M_0=2kR$ for the memory bound. For each fixed resulting memory form the zero-one matrix of KC (C.5)–(C.6), with only moves satisfying the extra cell, subset and (G3) restrictions. A row has fixed position $w$, fixed departing divisor $b$ and fixed shared part $d$. In particular the label is $bd$. Write $Y$ for the scale of $a,b$ and $\varpi(a)=\prod_{p\mid a}1/(V_i(p+1))$ for the weight of a new product, where $p$ belongs to band $i$ and $V_i=\sum_{p\in\mathcal P_i}1/p\in[1/2,1]$.

**Row count.** The number of columns of this row is $O_k(Y\sigma)$. To see this, use the argument in KC A.10 for the raw kernel with all arriving primes new, *before* the average over $b$. If $m=u_1(w)/(bd)$, $s=u_2(w)$ and $P_a$ is the lower endpoint of cell $T_a$, a reachable $a$ belongs to the compatible set $\mathcal N_b$. Its phase
$$
                  da\rho_2(w)+P_a/(ms)\pmod1
$$
lies in a fixed arc of length at most $8\upsilon_2$. Indeed the determinant of the move is $d(b-a)$, and $u_2(w')/s$ is congruent to $d(b-a)\rho_2(w)$ modulo one. The first cell bounds $mu_2(w')-P_a$ between 0 and $l$, and $ms>X/8$. The second cell gives compatibility by the determinant equation. The test (G3), with its grid approximation of $X/(ms)$, and KC Lemma A.13 give for this **single** $b$
$$
       \sum_{\text{reachable }a}\varpi(a)
            \le 8\upsilon_2\varpi(\mathcal N_b)+3 L^{-2d_1-2}
            \le 11\sigma.
$$
Every such $a\in[Y,4Y]$ has $\varpi(a)\ge 2^{-k}/(4Y)$. Each gives at most 16 positions by KC (A.1). This proves the row count and improves (C.7) for the restricted matrix.

**Gram count.** Fix a row $r$ and count incidences $(c,r')$ where column $c$ is adjacent to both $r$ and $r'$. If the prime from the largest band in the departing divisor of $r'$ is the same as for $r$, the proof leading to (C.10) gives at most 16 choices of $r'$ per column. This uses the unchanged test (G2) at that column. Thus this part costs $O_k(Y\sigma)$ instead of $O_k(Y)$.

For different largest primes discard the new restrictions. The remaining terms in the proof of KC Lemma C.2, specifically (C.11), (C.14), Lemma C.4 and (C.17), give
$$
       O_k\big(Y M_0^k[Y^{-1/5}+(J_0+1)^kY^{-1/200}
                                  +J_0e^{-\lambda_1}]\big).
$$
Here $\lambda_1$ is the log lower cutoff of the first band. As $Y\ge L^{B_*}/4$, $M_0\le2kL$, $J_0\le L$ and $e^{-\lambda_1}\le L^{-B_*}$, (4) makes this $o(Y L^{-2d_1})$. This is where one must retain the separate estimates of KC, since the final bound of C.2 alone would lose the interval gain.

It follows that every Gram row sum is $O_k(Y\sigma)$. The counting-measure matrix for each fixed memory has norm $O_k(\sqrt{Y\sigma})$. The change of weights in (C.3) and the multiplicity $(J_0+1)^{k/2}$ in (C.5) then give
$$
             \ll_k (J_0+1)^{-k/2}\sqrt{\sigma}.                     \tag{5}
$$
Reversing the moves gives the same bound for the block retrieving all primes with none stored. Here both cell tests are exchanged, so the allowed incidence matrix transposes. The comparison of weights in KC Lemma A.3 loses at most a constant depending on $k$. All bounds used absolute incidence matrices, so the factors of modulus at most $2^k$ in A.9 cost only another fixed constant.

## 3. From the two blocks to the square

We specify the uses of the other component estimates to isolate the dependence on (3).

* For the block with no storage and no retrieval, KC A.10 bounds the two cell restrictions by a factor $O(L^2)$ in operator norm via Lemma A.12. The extra state test is another row and column projection in that proof. With $A_0=t+d_1+3$ the resulting norm is $O(L^{-t-d_1-1/2})$ including the phases. For linked parts of the major kernel the absolute row and column estimates there give $O(L^{c_0+1-B_*/10})$.
* When at least one of the two sets of indices is nonempty and proper, the absolute estimates in KC Lemma C.6 bound the exact-kernel norm by $O_k(L^{k/2-B_*/10})$. In the remaining case with both sets full, apply the absolute estimates in A.6 as used in C.7. They give $O_k(L^{\varrho-\iota k}+L^{k-B_*/4})$. Cell restrictions only decrease these absolute sums.
* By (4), (5), $2t<\iota k$, $t+d_1+\varrho<\iota k$ and $\sqrt{\sigma}\ge L^{-d_1}$, every part is $o(L^{-t}\sqrt{\sigma})$. The number of parts depends only on $k$. The phase identity (A.23) enforcing distinct births is unchanged since cells and the stronger state test do not change when a history is decorated with phases. The initial vector factor is at most $2^{k(J_0+1)}$ as in C.7. Since $J_0=O(L^\iota)$, $R\asymp L^\varrho$ and $\varrho>\iota$, this factor is absorbed by $L^{2R(t-F)}$. The model moment is therefore bounded by $(L^{-F}\sqrt{\sigma})^{2R}$.

Use the first four steps of the proof of KC 10.17 with accuracy $E^\natural$. They precede the tests. In steps 5–7 keep (G3) and the cell endpoints as there, replacing (G1) by (G1$^\sharp$). In the averaging over base points the extra boundaries still concern multiples of the first ratio by integers $\le 2H$, with $N^{o(1)}$ such conditions per state by KC `17.2 step 1. The second ratio and product boundaries are unchanged. A union bound suffices both for boundary cubes and for removing the projections. In particular (17.1) costs $O_k(L^{k\iota-B_*/50})$ at a base point since $Y\ge L^{B_*}/4$. The two other discarded measures in step 7 are bounded by
$$
 O_k(L^{2k\iota-B_*/12}+L^{k\iota+10(2d_1+2)+\gamma_0+3-B_*}),
$$
where $\gamma_0\le3A_0-1$. All are $O_k(L^{-E^\natural-4C-3A_0-3})$ by (4). Thus the averaged moment comparison is available with accuracy $F+d_1$ as in KC 10.17 step 8. Its additive error $O(L^{-2(F+d_1)R})$ fits the model bound. Applying KC Lemma 5.6 with the endpoint estimate (10.5) gives
$$
       O(XY L^{4C-\zeta-\zeta_\beta-F}\sqrt{\sigma})
          =O(XY L^{-E}\sqrt{\sigma}).
$$
This proves (2), using the indicated input estimates. In particular the only principal Gram count that needed a change was (C.10). The argument does not use monotonicity of a signed moment under deleting moves.

## 4. Short intervals and the case of seven primes

Choose the parameters from the proof of KC Theorem 1.20(iii) at $D=0$, with the enlarged interval parameters from `10.7. Explicitly let
$$
 g=(k-6)/4-\gamma>0,\quad C=\min(.01,g/16),\quad
 E=5+2\gamma+g/2,\quad \zeta=\zeta_\beta=1-C,
$$
$$
 \iota=1-g/k,\quad \theta_2=g/(4k),\quad
 \varrho=1-g/(2k),\quad d_1=2\gamma+1,\quad\gamma_0=5\gamma+5 .
$$
These meet KC (2.2), and $F=3+2\gamma+g/2+6C$. The two margins in (3) are
$$
 \iota k-2F=2g-12C>0,\qquad
 \iota k-F-d_1-\varrho=1+5g/2+g/(2k)-6C>0.
$$
Also $\gamma_0\le3A_0-1$. Take the factor-band exponent $B$ large enough for (4), the character inputs in KC 10.19 and the other non-cell estimates in KC 17.3. Only existence is claimed.

Here are the last steps of the transfer to (1). In KC Lemma 10.19 replace the square input 10.17 by (2). The other inputs in its proof, including the Perron truncation, use only the stated character estimates and the non-cell bounds, which are available under (3) by KC Theorem 17.3. Write $w=l^{1/2}(P_+(N-P_-))^{1/4}$. When $w\le lL^{\gamma+1/2}$, each contributing Type II box with $X=M_1M_2<P_+$ has $\upsilon_2=\min(1,l/X)\ge l/P_+$ and
$$
  \upsilon_2 l/(N-P_-)\ge(l/w)^4\ge L^{-2d_1},\qquad
  ((N-P_-)l)^{1/4}X^{1/2}\upsilon_2^{1/4}\le w.
$$
This verifies the condition (10.17) and the scale factor for Lemma 10.19. The cofactor weight on primes has normalized square-root density $O(L^{-1/2})$. There are $O(L\log L)$ dyadic pairs after truncating the ends at $NL^{-\gamma_0}$ and $O(\log L)$ multiplier scales. Including the coefficient restoration $L^{1-C}$, the last prime logarithm and the Perron loss gives the Type II term
$$
      \ll w L^{5/2-C-E/2}(\log L)^3
       = w L^{-\gamma-g/4-C}(\log L)^3 .
$$
Use the Type I, end and truncation errors in the proof of KC 10.20 with truncation exponent $20\gamma+54$. They total $O(NL^{-5\gamma-5}\log L)$ and are absorbed since $w\ge l\ge NL^{-4\gamma-2}/2$. This estimate holds for one interval chosen separately for each $a$, allowing empty intervals. Splitting the multipliers by sign and approximating each supremum from below gives (1) in this case. When $w>lL^{\gamma+1/2}$, the elementary short interval and sieve bounds in the proof of KC 1.14 on p. 97 already give (1) without (2).

For $0<\tau<\gamma$ the dyadic argument at the end of KC 1.14 then gives a single exceptional set with reciprocal mass $\ll L^{\tau-\gamma}(\log L)^2$. Outside it,
$$
 |E_a(J)|\le L^{-\tau}\frac{\mathfrak S(N)}a
       \prod_{r\mid a}\frac{r-1}{r-2}\,
       (N\min(\sup J,N-\inf J))^{1/4}|J|^{1/2}
$$
simultaneously for all intervals of length at least 1. To see the scales, dyadically enlarge the nearer endpoint range and the allowed length, apply (1) and Markov's inequality at each scale, and absorb fixed factors by taking the threshold smaller by the same factor. Lengths below $NL^{-4\tau-2}$ are covered by the small-length bounds of KC p. 97. The reciprocal mass estimate implies vanishing exceptional proportion in counting measure by KC Lemma 10.5 and the size estimates used in the proof of 1.14(ii). With $k=7$, choose $\max(D/2,d/4)<\tau<\gamma<1/4$. Dividing by the main term now gives the claimed simultaneous asymptotics.

This argument still requires $\iota k>2F$ from (5). In the present prime-count application $F>3$ and $\iota<1$. Thus it does not reach $k=6$ or the unmarked prime pair.
