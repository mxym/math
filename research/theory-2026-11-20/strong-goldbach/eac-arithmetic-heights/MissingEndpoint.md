# Recovering the endpoint after deleting arbitrary shifts

Write $V_N$ for the uniformly bounded functional on $C^4[1,8]$ of [Theorem 37](MovingRealShifts.md). Put
$$
 U_N(z)=V_N(x^z),\qquad u_N=U_N(0).
$$
In this note $U_N$ denotes a function, not the set of units. For the shifted arithmetic discrepancy $D_N$ with the **full Euler product** we have
$$
    u_N=g_N-1+O_A(L^{-A}),\qquad U_N(j)=D_N(j)+O_A(L^{-A})\quad(j\ge1).  \tag{1}
$$
All implied constants may depend on the fixed central weight. The second estimate is absolute and uniform in positive integers $j$. Define
$$
   D_*=\lfloor K^2 m^3 (\log K)^6\rfloor,
   \qquad 1\le m\le K,
$$
for integers $K,m$. Let $\mathcal E$ be **any** set of at most $m$ integers in $[K,D_*]$. Put
$$
     H=1+\max_{K\le j\le D_*,\ j\notin\mathcal E}|D_N(j)|.
$$

**Theorem 56.** Uniformly in large $K,N$ and all these choices,
$$
 \begin{split}
    |U_N(j)-u_N|&\ll (j/K)H\quad(1\le j\le K,\ j\text{ integral}),\\
    |V_N((\log x)^d)|&\ll_d K^{-d}H\quad(d\ge1\text{ fixed}).           \tag{2}
 \end{split}
$$
There is no hypothesis on the prime-semiprime count. In particular, for fixed $0<\alpha,\beta<1$ and $\epsilon>0$, at least one of the following holds for each sufficiently large $K,N$.

* More than $\lfloor K^\alpha\rfloor$ indices in $[K,K^{2+3\alpha+\epsilon}]$ satisfy $|D_N(j)|>K^\beta$.
* **Every** integer $1\le j\le K^{1-\beta-\epsilon}$ satisfies
$$
                 D_N(j)=g_N-1+O_{A,\epsilon}(K^{-\epsilon}+L^{-A}).    \tag{3}
$$

An equivalent useful change of parameters gives a direct exclusion test. For each fixed $\epsilon>0$ there is $\gamma>0$ such that if $g_N=0$, then for all sufficiently large $N,J$ either more than $\lfloor J^\gamma\rfloor$ indices in $[J,J^{2+\epsilon}]$ have $|D_N(j)|>J^\gamma$, or
$$
         D_N(j)=-1+O_{A,\epsilon}(J^{-\gamma}+L^{-A})
                        \qquad(1\le j\le 2J).                         \tag{4}
$$
Thus even without an estimate on the exceptional indices there are at least $\lfloor J^\gamma\rfloor$ indices in that window with $|D_N(j)|\ge1-O_{A,\epsilon}(J^{-\gamma}+L^{-A})$. The sign in (4) matters.

## 1. Nodes avoiding the exceptions

Set $M=16K$, $r=\lceil1000m\log K\rceil$. Choose one integer
$$
                a_i\in[i^2M,i^2M+K]\setminus\mathcal E
                       \quad(1\le i\le r).
$$
There are $K+1$ choices before deletion. Put $a_0=0$, $B=a_r$. Use interpolation at the nodes $a_i$ to represent evaluation of polynomials in the exponent at $z$ through degree $r$. Write
$$
   b_i(z)=\prod_{0\le l\le r,\ l\ne i}\frac{z-a_l}{a_i-a_l},
   \qquad P_z(x)=\sum_{i=0}^r b_i(z)x^{a_i}.
$$
For $|z|\le 4K$,
$$
             |b_0(z)-1|\ll |z|/M,\qquad
             |b_i(z)|\ll |z|/(i^2 M)\quad(i>0).                      \tag{5}
$$
Indeed $\sum_{i>0}1/a_i\ll1/M$. For the other factors in $b_i$, at exact square nodes the product of $l^2/|i^2-l^2|$ over $1\le l\le r$, $l\ne i$, is
$$
                 \frac{2(r!)^2}{(r-i)!(r+i)!}\le2.
$$
Perturbing numerators and denominators costs a bounded factor by $\sum l^{-2}<\infty$ and $\sum_{l\ne i}|i^2-l^2|^{-1}\le 2\sum_{n\ge1} n^{-2}$. This proves (5).

Take $h=r/(1000B)$. For $1\le x\le 1+h$ and $|z|\le4K$,
$$
                |P_z(x)-x^z|\ll e^{-4r}.                              \tag{6}
$$
Expand $e^{v\log x}$ through degree $r$ in $v$. Interpolation is exact on the finite sum. At all the nodes and $z$ the tail is at most $e^{r/1000}(r/1000)^{r+1}/(r+1)!$. Use (5).

## 2. A polynomial for the rest of the interval

We need two choices of target $Y_z$. For an integer $1\le z\le K$ use $Y_z=x^z$. For complex $|z|\le1$ use
$$
       Y_z=8^z\sum_{l=0}^{n}\binom zl(x/8-1)^l,\qquad n=\lceil1000r\rceil.
$$
For the latter, $|Y_z-x^z|\ll e^{-20r}$ in a fixed complex neighborhood of $[1,8]$ with $|x/8-1|\le.91$, by $|\binom zl|\le1$ and the binomial series. Both choices have degree $\le B$ for large $K$ and coefficient norm $\|Y_z\|_1\le e^{200r}$, by $(1+1/8)^n$ in the second case. The norm here is the sum of absolute values of ordinary monomial coefficients.

