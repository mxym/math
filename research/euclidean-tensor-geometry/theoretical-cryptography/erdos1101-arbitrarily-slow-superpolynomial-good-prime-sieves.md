# Good prime sieves below every superpolynomial growth envelope

This author-checked research note proves two unconditional results on [Erdős Problem #1101](https://www.erdosproblems.com/1101), one for each of two precise growth regimes. The meaning of “good” is the exact sharp-constant version. Neither result answers whether a good sequence of polynomial growth exists.

## 1. Statements and antecedents

For strictly increasing pairwise coprime \(u_i\ge2\) with \(\sum_i1/u_i<\infty\), put \(P_t=\prod_{i=1}^t u_i\), \(P_0=1\), \(t_x=\max\{t:P_t\le x\}\), and \(\delta=\prod_{i\ge1}(1-1/u_i)>0\). Let \(a_1<a_2<\cdots\) list the positive integers not divisible by any \(u_i\), and let \(G(x)=\max_{a_j<x}(a_{j+1}-a_j)\) for large \(x\). The sequence is good when for every \(\epsilon>0\) one has \(G(x)<(1+\epsilon)t_x/\delta\) for all sufficiently large \(x\).

1. Let \(F:\mathbb N\to(0,\infty)\) tend to infinity, with no required rate or regularity. There is a good sequence **of primes** such that \(u_i\le i^{F(i)}\) for all sufficiently large \(i\). The construction can additionally ensure \(\log u_i/\log i\to\infty\) and \(\log u_i\le(\log i)^2\) eventually. In fact, it gives almost-sure goodness in the product measure on the disjoint prime intervals specified below.
2. For every fixed \(A>2\), the increasing sequence of primes retained by the independent model
\[
 \Pr(p\text{ retained})=\min\{1,(1/A)p^{1/A-1}\log p\}
 \tag{1}
\]
almost surely satisfies \(u_i\sim i^A\) and
\[
 1\ \le\ \liminf_{x\to\infty}\frac{\delta G(x)}{t_x}
 \ \le\ \limsup_{x\to\infty}\frac{\delta G(x)}{t_x}
 \ \le\ \frac{A}{A-2}.
 \tag{2}
\]
Thus for every fixed slack \(c>1\) there is a polynomial-growth sequence with \(\limsup\delta G(x)/t_x<c\). The exponent is allowed to depend on \(c\). This does not give any *single* polynomial-growth sequence with sharp constant 1.

[Erdős, *Some problems and results on additive and multiplicative number theory*, pp. 177–178, (3.3')–(3.7)](https://renyi.hu/~p_erdos/1981-33.pdf#page=7) gives the universal lower bound, proves existence with a sufficiently rapidly growing prime sequence, and asks about polynomial and subexponential growth. [Peter Li's public April 2026 note with GPT-5.5 Pro](https://drive.google.com/file/d/1rRfKzo0JMjUYlzgJ0kGvj_HUVXiit9-M/view?usp=sharing) was announced as giving a subexponential good sequence; see [the author's posting record](https://www.erdosproblems.com/forum/user/lipet2k) and [the discussion of its status in Formal Conjectures](https://github.com/google-deepmind/formal-conjectures/issues/6734). Its full text was not available in this comparison. No priority or difference of method from that note is asserted. The first assertion here records the exact arbitrary upper-envelope quantifier with a self-contained argument. The only prime distribution result needed beyond PNT is the standard [Huxley short interval theorem](https://doi.org/10.1007/BF01418933), for length at least \(Y^{3/4}\) (far longer than its limiting exponent); [Heath-Brown](https://academic.oup.com/imrn/article/2021/22/17514/5676434) recalls the uniform interval-count form.

## 2. Two deterministic sieve facts

For fixed \(J\), the set of integers avoiding the first \(J\) moduli is periodic with period \(P_J\) and density \(\delta_J=\prod_{i\le J}(1-1/u_i)\), by CRT. A block of \(H\) consecutive integers has at least \(\delta_JH-P_J\) such positions. Discarding those also divisible by a modulus with \(J<i\le R\) removes at most
\[
 H\sum_{i>J}1/u_i+R
\]
positions, by the elementary ceiling bound for multiples of one modulus. Consequently the first \(R\) moduli leave at least
\[
 \delta H-P_J-H\sum_{i>J}1/u_i-R. \tag{3}
\]
This deterministic inequality holds for every start. Also, \(a_1=1\), and there are infinitely many \(a_j\). Indeed the infinite avoiding set has natural density \(\delta\): use the periodic upper bound for the fixed prefix and bound the total loss for \(i>J\) in \([1,X]\) by \(X\sum_{i>J}1/u_i\), then let \(J\to\infty\).

For the universal lower bound, fix \(J\) and pick \(H=\lfloor(t-J)/\delta_J\rfloor\). Averaging over starts modulo \(P_J\) gives a residue with at most \(\delta_JH\le t-J\) surviving positions in \((m,m+H]\). Assign distinct moduli \(u_{J+1},\ldots,u_t\) to those positions and use CRT to prescribe the missing divisibilities, retaining the same start residue modulo \(P_J\). The least nonnegative representative \(m<P_t\) then has a completely covered block. For \(H>0\) this representative cannot be zero, since 1 is never covered. The last \(a_j\le m\) is therefore defined and satisfies \(a_j<x\) when \(P_t\le x\). Its gap is at least \(H+1\). Taking \(t=t_x\), then \(x\to\infty\) at fixed \(J\), then \(J\to\infty\), gives \(\liminf \delta G(x)/t_x\ge1\), without conditions on how fast \(u_i\) grows.

## 3. Independent one-prime choices: arbitrary slow divergence

Choose a nondecreasing auxiliary sequence \(f_i\to\infty\) with \(f_i\le F(i)/2\) and \(f_i\le(\log i)/2\) eventually, for example the minimum of \(\tfrac12\inf_{j\ge i}F(j)\) and \(\tfrac12\log i\) after any necessary finite initial adjustment. For sufficiently large \(i\) let \(w_i=f_i\log i\), \(Y_i=e^{w_i}\), and choose \(u_i\) uniformly among the primes in
\[
 [Y_i,\,Y_i(1+(2i)^{-1})]. \tag{4}
\]
The choices are independent. These intervals are pairwise disjoint and strictly ordered for all sufficiently large \(i\), since \(f_i\ge2\) eventually and \(Y_{i+1}/Y_i\ge(1+1/i)^2\). Their lengths \(Y_i/(2i)\) exceed \(Y_i^{3/4}\) eventually, because \(w_i/\log i\to\infty\). The short interval theorem furnishes at least \(cY_i/(i w_i)\) choices with an absolute \(c>0\). Start (4) at a sufficiently large index \(i_0\); fill the first \(i_0-1\) terms with distinct increasing primes below \(Y_{i_0}\), possible by PNT. For bookkeeping one can set \(w_i=\log u_i\) for that fixed prefix. Then \(w_i\) is nondecreasing throughout. Put \(S_t=\sum_{i\le t}w_i\). We have, uniformly over all choices, \(\delta\ge\delta_*>0\), from the summable reciprocals of the deterministic lower endpoints and the fixed initial primes; also
\[
 \log P_{t+1}\le S_{t+1}+O(\log t),
 \qquad
 \frac{S_{t+1}}{t\log t}\to\infty,\quad S_{t+1}=O(t(\log t)^2).
 \tag{5}
\]
The product error follows by summing \(\log(1+1/(2i))\). The second claim follows by using only the second half of the summands. The asserted growth envelope is satisfied since \(\log u_i\le w_i+1/(2i)\).

Fix \(0<\epsilon<1\). Let \(t=t_x\), \(R=\lfloor\sqrt t\rfloor\) and \(H=\lfloor(1+\epsilon)t/\delta\rfloor\). Choose a fixed integer \(D\) large enough that \(H\le Dt\) for all choices. The first \(J\) moduli have period bounded independently of the sampled primes for each fixed \(J\). Choose \(J\) so large that \(D\sum_{i>J}Y_i^{-1}<\epsilon/8\), extending \(J\) past the fixed prefix. For all large \(t\), (3), \(\delta H\ge(1+\epsilon)t-1\), and \(R=o(t)\) leave at least \((1+3\epsilon/4)t\) positions after the first \(R\) moduli. Every modulus with index \(i>R\) is larger than \(Dt\), since \(Y_i\ge i^5\) eventually. If all \(H\) positions after an integer \(m\ge0\) are covered, there must therefore be at least \(r=\lceil(1+\epsilon/2)t\rceil\) distinct selected primes of indices \(>R\) dividing
\[
 B_m=\prod_{j=1}^{Dt}(m+j).
\]
Enlarging to \(Dt\) only creates a necessary condition, and avoids a random choice of \(H\) in the probability estimate. If this covered block begins at some \(a_j<x\), then \(m=a_j<x<P_{t+1}\le X_t\), where \(X_t\) is the deterministic product of the upper endpoints in (4), including the initial exact primes. This also allows the subdivided gap to extend past \(x\).

For any fixed integer \(m\in[0,X_t]\), there are at most \(\log B_m/w_i\le Dt\log(X_t+Dt)/w_i\) possible prime witnesses from the \(i\)-th interval. By its prime count,
\[
 \Pr(u_i\mid B_m)\ll Dt\log(X_t+Dt)\, i\,e^{-w_i}.
 \tag{6}
\]
The bound is uniform over \(m\), and events for distinct indices are independent for this fixed \(m\) because the arithmetic integer \(B_m\) is fixed. Let \(\nu=\epsilon/32\). For large \(t\), uniformly for \(i>R\), \(i\le e^{\nu w_i}\) and \(\sum_{i>R}e^{-\nu w_i}\le1\). The latter holds by \(w_i/\log i\to\infty\). In the union bound over \(r\)-subsets of indices, use monotonicity for the main exponent and bound the residual elementary symmetric sum by its power-sum upper bound. With \(L_t=Dt\log(X_t+Dt)\), (6) gives
\[
 \Pr\big(\#\{i>R:u_i\mid B_m\}\ge r\big)
 \le (C L_t)^r
   \exp\left(-(1-2\nu)\sum_{i=R+1}^{R+r}w_i\right).
 \tag{7}
\]
Indeed each probability factor is at most \(C L_t e^{-(1-2\nu)w_i}e^{-\nu w_i}\), and \(\sum_{|I|=r}\prod_{i\in I}e^{-\nu w_i}\le(\sum_{i>R}e^{-\nu w_i})^r/r!\le1\). Thus no estimate of the number of possible later indices is needed, including across any large upward jumps in the prescribed envelope.

Because \(w_i\) is nondecreasing, the sum in (7) is at least \(S_r\ge(r/(t+1))S_{t+1}\ge(1+\epsilon/3)S_{t+1}\) eventually. Now \((1-2\nu)(1+\epsilon/3)>1+c_\epsilon\) for some \(c_\epsilon>0\), while \(r\log(C L_t)=O_\epsilon(t\log t)=o(S_{t+1})\) by (5). Union over the at most \(X_t+1=\exp(S_{t+1}+O(\log t))\) integer starts gives an exceptional probability \(\ll e^{-c'_\epsilon S_{t+1}}\), summable over \(t\). By Borel–Cantelli, for almost every outcome no such covered blocks occur at any large \(t\). If an integer gap length exceeds \((1+\epsilon)t/\delta\), its first \(H\) positions following its starting \(a_j\) would be covered, a contradiction. Intersect the probability-one conclusions for countably many rational \(\epsilon>0\). Together with §2 this proves that \(\delta G(x)/t_x\to1\). In particular the strict inequality in the definition of goodness follows using a smaller rational slack than the given \(\epsilon\).

## 4. Fixed polynomial exponents with a controlled constant

Fix \(A>2\), put \(\theta=1/A\), and retain primes by (1). Partial summation of \(\sum_{p\le y}\log p\sim y\) gives mean retained count
\[
 \sum_{p\le y}\Pr(p\text{ retained})\sim y^\theta.
\]
Explicitly, outside the finite truncated ranges, integration of \(\theta v^{\theta-1}\) against \(d\vartheta(v)\) yields \(y^\theta+o(y^\theta)\). The fixed-relative-deviation Chernoff bound for this independent count is \(\ll_\eta e^{-c_\eta y^\theta}\), summable over integer \(y\). Borel–Cantelli and countably many discrepancies give that the actual retained count is \((1+o(1))y^\theta\) almost surely, first on integers and hence for all real \(y\) by monotonicity. Thus \(u_i\sim i^A\), \(\delta>0\), and \(\log P_{t+1}=A t\log t+O(t)\) almost surely. In what follows work on this probability-one event whenever invoking these deterministic consequences, but do not condition on it in the probability estimates.

Fix \(\lambda>A/(A-2)\). Choose constants \(\lambda'<\lambda\) and \(\xi>0\) with \((A-2)\lambda'>A+\xi\), and choose \(0<\eta<(\lambda-\lambda')/3\). For a fixed integer \(D\ge1\), use deterministic \(X_t=\exp((A+\xi)t\log t)\), \(c_\eta=\eta^A/4\), and \(B_m=\prod_{j=1}^{Dt}(m+j)\). For any outcome with \(\lfloor\lambda t/\delta\rfloor\le Dt\) eventually, choose \(J\) large (now depending on the outcome) with
\[
 D\sum_{i>J}1/u_i<(\lambda-\lambda')/3.
\]
If a block of \(H=\lfloor\lambda t/\delta\rfloor\) positions is fully covered, (3) for \(R=\lfloor\eta t\rfloor\) then leaves at least \(\lceil\lambda't\rceil\) positions for the moduli with \(i>R\), for large \(t\). Such moduli are distinct primes at least \(c_\eta t^A>Dt\) by \(u_i\sim i^A\). Hence each covers only one position, and all of these covering primes must divide \(B_m\). If the gap begins below \(x\), its start \(m<X_t\) eventually because \(x<P_{t+1}\). This implication holds for each outcome with \(H\le Dt\) and uses no probabilistic independence of \(J,R\) from the later choices.

For fixed \(m\le X_t\), the number of primes at least \(c_\eta t^A\) dividing \(B_m\) is \(O(t^2)\): its log-size is at most \(Dt\log(X_t+Dt)=O(t^2\log t)\), and such a prime costs \(\gg\log t\) in log-size. Each is retained with probability \(O(t^{1-A}\log t)\). Here \(p^{\theta-1}\log p\) is decreasing for \(p\) large and may be bounded at \(c_\eta t^A\). Thus the mean count of retained primes in this finite set is \(O(t^{3-A}\log t)\), with constants depending on the fixed parameters. Let \(r=\lceil\lambda't\rceil\). Its \(r\)-th binomial moment and \(r!\ge(r/e)^r\) give
\[
 \Pr(\#\{p\ge c_\eta t^A:\ p\text{ retained},\ p\mid B_m\}\ge r)
 \ \le\left(\frac{C t^{3-A}\log t}{r}\right)^r
 \ =\exp\bigl(-(A-2)r\log t+O(t\log\log t)\bigr).
 \tag{8}
\]
The event is over fixed \(m\) and the independent retentions, without conditioning on \(\delta\) or on the growth. Summing over the at most \(X_t+1\) starts is summable in \(t\) by the strict inequality defining \(\lambda'\) and \(\xi\).

Borel–Cantelli therefore excludes these necessary events for all large \(t\) at each fixed \(D\). Take the intersection over integer \(D\); every outcome in it with \(\delta>0\) has some \(D\) large enough to accommodate its own \(\lfloor\lambda t/\delta\rfloor\). The earlier deterministic reduction shows \(\limsup\delta G(x)/t_x\le\lambda\). Intersect over rational \(\lambda>A/(A-2)\) and use the lower bound of §2 to get (2). This is an upper bound in an explicitly specified independent model, not a general lower or upper bound for polynomially growing moduli.

## 5. A finite check of the lower-bound construction

For each of the five lists
\[
 (2,3,5,7,11,13),\quad (3,4,5,7,11,13),\quad (4,9,11,13,25,49),\quad
 (5,7,9,11,13,16),\quad (6,7,11,13,17,19)
\]
and each \(1\le t\le6,\ 0\le J<t\), enumerate the starting residues \(0\le m<P_J\) and find one with at most \(t-J\) surviving positions in the block of length \(\lfloor (t-J)/\delta_J\rfloor\). List those positions explicitly, assign them in order to the next moduli, and lift the representative by multiples of the previous partial product. In all 105 instances the representative was in \([1,P_t-1]\) and direct divisibility checks verified the resulting complete coverage. The largest period in this check was 6,306,300. This checks only the deterministic lower-bound construction and does not test the asymptotic random estimates.
