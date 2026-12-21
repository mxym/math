# Three marked factors removed before applying the divisor test

Use the squarefree rough multipliers $a$, prime-pair counts $X_a$, $g_N=X_1$, $V_\eta=\sum_{a>1}(X_a-1)^2/a$ and off-diagonal four-prime count $Q_\eta$ of [Theorem 45](FourPrimeVariance.md). Their normalization is also given at the start of [Proposition 100](CenteredMarks.md). In particular $a=1$ occurs in neither $V_\eta$ nor $Q_\eta$.

**Proposition 107.** With the same distribution inputs as Proposition 100, on every sequence of even targets on which $g_N\to g$ finite, we have
$$
 \begin{split}
    \liminf_{\eta\downarrow0}\liminf_N V_\eta
       &\ge 1.0176(1-g)^2,\\
    \liminf_{\eta\downarrow0}\liminf_N
        (Q_\eta-e^{-\gamma_E}/\eta)&\ge 1-2g+1.0176(1-g)^2.
                                                                    \tag{1}
 \end{split}
$$
The previous coefficient was $1.007$. A sequence with vanishing central prime-pair density requires at least $2.0176$ in the second line. We have no upper bound at this additive precision.

The change is to use a Möbius divisor test on the **quotient** after the matched marks are removed. This permits the last divisor to be larger than a marked prime. The different assignments can now have substantial covariance. Section 2 computes it, and Section 3 bounds its cost.

## 1. Centering the test on the residual list