Use the cutoffs $W_{a,T}$ in (10)–(11) of [Theorem 37](MovingRealShifts.md#21-separating-a-real-interval-from-the-unit-circle), retaining only powers strictly above $B$. For $a_i'=2^ih\le7$, starting at $i=0$, take
$$
 T_i=10^4(r+B a_i'(\log K)^2),\qquad W_i=W_{a_i',T_i},\qquad
 Q_z=Y_z+(P_z-Y_z)\prod_i(1-W_i).
$$
The degree of $Q_z$ is bounded by
$$
 B+O\left(rh^{-2}+B(\log K)^2h^{-1}\right)
     \ll K^2 r^3(\log K)^2 < D_*                                       \tag{7}
$$
for large $K$, using $B\asymp Kr^2$. The strict margin is one power of $\log K$. The terms of degree at most $B$ agree exactly with $P_z$, and
$$
             \|Q_z-P_z\|_1\le e^{-100r},
             \qquad\|Q_z-Y_z\|_{\infty,[1,8]}\ll e^{-4r}.             \tag{8}
$$
For the first estimate use $\|W_i\|_1\ll (1+D_*)e^{-T_i}$ and submultiplicativity. For the second put $s=x-1$. When $s\le h$ every factor $|1-W_i|$ is at most $1+O((1+D_*)e^{-T_i+Bs})$, so use (6). Otherwise choose $a_i'\le s<2a_i'$. This factor is at most $2e^{-T_i/2}$ by the cutoff construction. Every other factor is at most $2e^{Bs}$ and $|P_z-Y_z|\ll e^{200r+Bs}$. There are $O(\log K)$ factors since $m\le K$, so the small factor absorbs all the losses. This proves (8).

## 3. Removing the forbidden high powers

Write $\mathcal D=x\,d/dx$ and
$$
     \lambda(z)=\prod_{j\in\mathcal E,\ j>B}(1-z/j),\qquad
     \mathcal L=\lambda(\mathcal D).
$$
The lower exceptions were already removed by choosing the nodes. Consequently
$$
  0\le\lambda(a_i)\le1,\qquad
  \lambda(z)^{-1}=1+O(m|z|/B)\quad(|z|\le4K)                           \tag{9}
$$
since $mK/B\ll m/r^2=o(1)$. In particular we lose no coefficient control on the interpolation nodes. On the high powers the cost is at most $(1+D_*)^m\le e^{r/10}$. On polynomials of degree $\le D_*$ the norm from supremum to $C^4[1,8]$ of $\mathcal L$ is at most
$$
                        (C D_*^2)^{m+4}\le e^{r/2}
$$
for large $K$, by successive applications of Markov's inequality and $D_*\le K^6$. For the analytic error $Y_z-x^z$ in the complex parameter case, Cauchy's formula on a fixed radius in $v$ for $(Y_z-x^z)(xe^v)$ gives the same bound $e^{r/2}$ on the loss. Indeed derivatives through $m+4$ cost at most $(m+4)! C^{m+4}$ times the neighborhood bound, the expansion of $\mathcal L$ has absolute coefficient sum at most $2^m$, and four ordinary derivatives on $[1,8]$ are bounded by a constant times the first four Euler derivatives including order zero.

As $\mathcal L(x^z)=\lambda(z)x^z$, (8) gives
$$
          \|\mathcal L Q_z-\lambda(z)x^z\|_{C^4[1,8]}\ll e^{-3r}.
$$
All coefficients in $\mathcal E$ vanish. Apply $V_N$ and use (1) and the first estimate in (8). We obtain
$$
     U_N(z)=\sum_{i=0}^r \frac{b_i(z)\lambda(a_i)}{\lambda(z)}U_N(a_i)
                     +O(H e^{-2r})                                    \tag{10}
$$
for $|z|\le1$ and for every integer $1\le z\le K$. The integer conclusion in (2) follows from (5) and (9). For the derivatives at 0 the remainder in (10) is analytic and bounded as stated on the unit disk. The sum itself is analytic for $|z|\le4K$ and bounded there by $O(H)$ by (5) and (9). Cauchy's inequalities on these **two different circles** give the second conclusion in (2).

To deduce (3), delete all indices above the threshold if their number is at most $m=\lfloor K^\alpha\rfloor$, and apply (2) and (1). For (4), let $\gamma=\min(.01,\epsilon/20)$, $K=\lceil J^{1+3\gamma}\rceil$ and $m=\lfloor J^\gamma\rfloor$. Then $D_*\le J^{2+\epsilon}$ for large $J$. In the absence of the first alternative delete the indicated indices in $[K,D_*]$. The bound in (2) is $O(J^{-2\gamma})$ for $j\le2J$, which is sufficient. $\square$

## 4. A consequence for real factorizations

In the second case of (4), taking $d=1$ in (2) gives
$$
               V_N(\log x)=O(J^{-1-2\gamma}).
$$
Along any sequence with $N,J\to\infty$ on which this case is obtained by deletion, the reflected third moment tends to zero since $V_N(\log x)=G_N(s^3/6)$ by the defining double integral. By [Theorem 53, equation (2)](CubicEndpoint.md#1-the-third-derivative-and-the-reflected-distribution), $C_N\to2$ when $g_N=0$. In fact (4) for every fixed positive integer gives the exact limiting endpoint of Theorem 31. This also follows from the higher moment estimates in (2). Current arithmetic estimates neither rule out the deleted-window alternative nor preclude many large errors in the first alternative.
