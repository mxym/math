# Sharp positive perturbation radii at ranks seven and eight

**Yongxian Zhang** · AI-assisted proof draft. We combine a [conditional test across the deleted rows](coupled-rows.md) with a [common error on two orthogonal subspaces](coupled-remainder.md). The [finite verification](coupled-rank-check.py) uses the [integer parameter table](ranks-seven-eight-parameters.txt). The proof only requires the signs and coverage checked here. The numerical optimization used to find multipliers is dispensable for verification.

**Theorem 1.** Let $2\le m\le n$ be complex local dimensions, $k=7$ or $8$, and $1\le q\le\infty$. The sharp APPT and AS radii for
$$
 I+X,\qquad X\succeq0,\qquad \mathrm{rank}\,X\le k,\qquad \|X\|_q\le R
$$
coincide. The [ordered moment formula](en/rank.md#1-results) gives the common value. For $k<\binom m2$ and $2\le q\le\infty$ every trace-one block-positive maximizer of the dual moment is a pure partial transpose.

In particular if $m\ge5$ and $X=bP$ for a projection of rank $k$ and $b\ge0$, the exact test for either property is $b\le2/\ell_k$, where $\ell_k$ is the adjacency radius of the four-clique with one additional vertex of degree $s=k-6$. Equivalently $(\ell_k^2+\ell_k-s)(\ell_k-3)=s^2$ and $\ell_k>3$. The other graphs have strictly smaller radius by the pivot tests in the verification.

## 1. Concentration

It suffices to consider $2\le q\le\infty$ and $k<\binom m2$, by the [result up to exponent two](five-flip.md#4-consequence-for-every-rank-and-every-exponent-up-to-two) and [full moments](en/moments.md). Use the notation and bounds of the [weighted cubic argument](weighted-cubic.md) at a maximizing $W$. We use $p_0$ as a rational lower bound on $\sqrt c$.

| $k$ | $\ell_0$ | $p_0$ | $\kappa$ | $t_0$ | $t_1$ | $\rho_1$ | $\ell_1$ |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 7 | 3.0861301 | 0.5832237 | 0.85 | 0.139 | 0.1157 | 6 | 3.087 |
| 8 | 3.3234042 | 0.5875004 | 0.844 | 0.143 | 0.1195 | 5.89 | 3.324 |

Put $c=\ell_0^2/(4k)$, $\alpha=\ell_0/(2k)$. Suppose $W^\Gamma$ is not pure. As in the [coupled remainder comparison](coupled-remainder.md#1-setup), write
$$
 W^\Gamma=(1-t)\psi\psi^*+tY,\qquad 0<t<t_0,\qquad
 Y\psi=0,\qquad \mathrm{Tr}\,Y=1,\qquad y=\|Y\|_{\rm F}.
$$
Here $1-t$ is the largest eigenvalue. Write $u_1\ge u_2\ge\cdots$ for the squared Schmidt coefficients of $\psi$, $d_\psi=\sum u_i^2$, $\mu=u_1/(1-u_2)$, $\nu=u_2/(1-u_1)$ and $a=(1-d_\psi)/2$. Denote by $G$ the graph of the $k$ largest pair products $u_i u_j$, breaking ties lexicographically, and by $g$ their sum. Let $s$ be the mass on its incident vertices. We claim
$$
 1.60<y\le2.23,\qquad 0.14<d_\psi<0.36,\qquad u_1<1/2,\qquad
 \nu\le\mu<0.75,\qquad s>0.89. \tag{1}
$$

The marginal norm bound gives $u_1\le0.424/(1-t_0)^2<0.58$. The [uniform estimate](hyperplane-uniform.md) yields $y\le2.5$. For any upper bound $v$ on $y$ the [projection inequality](rank-thirteen.md#2-bounds-on-the-pure-direction-and-the-residual) gives
$$
 d_\psi\le 1-2(c-v^2 t_0^2)/(1-t_0)^2.
$$
Since $d_\psi\ge2\nu^2/(1+\nu)^2$, use $v=2.5,2.28$ successively to obtain $\nu<0.88,0.75$ respectively. The [two-weight bounds](second-weight.md) and their [determinant refinement](five-concentration.md#3-revised-bounds-using-the-second-weight) give the next values $2.28,2.23$. Using $v=2.23$ gives $d_\psi<0.36$. Thus $\mu<0.75$ by $d_\psi\ge\mu^2/(1+\mu^2)$, and $\nu\le\mu$ follows from $u_1+u_2\le1$.

If $y\le1.60$, the inequality
$$
 2t-(1+v^2)t^2\le 1-c-(c+\alpha)^2/(1-c) \qquad(v\ge y) \tag{2}
$$
from the [scaled change of signs](rank-twelve.md#1-allowing-the-reflected-eigenvalues-to-change-magnitude) gives $t<t_1$ by checking $t_1,t_0$. The [single quadratic comparison](rank-thirteen.md#3-one-quadratic-for-each-graph) with $(v,t_*,\ell,\rho)=(1.60,t_1,\ell_1,\rho_1)$ has strictly positive minimum, a contradiction. The five and six strict partitions of $7$ and $8$ enumerate the graphs. Their adjacency radii are below $\ell_1$ by rational pivots.

For a Schmidt index $i$ write $M_i$ for $m_i$ of the [simultaneous trace tests](simultaneous-traces.md), with $L_i$ as there. For $u_i\ge0.08$, the [one-row calculation](five-row.md#1-deleting-an-arbitrary-Schmidt-direction) gives $M_i>0$. The script verifies the same polynomial signs for $y\ge1.60$. If $u_1\ge1/2$, the average of the two corresponding marginal entries of $Y$ is $(1-u_1)M_1+(u_1-1/2)L_1\ge0$, so $u_1\le0.424/(1-t_0)<1/2$, a contradiction.

Finally the scaled change of signs with the indicated $\kappa$ and $\sigma=0.42$ gives $a-g<0.3128^2$ by the quartic test for $0\le t\le t_0$ at $v=2.23$. The bounds $g\le\ell_1 d_\psi/2$ and $g\le s^2/2$ imply $d_\psi>0.14$ and $s>1/2$ respectively. Since $a-g\ge s(1-s)$, we obtain $s>0.89$. This proves (1).

## 2. Summing the conditional estimates

Each block of the certificate covers $v_0<y\le v$ and $m_0\le\mu\le m_1$. Use the greatest available lower bound $\nu_0$ for $\nu$ from $y>v_0$ by the two-weight bounds above. The block supplies positive $r_*$ and nonnegative $T,\eta$ with $r_*T\le1$, $1.5r_*\eta\le1$. Put
$$
 \gamma(h)=\frac{2h}{r_*(2h+0.5)}-2\eta h\ge0 \quad(0\le h\le1/2).
$$
Let $d_i,N_i$ be the quantities in [the conditional estimate across rows](coupled-rows.md). The construction below gives a nonnegative piecewise affine function $p$ on $[0,1/2]$ such that for any set $S$ of indices,
$$
 w+\sum_i\frac{2u_i}{r_*(2u_i+0.5)}d_i^2
 \ge -0.2+\sum_{i\in S}\left[p(u_i)-T(v^2-y^2)u_i\right],
 \qquad w=\mathrm{Tr}\left(Y|\left(\psi\psi^*\right)^\Gamma|\right). \tag{3}
$$
Indeed a row of the certificate supplies on its interval in $h=u_i$ a lower bound
$$
 \beta_i M_i+\gamma(h)d_i^2+\eta N_i
 \ge A+Bh+T(y^2-v_0^2)h. \tag{4}
$$
We can also use zero by taking $\beta_i=0$ below $h=0.08$ and using $M_i>0$ above it. Thus on this interval put $p(h)=\max(0,A+[B+T(v^2-v_0^2)]h)$, choosing either certified value at a shared endpoint. On uncovered intervals take $p=0$. Outside $S$ use zero. The [simultaneous trace estimate](simultaneous-traces.md) and $\sum N_i\le2\sum u_i d_i^2$ now give (3).

We explain the coefficients in (4). Put $x=\sqrt{(1-h)/h}$ and $H=1+x^2$. The proof of a row uses
$$
 \beta=\begin{cases}
 0.19999&1\le x\le1.7156,\\
 (0.06+0.82h)(1-h)&1.7156\le x\le3.39,\\
 1.44h&3.39\le x\le5.
 \end{cases}
$$
Either indicated value may be checked at a common endpoint. For $h\ge0.08$ it is at most the required $\beta_i$ in the simultaneous test, so we may restore the latter after the estimate by $M_i>0$. This comparison follows by concavity of the middle polynomial and its increase below $h=0.46$, using the endpoints of the specified ranges. At smaller $h$ use the indicated admissible value directly.

## 3. A matrix certificate for one direction

Write $M=M_i$, $L=L_i$, $d=d_i$. Let $r=2\sqrt{ab}$ and $w'=|b-a|$ for the two row traces denoted by $a,b$ in [the conditional test](coupled-rows.md). Thus $L^2=r^2+(w')^2$. Homogenize the constant one by $\tau$, evaluating at $\tau=1$. Define
$$
 b_0=\tau-M,\quad c'=H(M-L),\quad q=xr,\quad g'=b_0+c'+q .
$$
Here $g'$ is the scalar in the [reciprocal argument](hyperplane-sharp.md#2-compression-to-the-hyperplane). The largest remaining normalized squared Schmidt coefficient has upper bound
$$
 m'\le\min\left(m_1,\frac{h_{\max}}{1-h}\right),\qquad
 h_{\max}=\min\left(\tfrac12,\frac{m_1(1-\nu_0)}{1-m_1\nu_0}\right).
$$
Indeed $\nu\le\mu$, $u_2\ge\nu_0(1-u_1)$ and $u_1\le m_1(1-u_2)$. Use an upper bound $m<1$ on $m'$ valid on the entire row interval.

Take
$$
 \begin{aligned}
 V_0&=L^2-r^2/2+2d^2+(M-L)^2,\\
 Z_j&=(g')^2-qc'-j g'q+j^2 q^2/2+j b_0 q/(1-j)
            -2x^2(1-m)d^2-(c')^2,\qquad j\in\{1/4,1/2\}.
 \end{aligned}
$$
For $y^2$ the common part is bounded above by $V_0$. Besides this, the inner block costs at most either $Z_j$ or $h Z_j+(1-h)(25/4)b_0^2$ for either $j$. These statements follow from [the determinant estimate (3)](hyperplane-determinant.md#2-keeping-the-off-diagonal-block-in-the-norm-calculation) and [the inner compression identity](schmidt-purity.md#1-keeping-the-norm-on-the-inner-hyperplane). The inner norm factor $25/4$ applies since $m\le0.75$ in the table. The term $(M-L)^2=h^2(c')^2$ was already included in $V_0$.

For the cross terms define
$$
 D_0=2L(g'+2xd),\qquad D_1=4Lg',\qquad
 D_2=\frac{2C b_0}{1-m}(L+2mw'),\qquad
 D_3=2b_0(C_1L+C_2w'),
$$
with $C,C_1,C_2$ as in [the conditional estimate](coupled-rows.md). The full cross contribution is bounded by $D_0$ or $D_1$. Its portion on the inner hyperplane, before multiplying by $1-h$, also admits $D_2$ or $D_3+2N_i/(1-h)$ by that estimate and the [conditional cubic lemma](conditional-cubic.md).

Use multipliers $a_j,f_j$ for the two inner choices, of total $k_0=\sum_j(a_j+f_j)$. The cross upper bound on the same scale, excluding the $N_i$ term, is
$$
 D=[k_0-r_0-(1-h)(r_1+r_2)]D_0+r_0D_1+(1-h)(r_1D_2+r_2D_3).
$$
Here $r_1+r_2\le k_0$ and all displayed coefficients are nonnegative. Indeed one can assign $r_0$ to $D_1$ from either of the two available portions, of total $h k_0+(1-h)(k_0-r_1-r_2)$. Since $2r_2\le\eta$, we have
$$
 k_0 y^2\le U+\eta N_i,\qquad
 U=k_0 V_0+D+\sum_j\left[a_j Z_j+f_j\left(hZ_j+(1-h)(25/4)b_0^2\right)\right].
$$
The script proves positive definiteness in $(\tau,M,L,r,d,w')$ of
$$
 \begin{aligned}
 &\beta \tau M+\gamma(h)d^2+
 [k_0 y^2-A-Bh-T(y^2-v_0^2)h]\tau^2-U\\
 &\qquad+\sigma(L^2-r^2-(w')^2)-\sum_{a,b}\theta_{ab}V_a' V_b',
 \end{aligned}
$$
where the nonnegative factors, numbered from zero, are
$$
 V'=(g'-2xd,d,b_0,L-r,L-w',r,w').
$$
The first is nonnegative by the reciprocal estimate. All $\theta_{ab}$ are nonnegative, and $\sigma$ is unrestricted. This proves (4). For verification multiply by $H^2(4+H)$, obtaining a polynomial matrix of degree at most nine in $x$. The degree-four terms in $(g')^2-(c')^2$ cancel. The dependence on $y^2$ is affine, so use both endpoints. On an interval $[l,r']$ substitute $x=(l+r'z)/(1+z)$ and multiply by $(1+z)^9$. The ten coefficient matrices are positive definite by exact symmetric elimination, giving the assertion also at $r'$.

## 4. From the rows to each graph

Take $S$ in (3) to consist of the $n'$ incident vertices, ordered with nonincreasing weights. In this section $u$ denotes their vector of weights. For each graph and trace interval $l\le t\le t_*$ use the certified $\rho,L,J,B$, with new meanings for $L,B$. Use the parameters of [the rank-five comparison, Section 3](rank-five.md#3-combining-the-row-and-rank-bounds), replacing $\kappa$ by its value in Section 1. As there, the quartics certify the contribution $J(a-g)$ of the omitted squares. We have $0<\rho\le r_*$, $0\le J\le\rho$,
$$
 0\le L\rho t_*\le(1+\rho)(1-(1+\rho)t_*).
$$
The multiplier $A$ of the [coupled remainder estimate](coupled-remainder.md#3-a-scalar-form-for-rational-verification) is $(1+\rho)p_0$. We may use
$$
 A t_*\|R\|_\infty/(1-t_*)\le0.424/(1-t_0)<0.5.
$$
Indeed the largest negative magnitude is at most $0.424$ by $W+D_W\succeq0$ and the marginal norm bound. Thus $\|R\|_\infty\le0.424/\sqrt c$ by the ordered-power argument at the end of that estimate. Consequently the coefficient $2u_i/[r_*(2u_i+0.5)]$ in (3) is admissible there. The resulting upper bound on the left of (3) is
$$
 \frac{y^2-p_0^2(1+\rho)^2}{\rho}+(\rho-J)a+(J+L)g+B-Lp_0^2 .
$$
Since $s T\le 1/\rho$, move terms to one side and replace $y$ by $v$. Use $a\le(1-u^tu)/2$. For each vertex the certificate supplies a quadratic $p_i(h)=a_i+b_i h+f_i h^2$ below $p(h)$ on the range of $u_i$. Hence
$$
 \begin{aligned}
 0&\ge \sum_i p_i(u_i)-0.2-U'+\frac{\rho-J}{2}u^tu-(J+L)g,\\
 U'&=\frac{v^2-p_0^2(1+\rho)^2}{\rho}+\frac{\rho-J}{2}+B-Lp_0^2. \tag{5}
 \end{aligned}
$$
Here $g=\sum_{ij\in E(G)}u_i u_j$ counts each undirected edge once.

The ranges, with vertex numbering starting at one, are
$$
 \begin{gathered}
 \frac{m_*}{1+m_*}\le u_1\le h_{\max},\qquad
 \nu_0(1-h_{\max})\le u_2\le\frac{m_1}{1+m_1},\qquad m_*=\max(m_0,\nu_0),\\
 0\le u_i\le \min\left(\frac1i,\frac{m_1}{1+m_1},
            \frac{1-2\nu_0/(1+\nu_0)}{i-2}\right)\qquad(i\ge3).
 \end{gathered}
$$
These follow from the ratios, ordering and $u_1+u_2\ge2\nu_0/(1+\nu_0)$. The script checks each quadratic against every affine piece by endpoints and any interior maximum of their difference.

For (5) homogenize in $\tau$ again and form the list
$$
 \mathcal L=\left(s-0.89\tau,\ \tau-s,\ u_{n'},\
 (u_i-u_{i+1})_{i=1}^{n'-1},\
 u_2+\nu_0 u_1-\nu_0\tau,\
 u_1+m_0u_2-m_0\tau,\
 m_1\tau-u_1-m_1u_2,\ \tau/2-u_1\right).
$$
All entries are nonnegative at $\tau=1$. From the right of (5) subtract a nonnegative linear combination of $\tau\mathcal L_i$, the product of the first two entries and all products of a subsequent entry with either of the first two. The resulting matrix is positive definite by exact rational pivots in every case. This contradicts (5), forcing $t=0$. The pure partial transpose maximizer gives Theorem 1 by [duality](en/rank.md#1-results).

## 5. Reproducing the finite checks

Run `python3 -B coupled-rank-check.py` with the table and companion scripts present. The three line formats are as follows.

* P starts a block with $v_0,v,m_0,m_1,r_*,T,\eta$ in millionths.
* R gives $l,r',m,A,B,a_{1/4},f_{1/4},a_{1/2},f_{1/2},r_0,r_1,r_2,\sigma$ followed by the ten multipliers for the zero-based index pairs $01,03,04,13,23,24,36,14,02,05$. All numbers are in billionths.
* G starts with the unscaled rank and zero-based index in the lexicographic list of strictly increasing partitions. Each part $j$ joins vertex $j$ to all preceding vertices, starting at zero. Sort the adjacency matrix by decreasing degree to obtain the order for the weights. Indeed the graph of the largest products is closed under decreasing either endpoint, and ties of degrees in such an order allow interchanging the vertices. The remaining numbers are in units of $10^{-8}$. They give $l,t_*,\rho,L,J,B$, then triples $(a_i,b_i,f_i)$ in vertex order, then the nonnegative multipliers in the order just described, varying the choice of first or second entry fastest.

The test checks consecutive $y$ intervals from $1.60$ to $2.23$, coverage of $\nu_0\le\mu\le0.75$ on each, and contiguous trace intervals for every graph from zero to $t_0$ or to a bound certified by (2). There are 39 blocks with 539 row intervals and 10,780 coefficient matrices. The 11 graphs require a total of 455 quadratic comparisons and 446 quartic intervals in the coupled remainder tests.