Let $\lambda_T$ be the simplex measures of [Proposition 100, `2](CenteredMarks.md), $\lambda=\lambda_1$, and denote the alternating subset sum by $J_{\mathbf t}(\psi)$. As there,
$$
 \int J(\psi)\,d\lambda_T=-\psi'(0),\qquad
 \int J(\psi)J(\varphi)\,d\lambda_T=\int_0^T\psi'(v)\varphi'(v)\,dv .
                                                                    \tag{2}
$$
For a list $X$ of $r$ labels write $s_X=\sum_{x\in X}x$ and $d\nu_r(X)=\prod_{x\in X}(dx/x)/r!$, with the empty list of mass one. Use a finite symmetric family of boxes for $r=3$, with coordinates bounded away from zero. For each box let $y_i$ be the upper endpoints and $U$ another length. Require $\sum y_i<1/2$ and that $(y_1,y_2,y_3,U)$ meet the four strict packing inequalities [Proposition 100, (2)](CenteredMarks.md#1-which-prime-factors-can-be-used-together) for every source length there. We use $U\le .32$ without any ordering relative to the $y_i$. In the calculation the boxes also satisfy $\sum y_i+U\le .555$.

Choose symmetric tests $\psi_X$ constant near zero, vanishing at and beyond $U$. Their negative derivatives have the form
$$
        -\psi_X'(v)=h(X,s_X+v),\qquad
        h(X,u)=0\ \text{unless}\ \tfrac12<u<1-s_X.                  \tag{3}
$$
Also $h=0$ outside the chosen boxes. First use smooth tests satisfying the derivative conditions of [Theorem 20](BothComposite.md), fixed on finitely many subboxes, then take the bounded limits described below. Form
$$
 C_h(\mathbf t)=\frac1{3!}\sum_{B\subset[3]}(-1)^{|B|}
  \sum_{\iota:B\hookrightarrow [k]}
     \int J_{\mathbf t\setminus\iota(B)}(\psi_X)
        \prod_{i\in B}\delta_{t_{\iota(i)}}(dx_i)
        \prod_{i\notin B}\frac{dx_i}{x_i}.                           \tag{4}
$$
Here $k$ is the rank of $\mathbf t$ and $\setminus$ deletes the indicated positions. Thus the matched entries are absent inside the alternating sum. We may use the same formula with other fixed ranks of marks in the covariance calculation.

For the smooth versions and the lists $\mathbf t(a)$ of Theorem 45,
$$
 \lim_{\eta\downarrow0}\limsup_N
 \left|\sum_{a\in\mathcal A_\eta}
          (X_a-1) C_h(\mathbf t(a))/a\right|=0.                       \tag{5}
$$
For the $X_a$ side repeat [Proposition 100, `1](CenteredMarks.md) with the following changes. For the matched primes of product $b$ in a supplement $n=N-p$, apply $S_\psi$ to $n/b$. Opening a divisor $d$ gives modulus $bd$ exactly. Even if $d$ contains one of the marked primes, the corresponding prime square must then divide $n$. Such terms cost a power in the physical and principal sums since the marked primes exceed $N^\epsilon$ for some fixed $\epsilon>0$. In grouping the modulus factors for [Lichtman, Proposition 5.2](https://arxiv.org/html/2309.08522v1#S5), a group containing $d$ has bounded coefficient. There are boundedly many ways to choose its labelled prime slots among the primes above $N^\epsilon$, after which $d$ is determined. The groups are independent, allowing repeated labels with the same negligible cost. For every proper subset of the labels the original packing still works by deleting the missing lengths. We do **not** need the proper subset and the divisor to have total exponent below $1/2$. The remaining distribution cases are those in Proposition 100, since the total exponent never exceeds $.555$. In the model, removing $d$ sharing a mark and then restoring it for the unrestricted Möbius sum costs a power. Use the harmonic cancellation for a test flat near zero as in that proof.

For the absolute tail in passing to squarefree rough supplements, a matched prime is larger than the rough cutoff when $\eta$ is small. If such a prime occurs twice, count the square directly. Otherwise the test on the quotient equals a divisor test on $n$ with kernel
$$
      \prod_{i\in B}(1-\tau_{t_i})^{-1}\psi,\qquad
                  \tau_x\psi(v)=\psi(v+x)
$$
where the $t_i$ in this formula are the matched prime logarithms. On $v\ge0$ the inverse is a finite geometric sum with uniformly bounded length because every mark has fixed positive lower exponent. The pointwise finite-difference bounds of Theorem 20 therefore apply uniformly, also for the other square factors. The number of mark choices per integer is bounded. Now insert the sum of prime logarithms and pass to $\mathbf t(a)$ as in [Proposition 100, `2](CenteredMarks.md). In the ordinary integral the matched positions remove total at most $1/2$, so (2) gives zero. This proves (5).

With $A=J((1-2v)_+)$ understood by smooth approximation as there,
$$
 A((1))=1,\quad \|A\|^2=2,\quad
 C_h((1))=\int h(X,u)\,du\,d\nu_3(X)=:m,\qquad
                  \langle A,C_h\rangle=0 .                         \tag{6}
$$
Only unfilled slots can contribute at the atom. For the last identity, removing the matched entries in $A$ gives a product of $1-\tau_{x_i}$ acting on its kernel. Summing over the matched and unfilled choices with the signs of (4) leaves translation by $s_X$. The derivative of the translated ramp is disjoint from (3). The upper endpoint in (2) does not interfere since $1-s_X>1/2$.

## 2. Covariance with partial overlaps

For $h$ of rank $r$ and $k$ of rank $j$ constructed as above the formula is
$$
 \langle C_h,C_k\rangle=
 \sum_{l=0}^{\min(r,j)}
  \int_{\substack{Z,X,Y,u\\s_Z+s_X+s_Y<u}}
     h(Z\cup X,u)\,k(Z\cup Y,u)\,
       d\nu_l(Z)d\nu_{r-l}(X)d\nu_{j-l}(Y)\,du .                      \tag{7}
$$
List union denotes concatenation. In particular the overlap terms of all sizes are present.

Expand (4) twice and classify the shared matches by their partial bijection, using $Z$ for these labels. There are $\binom rl\binom jl l!$ choices. $X,Y$ are the two lists of remaining labels, including those not filled. Remove from the original simplex the union of the entries matched by either assignment. Its factorial cancels against the number of injections as in Proposition 100. Its remaining total $R$ is positive, since each complete mark list has sum strictly below $1/2$.

Write $A=Z\cup X$, $B=Z\cup Y$ just in this calculation. In the first test the labels matched only by the second assignment now act by $1-\tau_y$ on $\psi_A$, and in the second test those matched only by the first act by $1-\tau_x$ on its kernel. The shared matches act on neither residual test. In (2) we may extend the upper endpoint $R$ to infinity **before** summing over the choices of matched and unfilled positions. Indeed
$$
 R\ge1-s_A-s_B.
$$
If both derivatives at $v\ge R$ after any of the nonnegative translations were nonzero, (3) would require $v<1-2s_A$ and $v<1-2s_B$. This contradicts $v\ge1-s_A-s_B$.

All unshared choices can therefore be summed separately. For $y\in Y$, the unfilled and matched alternatives leave $1-(1-\tau_y)=\tau_y$ on the first test, and likewise for $x\in X$ on the second. Each shared match has sign $+1$. The two derivative arguments in the coordinates of (3) now coincide at $u=v+s_Z+s_X+s_Y$. This proves (7), with the factorials in $\nu$ coming from the choices of bijection. Bounded approximation suffices for the discontinuous $h$ below. In detail one first uses finite subboxes with smooth derivatives on a slightly shrunken common interior of the permitted $v$ interval, then refines the subboxes and shrinks the smoothing widths. These tests satisfy (3) and converge off the walls, including for shared coordinates because the interval endpoints in $u$ have measure zero. All integrals in (7) are over finite mark measures and bounded $u$. Thus (7) and (6) pass to the limit. In applying (5) take the limits in $N,\eta$ **first** for each smooth test.

## 3. Bounding overlaps by positive row sums

Use $r=j=3$. At fixed $u$ the symmetric nonnegative integration kernel in (7) has row operator
$$
  (K_u w)(A)=
     \sum_{B\subseteq A} \int_{s_Y<u-s_A}
                 w(B\cup Y,u)\,d\nu_{3-|B|}(Y).                      \tag{8}
$$
A subset here means a choice of labelled positions. Integrating $h(A,u)(K_u k)(A)$ against $d\nu_3(A)du$ recovers (7) including its binomial coefficients. Restrict the kernel to permitted lists at each $u$. Choose any positive $w$ there and $0\le h\le w/(K_u w)$, setting $h=0$ off the permitted set. Then
$$
     \|C_h\|^2\le\int h^2(K_u w)/w\,d\nu_3du\le m.                    \tag{9}
$$
For the first inequality apply $2ab\le a^2t+b^2/t$ to each pair of values with $t$ the second row weight divided by the first. The full matching includes $w(A,u)$ itself in (8), so $h\le1$.

For $P_*=A+2C_h$ with the ramp $A$ of (6) this gives
$$
        p_0=P_*((1))=1+2m,\qquad \|P_*\|^2\le2+4m.
$$
Apply (5) and its ramp version from Theorem 45. Removing $a=1$ and using Cauchy on the other multipliers gives
$$
   (\liminf_{\eta\downarrow0}\liminf_N V_\eta)(\|P_*\|^2-p_0^2)
                          \ge (1-g)^2p_0^2.
$$
As in Proposition 100 first do this for the smooth tests before the limiting approximations. The case of infinite lower limit needs no estimate. One has $m<1/2$, for example from $h\le1$ and the volume bound $.055\log^3(576/26)/6<.28$. Hence the resulting coefficient on $(1-g)^2$ is at least $(1+2m)/(1-2m)$. The [integer certificate](check_residual_marks.cpp) gives $m\ge .004376656110$. This proves (1) by the last identity in Theorem 45.

## 4. Details for reproducing the integer bound

Compile and run with

```sh
clang++ -O3 -std=c++17 check_residual_marks.cpp -o /tmp/residual_marks
/tmp/residual_marks
```

There are $6\,357\,392$ candidate sorted boxes. All numbers in the calculation below except the harmonic weights are given in grid units of $1/d$, $d=1800$. Each box has three intervals $(x_i-1,x_i]$, $27\le x_1\le x_2\le x_3\le576$, with $s=\sum x_i$. Include all distinct permutations. The last length $q$ passes the same inward-rounded integer packing test as in [Proposition 100, `4](CenteredMarks.md#4-integer-certificate-for-the-boxes), and $q\le576$, $s+q\le999$. Only boxes with a verified $q$ matter. Missing an assignment or discarding a box does not affect the lower bound.

Use layers $(l,t]$ with $l=900,904,\ldots,996$ and $t=l+4$. In a layer keep boxes with $s+t<d$, using them only on
$$
                         l<du\le \min(t,s+q-3)
$$
when this is nonempty. This ensures (3) and $u-s_A\le q/d$ for every point of the box. Take $w$ constant on each such box and layer. For an upper bound on (8) allow every other box active **anywhere** in that layer and test the additional coordinates $Y$ by the sum of their lower grid endpoints against $\min(q,t-s+3)$. Rounding both quantities down to multiples of four for the comparison only enlarges the accepted set.

The table `pre` is indexed by the intervals of the shared entries and the lower sum of additional intervals. The insertion `fill` uses each shared **multiset** once. For the additional entries in intervals with upper endpoints $z_i$, their harmonic mass including all orders is at most
$$
                   \frac{1}{\prod_i(z_i-1)\prod_j b_j!}
$$
where $b_j$ are the multiplicities among these additional intervals alone. This follows from $\log(z/(z-1))\le 1/(z-1)$. The table rounds each weighted insertion upwards and uses prefix sums. The query `row` uses each shared **subset of positions** once, even for repeated intervals, and includes the own weight for the complete matching. This implements (8) with the correct multiplicities on both sides.

Start the positive weights at $10^{12}$. If $R$ is the computed row upper bound, take $h=\lfloor 10^{12}w/R\rfloor/10^{12}$ and set the next weight to $\max(1,\lfloor10^{12}w/R\rfloor)$. This is just a way of choosing five admissible tests, with no convergence required. For the mass use the layer width divided by $d$ and the harmonic lower product $1/(\prod x_i\prod b_j!)$ for the three intervals, by $\log(x/(x-1))\ge1/x$. Round down at scale $10^{24}$ per box. Use the best of the five totals separately on each disjoint layer, which is allowed because (7) uses one common $u$.

For the integer ranges, the three-factor denominators with multiplicities are at most $6\cdot576^3<2^{31}$. A table sum at one key is at most $10^{12}\max_{1\le j\le3}(\sum_{i=26}^{575}1/i)^j/j!$ plus at most $7\cdot6\,357\,392$ rounding units. Thus adding eight such bounds fits unsigned 64-bit arithmetic. The numerator products and the final scaled comparison fit unsigned 128-bit arithmetic, using $m<.28$ above. The printed integer lower bound on $10^{12}m$ is $4376656110$, and the program checks $40352m>176$ on its rounded lower sum.
