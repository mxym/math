# Reflecting the prime complement with divisor support through $N^{.4995}$

This note gives a smaller exponent for a **sufficient condition** for Goldbach. What remains is an estimate for the signed arithmetic sum. There is no assumption about zeros in the reduction.

We follow the reflection of [Aquila, Section 9.2](https://hexagonmath.org/2612.00985v2) and the idea of splitting at two small factors, tilting by rank and using a four-colour convolution from the [public Lean project, commit 63a7753c](https://github.com/CGandGameEngineLearner/goldbach-proofs/tree/63a7753c75788ae7c93568899f5429bff5c89b75/lean/Conjectures/Goldbach/AlpogeAquilaOddQuadraticSplineCapFourVariation). We give the argument for the floor estimate below, allowing larger support, a larger splitting point and a different error estimate than in [Proposition 88](SpectralWindow.md). The two numerical parts are [an integer lower bound for rejected lists](check_floor_event.py) and [a rational upper bound for variation](check_floor_window.py). Neither script searches for Goldbach pairs.

Use the central third $I$, $L=\log N$, $S=\mathfrak S(N)$ and $g_N=G/(S|I|)$ of [Proposition 77](SparseSignedTest.md). As there, $\Lambda_*(p)=\log p$ on primes and vanishes elsewhere. Write
$$
 \langle W\rangle=\frac{L}{S|I|}\sum_{\substack{n\in I\\(n,N)=1}}
                \Lambda_*(N-n)W(n),\qquad
 H_f(n)=\sum_{d\mid n}\mu(d)f((\log d)/L).
$$
For each test below let
$$
 B_\gamma=\langle\mu H_f\rangle
   =\frac{L}{S|I|}\sum_{\substack{d\le N^\gamma\\(d,N)=1}}
      \mu(d)f\left(\frac{\log d}L\right)
      \sum_{\substack{n\in I,\ (n,N)=1\\ d\mid n}}
                 \Lambda_*(N-n)\mu(n).
$$
Let $B_\gamma^c$ restrict the $n$-sum to composites having least prime factor above $N^{r_N}$, for any positive $r_N\to0$.

**Proposition 91.** In each row there is a nonincreasing $C^1$ piecewise quadratic $f$ on $[0,\infty)$ supported in $[0,\gamma]$, with $f(0)=1/2$, such that along even $N\to\infty$
$$
 \liminf (g_N+B_\gamma)=\liminf (g_N/2+B_\gamma^c)
            \ \ge\ \delta_\gamma=1-1.723V_* .
$$

| test | $\gamma$ | $V_*$ | $\delta_\gamma$ |
|---|---|---|---|
| 10 | .49950 | .578260 | .003658020 |
| 8  | .49960 | .554530 | .044544810 |
| 5  | .49975 | .514310 | .113843870 |
| 4  | .49980 | .498740 | .140670980 |

For instance $\limsup B_{.49950}\le .00365$ would imply $g_N$ is bounded away from zero. At the old exponent $.49975$, one can instead aim for $\limsup B_{.49975}\le .1138$ for the full sum. [The composite-only sum has weighted mean $1/2$](SignedMeans.md), so it cannot satisfy that uniform bound. Each test has its own weight. With the angular upper constant 4 in place of 3.446 the last row still gives a positive lower bound $.00252$. The reductions to sparse moduli in [Proposition 78](SparseSignedTest.md#3-testing-the-original-progressions-on-a-sparse-set) are available for the **full** $B_\gamma$ under that proposition's additional hypotheses.

## 1. Comparison and splitting the list

Take $\epsilon=1/5000$. For test $j$ put $h=j/20000$, $\gamma=1/2-h$. The rational arrays in `profile` in the [variation certificate](check_floor_window.py) define an odd $F$, with $F(0)=0$, $F'(0)=-1$. On the positive axis $F''$ vanishes outside $[j/4,48]$. On consecutive intervals with endpoints given in units of $1/4$, its initial values are given in millionths, then the first and last are adjusted to impose
$$
      \int_0^{48}F''(x)dx=1,\qquad \int_0^{48}x F''(x)dx=0.
$$
This makes $F,F'$ zero beyond 48. Partial integrals of the curvature from 0 are nonnegative at all nodes, hence $F'\ge-1$. Set
$$
 g(t)=\epsilon F((t-1/2)/\epsilon),\qquad
 f(t)=(1/2-t-g(t))1_{0\le t<1/2}.
$$
Then $g$ has support in $[.4904,.5096]$ and equals $1/2-t$ within distance $h$ of $1/2$. This proves the properties of $f$.

For a list $\mathbf t$ of $k\ge1$ positive coordinates of sum $R$ put
$$
 d\lambda_{k,R}=\frac{dt_1\cdots dt_{k-1}}{k!\prod_i t_i},\qquad
 J_{\mathbf t}(H)=\sum_{A\subseteq[ k ]}(-1)^{|A|}H\left(\sum_{i\in A}t_i\right),
 \qquad V(g)=\sum_k\int |J_{\mathbf t}(g)|d\lambda_{k,1}.
$$
Use [the small-factor estimate and reflection](SparseSignedTest.md#2-the-comparison), including the [angular upper input](../angular_prime_first_composite/Proof.md) with constant 3.446. Their proof uses only the regularity just checked, $f'(0)=-1$, $\gamma<1/2$, $g'(0)=0$ and the reflection identity. It gives
$$
 g_N+B_\gamma=1+\langle H_g\rangle+o(1)=g_N/2+B_\gamma^c+o(1),\qquad
 \limsup|\langle H_g\rangle|\le 1.723V(g).
$$
Here the factor $1/2$ in $1.723=3.446/2$ uses the zero first moment of $J(g)$.

Split at $18\epsilon$. Remove the smallest two coordinates below the split if there are at least two, otherwise remove all below it. Each removed $\epsilon x$ acts by $\Delta_xF(t)=F(t)-F(t+x)$, with measure $dx/x$. The factorials cancel the number of ordered choices and ties have zero measure. For $m=0,1,2$ removals the remaining coordinates total $R$ and have floor $c=\epsilon s$, in the following cases.

| $m$ | parameters | $R$ | $U$ in $H(t)=\epsilon U((t-1/2)/\epsilon)$ |
|---|---|---|---|
| 0 | $s=18$ | $1$ | $F$ |
| 1 | $0<x< s=18$ | $1-\epsilon x$ | $\Delta_x F$ |
| 2 | $0<x<s<18$ | $1-\epsilon(x+s)$ | $\Delta_x\Delta_s F$ |

Set $z=R/2\ge.4964$, $w=.0132$. Then $H$ is supported in $[R-.5096,.5096]\subseteq[z-w,z+w]$ and $H(R-t)=(-1)^{m+1}H(t)$. Thus $J_{\mathbf t}(H)$ can only be nonzero on the event $\mathcal A$ that $k+m$ is odd and a subset and its complement both have sum at most $.5096$. For $a=3/4$, $b=4/3$, Cauchy's inequality on the remaining lists gives
$$
 \left(\sum_k\int |J_{\mathbf t}(H)|d\lambda_{k,R}\right)^2
 \le \left(\sum_k b^k\int 1_{\mathcal A} d\lambda_{k,R}\right)
      \left(\sum_k a^k\int J_{\mathbf t}(H)^2d\lambda_{k,R}\right). \tag{1}
$$
All such integrals over remaining lists impose the floor $c$. We estimate the two parentheses separately.

## 2. Delay estimates

Use locally finite measures
$$
 P_{\theta,c}=\delta_0+\sum_{j\ge1}\frac{\theta^j}{j!}
             (1_{t\ge c}\,dt/t)^{*j},\qquad
 C_\theta(v)=P_{\theta,1}([0,v])
$$
with $C_\theta=0$ on the negative axis. Marking a coordinate by its size gives the continuous density
$$
      p_{\theta,c}(t)=\theta C_\theta(t/c-1)/t \qquad(t>0).
$$
For $\theta>0$, $C_\theta(v)v^{-\theta}$ is nonincreasing by this formula and has limit $K_\theta/\theta$, where $K_\theta=e^{-\theta\gamma_E}/\Gamma(\theta)$. Indeed the Laplace transform gives
$$
 \int_0^\infty \sigma^\theta C_\theta(u/\sigma)e^{-u}du
 =\sigma^\theta\exp\left(\theta\int_\sigma^\infty e^{-u}\frac{du}{u}\right)
 \ \longrightarrow\ e^{-\theta\gamma_E}.
$$
On the left use dominated convergence with majorant $(1+u^\theta)e^{-u}$ for $0<\sigma<1$. We use $.529<K_a<.530$ and $.518<K_b<.520$.

For $v>1$, $C_\theta(v)/C_\theta(v-1)\le 1+\theta/(v-1)$ by integrating the density over the last unit interval. If this ratio is at most $1+A/v$, the derivative of $C_\theta(v)/(v+A)^\theta$ is nonnegative. We obtain
$$
 C_\theta(v)\le (K_\theta/\theta)(v+A)^\theta,\qquad
 (\theta,A,v)=(a,1,v\ge4)\quad\text{or}\quad (b,1.35,v\ge81).
 \tag{2}
$$
In the reverse direction the same ratio for $b$ is at least
$1+(b/v)(1-1/(v-1))^b$ for $v\ge 2$, by the lower bound $b C_b(v-2)/v$ for the increment and the monotonicity above. This exceeds $1+1.08/v$ for $v\ge9$, so
$$
 C_b(v)\ge (K_b/b)(v+1.08)^b\qquad(v\ge9).
$$

The first part of [the integer certificate](check_floor_event.py) proves
$$
 |C_{-b}(v)|<.06\quad(7\le v\le9),\qquad
 b(C_b(u-1)-|C_{-b}(u-1)|)>.520u^b\quad(3\le u\le10).
$$
For clarity, the cells of length $1/n$, $n=40000$, use $C=1$ up to 1. On cell $j\ge n$ the increment is enclosed by bounding $\theta C$ on cell $j-n$ and dividing by an element of $[j,j+1]$. Adding the hull of the increment bounds and 0 to the left endpoint encloses the entire cell. Endpoint updates use the increment bounds alone. The certificate rounds outwards in units of $10^{-12}$ and cubes the comparison after clearing denominators.

The $.06$ estimate persists for $v>9$. At a first exit, $|C_{-b}(v)-C_{-b}(v-1)|\le .06 b/(v-1)<.06$ by integration. The derivative $-b C_{-b}(v-1)/v$ would point strictly inwards. For $u\ge10$ the gain $K_b((u+.08)^b-u^b)$ exceeds $.06 b$. Thus for either parity sign
$$
 \begin{split}
 p_{b,c}(t)\pm p_{-b,c}(t)&\ge K_b c^{-b}t^{b-1}\qquad(t\ge 3c),\\
 p_{b,\eta}(1)\pm p_{-b,\eta}(1)&\le 1.002 K_b\eta^{-b}
                    \qquad(0<\eta\le.003627).
 \end{split} \tag{3}
$$
The second estimate uses (2) and $(1+.35\eta)^b+.08\eta^b/.518<1.002$.

We also need $Q=P_{-a,c}=\delta_0-\rho$ with $\rho$ a probability measure. Positivity of $C_{-a}$ follows at once by excluding a first zero using
$$
 v C_{-a}(v)=\int_0^v C_{-a}(r)dr-a\int_0^{(v-1)_+} C_{-a}(r)dr .
$$
It is nonincreasing and $v^a C_{-a}(v)$ is nonincreasing for $v\ge1$, so it tends to zero before multiplication by $v^a$. In particular $\rho((u,\infty))=C_{-a}(u/c)$ and
$$
 C_{-a}(v)\le v^{-a}\quad(v>0),\qquad
 C_{-a}(v)\le .6 v^{-a}\quad(v\ge3).
$$
For the latter use $C_{-a}(3)=1-a\log 3+a^2\int_0^1\log(1+t)/(2+t)\,dt$. The variation certificate uses upper rectangles with 100 intervals for this last integral and encloses both $K$ constants.

## 3. Which lists admit a split near half?

For the first factor of (1) we prove the bound
$$
       \frac{K_b}{2}c^{-b}R^{b-1}v . \tag{4}
$$
Scaling the coordinates to total 1 costs $1/R$ in the density. The table uses upper bounds $U_0\ge .5096/R$ and $\eta_0\ge\eta=c/R$.

| case | $U_0$ | $\eta_0$ | $v$ |
|---|---|---|---|
| $m=0$ | .509600 | .003600 | .383 |
| $m=1$ | .511500 | .003615 | .391 |
| $m=2$, $s\le1.25$ | .510100 | .000251 | .376 |
| $m=2$, $1.25<s\le5$ | .510700 | .001003 | .380 |
| $m=2$, $5<s\le10$ | .511700 | .002010 | .388 |
| $m=2$, $10<s\le18$ | .513300 | .003627 | .400 |

Normalize the unit-total mass of a fixed parity by $K_b\eta^{-b}/2$. By (3) its normalized mass is at most $1.002$. We remove two disjoint families that cannot be split. We can round $U_0$ and $3\eta_0$ up to $U_1$ and $t_0$ on the mesh $1/M$, $M=4000$.

First, a single coordinate exceeding $U_1$ is unique. Leaving residual mass $z'\ge t_0$ of the required parity and using (3) removes at least
$$
 D_1=\int_{t_0}^{1-U_1} b\,\frac{(z')^{1/3}}{1-z'}\,dz'.
$$
Second, mark a largest coordinate $x\in(U_1/2,1-U_1)$ and a group of coordinates in $A_x=(U_1-x,x)$ whose sum $y$ exceeds $U_1$. Require $z'=1-x-y\ge t_0$. Every remaining coordinate is at most $z'<1-U_1-x<U_1-x$, so the group is unique. All its members exceed the floor since $U_1-x>2U_1-1>\eta$. A part of mass at most $U_1$ containing $x$ cannot carry any member of the group, and the other part cannot carry the entire group. Marking the group cancels the choice factors except for its own factorial. Apply (3) to the remaining parity for every choice of group size. With $m_A$ the continuous density of $\sum_{j\ge1}b^j(1_A(t)\,dt/t)^{*j}/j!$, this removes at least
$$
 D_2=\int_{U_1/2}^{1-U_1} b\,\frac{dx}{x}
      \int_{U_1}^{1-x-t_0} m_{A_x}(y)(1-x-y)^{1/3}dy ,
$$
where empty ranges give zero.

Here are details of the lower sums in `event`. Set $u=MU_1$. When $Mx\in[i,i+1]$, use the smaller interval $A=(d/M,i/M)$, $d=u-i$. The identity
$$
   y m_A(y)=b1_A(y)+b\int_{y-A}m_A(t)dt
$$
gives lower bounds for $My\in[j,j+1]$, ignoring endpoints, by the recursion
$$
 v_j=\frac{4}{3(j+1)}
     \left(M1_{d\le j<i}+\sum_{k=\max(0,j+1-i)}^{j-d-1}v_k\right),
 \qquad v_j=0\quad(j<d).
$$
Indeed the indicated whole cells always lie in $y-A$. Use $(M-i-j-2)/M$ as a lower bound on $z'$ and include only whole cells above $t_0$ for the dust. Round down at every step. The script verifies $1.002-D_1-D_2<v$ by integer comparisons in each row. This proves (4).

## 4. Four colours and the error in freezing the density

Write $P=P_{a,c}$ and $p=p_{a,c}$. The second factor of (1) is the convolution density at $R$ of
$$
   H(x+u)H(x+v)\,P(dx)P(dy)Q(du)Q(dv),\qquad x+y+u+v=R. \tag{5}
$$
This follows by expanding the two subsets. Coordinates in both, neither, only the first and only the second give respectively $x,y,u,v$ with signs $+,+,-,-$. Each colour admits the empty group. Densities below can equivalently be evaluated by expanding the finite list of convolution terms through $R$ and solving for one continuous variable.

Put $l=(u+v)/2$. On the support of (5),
$$
 |u-v|\le2w,\qquad x=z-l+d',\quad y=z-l-d',\quad |d'|\le w .
$$
We compare (5) to
$$
        p(z)^2\int_{\mathbb R}\left(\int H(x+u)Q(du)\right)^2dx. \tag{6}
$$
We claim the absolute difference is at most
$$
     K_a^2 c^{-2a}z^{2a-2}\big(.0025+4.2 c^a\big)\|H\|_2^2. \tag{7}
$$

**Near region $l\le.2$.** Both $x,y\ge.2832$, also for the extended integral in (6). In this range $p$ is decreasing and log-convex. Indeed
$$
 (\log p)'(t)=-1/t+\frac a{t-c}
             \frac{C_a(t/c-2)}{C_a(t/c-1)} .
$$
The ratio is at most 1 and increasing since $C_a$ is positive and concave there. For the latter, $C_a'(v)=a C_a(v-1)/v$ decreases for $v\ge5$, directly by differentiation. The log derivative of $p$ therefore increases with derivative at least $1/t^2-a/(t-c)^2>0$. Also $p(t)t^{1-a}$ increases by the argument of (2) and its log derivative is bounded above by $ac/(t(t-c))$. Only one of $x,y$ can exceed $z$, by at most $w$. Hence
$$
 1\le \frac{p(x)p(y)}{p(z)^2}
 \le e^{acw/(z(z-c))}
       \left((1-l/z)^2-(w/z)^2\right)^{-1/4}
 \le 1+.000625+1.5l .
$$
For the last bound take $z=.4964$, $c=.0036$. The middle expression is convex in $l$ and is less than $1.00033$ and $1.295$ at the two endpoints. Apply Cauchy's inequality in $x$ to the product of translates of $H$. The total variation of $Q$ is 2 and $u,v\le .214$ in this region. By Section 2,
$$
 \int_0^{.214} u\,\rho(du)
 =a c\int_0^{.214/c-1} C_{-a}(v)\,dv\le 1.23 c^a .
$$
For the inequality integrate the majorants $1,v^{-a},.6v^{-a}$ on the ranges split at 1 and 3. Thus the cost in units of $p(z)^2\|H\|_2^2$ is at most $.0025+3.69c^a$. By (2), $p(z)\le K_a c^{-a}z^{a-1}$.

**Far region $l>.2$.** We have $u,v>.1868$. In (6) the mass cost after Cauchy is bounded by $(.6/.1868^a)^2c^{2a}<5c^{2a}$. In (5), $x,y\le .3132$. The two $Q$ variables have densities at most $9 c^a$ in absolute value by Section 2, since $a\cdot .6/(.1868(.1868-.0036)^a)<9$. For fixed $x,y$ solve for $v$ and integrate in $u$. Cauchy gives the cost $81 c^{2a}\|H\|_2^2$ before integrating $x,y$. Now
$$
 P([0,.3132])\le K_a c^{-a}(.317)^a/a
$$
by (2), including the atom. In units of $K_a^2c^{-2a}z^{2a-2}\|H\|_2^2$, the resulting cost is at most $(9/a)^2(.317)^{2a}\sqrt{.5}\,c^{2a}<20c^{2a}$. Combining both regions and using $25(.0036)^a+3.69<4.2$ proves (7).

The continuous part of $Q$ is integrable by Section 2. For $\xi>0$,
$$
 \left|\int e^{i\xi u}Q(du)\right|^2
 =\lim_{\tau\downarrow0}\left|\exp\left(-a\int_c^\infty
                    e^{(-\tau+i\xi)u}\frac{du}u\right)\right|^2
 =\exp(2a\operatorname{Ci}(c\xi)),
 \qquad \operatorname{Ci}(t)=-\int_t^\infty\frac{\cos r}{r}dr .
$$
The series is absolutely integrable for $\tau>0$, and integration by parts controls the oscillatory tail uniformly. In particular the multiplier is at most 4. By Plancherel, (4), (6), (7) and scaling $H(t)=\epsilon U((t-1/2)/\epsilon)$, the square root in (1) is bounded by
$$
 \begin{split}
 C_v&=\epsilon^{1/12} K_a\sqrt{K_bv/2}\, (.4964)^{-1/4},\\
 E_s(U;v)&=C_v s^{-17/12}
 \left[\int_0^\infty |\widehat U(\xi)|^2
 \left(e^{(3/2)\operatorname{Ci}(s\xi)}+.0025+4.2(\epsilon s)^a\right)
                     \frac{d\xi}{\pi}\right]^{1/2},
 \quad \widehat U(\xi)=\int_{\mathbb R} U(x)e^{-i\xi x}dx.
 \end{split}
$$
Here $a+b/2=17/12$, $R^{b-1}\le1$ and $z\ge.4964$. In particular the required bound is reduced to
$$
 V(g)\le E_{18}(F;.383)+\int_0^{18} E_{18}(\Delta_xF;.391)\frac{dx}{x}
    +\int_0^{18}\int_0^s E_s(\Delta_x\Delta_sF;v(s))\frac{dx}x\frac{ds}s. \tag{8}
$$

## 5. Enclosing (8)

The script uses `python-flint==0.9.0`. It rounds upper endpoints of 240-bit Arb enclosures up to dyadics and then uses integers for all large sums, polynomial products and upper square roots.

**Small shifts.** The rational checks imply $\|F'\|_\infty\le4$, $\|F'\|_2<42$, $\|F''\|_2\le1.1$. Put $h_0=18e^{-16}$. By integrating the first or second derivative, the norms of the two differences are at most $42x$ and $1.1xs$ respectively. The square root of the multiplier in (8) is at most $2.03$ since $4+.0025+4.2(.0036)^a<2.03^2$. The contribution of $x<h_0$ to both integrals, including $s<h_0$, is at most
$$
 C_{.400}\cdot 2.03\left(42\cdot18^{-17/12}h_0+
    1.1(12/7+12/5)h_0^{7/12}\right).
$$

**Frequency panels.** Use $d=1/240$, $r=e^d$ and logarithmic steps $d$ from $e^{-10}$ through $e^{12}$. Let $d\nu=|\widehat F(\xi)|^2d\xi/\pi$. For each panel $[\alpha,\beta]$ below $e^6$, compute $m_0=\int d\nu$ and $m_1=\int \xi\,d\nu$. Assign the right node mass $(m_1-\alpha m_0)/(\beta-\alpha)$ and the left node the remaining mass. This exactly integrates affine functions of $\xi$.

For positive knots $p_i$ and jumps $c_i$ of $F''$ there, jump symmetry gives
$$
 |\widehat F(\xi)|^2=\frac{2}{\xi^6}\sum_{i,j}c_ic_j
 \big(\cos((p_i-p_j)\xi)+\cos((p_i+p_j)\xi)\big).
$$
The primitives $I_m$ of $\xi^{-m}\cos(\omega\xi)$, $t=\omega\xi$, $\omega\ge0$, are obtained by
$$
 I_1=\operatorname{Ci}(t),\quad I_2=-(\cos t+t\operatorname{Si}(t))/\xi,
 \quad
 I_m=\frac{-\cos t+t(\sin t-t\xi^{m-3}I_{m-2})/(m-2)}
               {(m-1)\xi^{m-1}}\quad(3\le m\le 6).
$$
At frequency parameter zero omit terms multiplying $I_1$ by zero. The $I_6$ combination vanishes at zero by integrability and its odd Laurent expansion. This gives the mass below $e^{-10}$, which is placed on the first node and also counted in the error for the first cell. This is an upper bound since all the multipliers increase there. Above $e^6$ the check $2\sum|c_i|\le 3/2$ permits $|\widehat F|^2\le9/(4\xi^6)$ and we give **both** nodes the entire upper mass of the panel. Beyond $e^{12}$ we use $81\cdot(9/4)e^{-60}/(5\pi)$ as an upper bound for the weighted integral. The factor $81$ exceeds $5\cdot4^2r^{17/12}$.

**Averaging on shift cells.** For $s,x$ use logarithmic steps $d$ between $h_0$ and 18 with geometric midpoints $s_0,x_0$. Treat $s=18$ as a singleton for the first two terms of (8). Take the upper endpoint $s_1$ for $v(s)$ and for the additive error in the kernel. Write
$$
  K(y)=e^{(3/2)\operatorname{Ci}(y)}+.0025+4.2(\epsilon s_1)^a,\qquad
  A(y)=2(1-\cos y).
$$
The integrand against $\nu$ after squaring and extracting $C_v^2s_0^{-17/6}$ is bounded by
$$
   (s/s_0)^{-17/6} B(s\xi)D(x\xi).
$$
Here $B=KA$ with two differences and $B=K$ otherwise, $D=A$ with at least one difference and $D=1$ otherwise. Use Cauchy in the log-shift variables. Each whole cell contributes at most its volume times the root of this averaged squared bound, with the extracted factor restored. On a diagonal cell integrate the square over the whole rectangle and multiply the resulting whole-cell estimate by $.708>1/\sqrt2$ to cover the half used in (8).

**Error per panel.** Put $W=s_0\alpha r^2$, $W_x=x_0\alpha r^2$. They bound the two arguments on the panel and cell, and $W_x\le W$. For a singleton $s=18$ the code allows an extra factor $r^{1/2}$ in $W$. Put $U(y)=\min(4,y^2)$, $P=5U(W)$ if $B=KA$ and 5 otherwise, $T=U(W_x)$ if $D=A$ and 1 otherwise. In the following table divide $B$ and its absolute log derivatives by $P$, and $D$ and its absolute log derivatives by $T$. With $\partial=y\,d/dy$ the bounds are

| function | value | $|\partial|$ | $|\partial^2|$ |
|---|---|---|---|
| $B/P$ | 1 | $3.2+W/2$ | $10.6+2.4W+W^2$ |
| $D/T$ | 1 | $2+W/2$ | $4+W^2$ |

Indeed $K\le5$, $|\partial K|\le6$, $|\partial^2 K|\le9+6W$. For $A$ use $|\sin y|\le\min(1,y)$, separating the cases in $U$.

The ordinary linear interpolation error in $\xi$ for the product at the shift midpoints is bounded after division by $PT$ by
$$
 \frac{(r-1)^2}8(32.6+8.6W+2.5W^2).
$$
This uses $\xi^2 f''=(\partial^2-\partial)f$. The difference between the midpoint and the log-cell average at each frequency costs at most
$$
 \frac{r^{17/12}d^2}{24}(42.8+5.4W+2W^2)
$$
by the one-variable midpoint remainder applied successively, including the factor $(s/s_0)^{-17/6}$. Their sum is at most $d^2(7+2W+W^2/2)$. Thus the code uses the node masses for the midpoint evaluations and panel masses times $PTd^2(7+2W+W^2/2)$ for the error. In the two-shift term the $x$-variable enters these two sums through translates of a single array in each. Multiplying the reversed row polynomial by the corresponding array polynomial computes all the dot products exactly.

Upper bounds in millionths, with each component and the total rounded up separately, are

| test | no removal | one | two | small shifts | total |
|---|---|---|---|---|---|
| 10 | 76404 | 116584 | 384827 | 439 | 578252 |
| 8  | 67240 | 104275 | 382573 | 439 | 554526 |
| 5  | 51193 | 82249 | 380419 | 439 | 514298 |
| 4  | 45001 | 73565 | 379725 | 439 | 498728 |

These give the claimed $V_*$ and complete the proof of the comparison. $\square$
