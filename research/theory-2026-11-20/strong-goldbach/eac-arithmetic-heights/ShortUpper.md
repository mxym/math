# Upper bounds near the scale of one expected prime

Put $L=\log x$, $T=\log L$. We give an upper bound in a range where the lower bounds in [Proposition 95](LogQuotientLower.md) and [Proposition 98](SelbergDispersion.md) do not reach. The sum over the modulus is allowed to run over **prime moduli**. The proof needs neither a zero hypothesis nor the bilinear preprints used for the lower bounds.

**Theorem 99.** Fix $B>1$, $0<\epsilon<1/10$, and let
$$
              L\le Y=x/H\le L^B.
$$
Use either $b=x=N$ an even integer, or any fixed integer $b\ne0$. Write $s=-1$ in the first case and $s=1$ in the second. There is a constant $0<\kappa<1/2$ depending only on $\epsilon$ such that with $z_0=L^\kappa$,
$$
    D_u=\prod_{\ell\le u}(1-1/\ell)^{-1},\qquad
    C_b=\prod_{\ell\mid b,\ \ell>z_0}(1-1/\ell)^{-1},\qquad
    \mathcal L(I,h)=D_{z_0} C_b
       \#\{m\ge1:(m,b)=1,\ b+s m h\in I,\ P^-(b+s m h)>z_0\},
$$
one has, outside at most $O_{B,\epsilon}(HL/Y)$ integers $h\in(H,2H]$ coprime to $b$,
$$
 \sum_{\substack{p\in I,\ p\ {\rm prime}\\ p\equiv b\bmod h}}\log p
       \ \le\ \left(\frac{11}3+\frac\epsilon2\right)\mathcal L(I,h)
                         +\frac\epsilon8\frac{|I|}{\phi(h)}
       \ \le\ \left(\frac{11}3+\epsilon\right)C_b\frac{|I|}{\phi(h)}
                                                                    \tag{1}
$$
simultaneously for every interval $I\subset[x/3,2x/3]$ of length at least $\epsilon x$. Among **primes** $h$ in the same range at most $O_{B,\epsilon}(H/Y)$ fail (1). Constants may also depend on a fixed $b$.

For instance $Y=L\log\log\log x$ suffices to make the two exceptional proportions tend to zero. At an even target (1) bounds the number of primes $p$ in $N=p+hm$ for almost all prime $h$ at this scale. It gives no lower bound on that number. A proof by rounding the congruence for two squared weights separately would limit the sieve exponent to $1/4$. We use a reciprocal sum to go up to any exponent below $3/11$. We give the needed fourth moment directly.

For fixed $b$ we have $C_b=1$ for large $x$. For $b=N$ one always has $1\le C_b\le 1/\kappa+o(1)$ by Mertens through $L$ and the bound $O(1/\log L)$ for the sum of reciprocals of prime divisors larger than $L$. For targets with $\omega(N)\le L^{\kappa/2}$ we have $C_b=1+o(1)$. The local count in (1) avoids assuming that a short interval of $m$ has the long-run density $\phi(N)/N$ of integers coprime to $N$.

## 1. Majorant and comparison

Write $s=-1$ in the reflected case and $s=1$ otherwise, $v_m=b+s m h$. We work with $m\le 2Y$ and $(m,b)=1$. For $v_m\in I$ all eligible $m$ are in $[1,Y]$ for large $x$. A prime $v_m$ on a nonunit $m$ must divide $b$. For fixed $b$ this is impossible for large $x$. For $b=x$ it would imply $h\mid b-v_m$ and $v_m\mid m$ if $(h,b)=1$, also impossible.

Choose
$$
        .27<a<3/11,\qquad \Delta=3-11a,\qquad
        \delta=\Delta/10^5,\qquad P=100(B+10),\qquad w=L^P .
$$
Let $f,g$ be real smooth compactly supported functions on the line, $f(0)=g(0)=1$, vanishing for $u\ge a$ and $u\ge\delta$ respectively. We take $a$ sufficiently close to $3/11$ and $f$ a smooth approximation to $(1-u/a)_+$ on $u\ge0$, so
$$
            A_f=\int_0^\infty f'(u)^2\,du <11/3+\epsilon/4.
$$
Such a function is obtained by taking $-f'$ on the positive half-line to be a smooth density supported in $(0,a)$ approaching $1/a$ in $L^2(0,a)$, then extending $f$ to the left.

Write $D_w=\prod_{\ell\le w}(1-1/\ell)^{-1}$, $R_w(v)=1_{P^-(v)>w}$, $F_w=D_w R_w$, using prime indices. Define
$$
 \lambda_d(f)=\mu(d)1_{P^-(d)>w,\ (d,b)=1} f(\log d/L),\qquad
 J_f(v)=\sum_{d\mid v}\lambda_d(f),\qquad
 c_q(f)=\sum_{[d,e]=q}\lambda_d(f)\lambda_e(f),\qquad
 A=\sum_q c_q(f)/q .
$$
Use the same notation with $g$. Put
$$
       W(v)=F_w(v) J_f(v)^2/A,\qquad
       G_0(h)=1,\qquad G_1(h)=R_w(h)J_g(h)^2 .
$$
Take $W,F_w$ to be zero for nonpositive arguments. In all estimates involving $v_m$ we use only positive $v_m\asymp x$. We have $G_1(h)=1$ for prime $h\sim H$ and
$$
                A=(A_f+o(1))D_w/L,\qquad
                \Lambda_*(v)\le (A_f+o(1))W(v)\quad(v\in I),       \tag{2}
$$
where $\Lambda_*$ counts primes with log weight. Only the first assertion needs proof, since $J_f(p)=1$ at the primes in $I$.

For completeness set $F(u)=e^u f(u)$ and take Fourier inversion $F(u)=\int \widehat F(t)e^{-itu}\,dt$ with the corresponding normalization. In the expression for $A$ put $z=(1+it)/L$ and $z'=(1+it')/L$. The Euler product in the double inverse integral is
$$
       \prod_{\ell>w,\ \ell\nmid b}
         (1-\ell^{-1-z}-\ell^{-1-z'}+\ell^{-1-z-z'}).
$$
Before omitting any primes the local factor agrees to $O(1/\ell^2)$ with that of $\zeta(1+z+z')/(\zeta(1+z)\zeta(1+z'))$. In the included product the accumulated relative error is $O(1/w)$. On $|t|,|t'|\le T$ the missing Euler factors of the zeta quotient contribute the inverse factor
$D_w(1+O(T\log w/L+L/w))$ by differentiating their logarithms and summing $(\log\ell)/\ell$. The large primes of $b$ cost $O(L/w)$. The same estimate works with $T$ replaced by $L^{1/4}$, which we use for the truncation. Beyond this larger cutoff the rapid Fourier tails beat every log power, since the absolute Euler product is at most $O(L^3)$. At these bounded frequencies the zeta quotient is $(1+o(1))zz'/(z+z')$ uniformly by the Laurent expansion, with the error integrable after multiplication by the Fourier factors and $L$. Writing $zz'/(z+z')=\int_0^\infty zz'e^{-u(z+z')}\,du$ and rescaling by $L$ gives $A_f/L$ for the full inverse integral of this last kernel. This proves (2).

## 2. The two moment estimates

For $j=0,1$ write
$$
        E_m(h)=W(v_m)-F_w(v_m).
$$
Let $\psi(h/H)$ be a nonnegative smooth cutoff of $h/H$ in a fixed compact subinterval of $(0,\infty)$, with both forms in use positive of size comparable to $x$ on its support. We will prove the following two bounds, uniform for cutoffs with uniformly bounded derivatives of every fixed order:
$$
\begin{split}
   \sum_h \psi(h/H)G_j(h) E_m(h)^2
        &\ll H L^{1-j} \frac m{\phi(m)}
                    \left(\frac{|b|}{\phi(|b|)}\right)^j,            \tag{3}\\
   \sum_h \psi(h/H)G_j(h) E_m(h) E_n(h)
        &\ll H L^{-10B-20} \qquad(m\ne n).                          \tag{4}
\end{split}
$$
All sums here are over integers, with no coprimality restriction on $h$.

### 2.1. The diagonal

We detail the multiplicative estimate behind (3). Use the forms $v_m$ and also $h$ when $j=1$. For a given prime $\ell$ let $\nu_\ell$ count their distinct roots in $h$. At $\ell\nmid bm$ we have $\nu_\ell=1+j$, at $\ell\mid m$ it is $j$, and at $\ell\mid b$ it is 1. Only the case of at least one allowed class for each $\ell\le w$ matters. For $\ell>w$ dividing $b$ omit the prime from all conditions. Write $\mathcal P$ for the remaining primes, and for arbitrary $0\le u_\ell\le64$ put
$$
     V(h)=v_m h^j,\qquad Z_b=\frac m{\phi(m)}
                              \left(\frac{|b|}{\phi(|b|)}\right)^j.
$$
For $u_\ell=0$ at $\ell\le w$ one has
$$
 \sum_{h\ {\rm in\ support}}\prod_{\ell\mid V(h),\ \ell\in\mathcal P}u_\ell
       \ll \frac{H Z_b}{L^{1+j}}
                  \exp\left(2\sum_{\substack{w<\ell\le Cx\\\ell\in\mathcal P}}
                                                \frac{u_\ell}{\ell}\right).    \tag{5}
$$
Here $C$ is a fixed bound for the individual forms divided by $x$. The same estimate with one form $h$ has $Z_b=1$ and the denominator $L$, keeping the same omitted primes.

Here are details of the stopping argument, adapting [Theorem 30, Section 1](ShiftRigidity.md#1-a-fourier-bound-below-cubic-growth). Choose a large fixed integer $J_0$. List the distinct factors in $\mathcal P$ through $x^{1/J_0}$ increasingly, stopping at the first product $d\ge x^{1/10}$. In all cases $d\le x^{1/5}$. If the list is exhausted below that threshold let $r=J_0$. Otherwise put the last selected prime in $(x^{1/(r+1)},x^{1/r}]$ with $r\ge J_0$. Impose divisibility at the selected primes and exclude all other tested primes up to $x^{1/r}$ in the first case and $x^{1/(r+1)}$ in the second. The number of remaining unselected factors contributing weights is at most $3(r+1)$ by size. The upper sieve of dimension at most two on each of the $\prod_{\ell\mid d}\nu_\ell$ classes modulo $d$ gives the upper bound
$$
 \ll \frac{H Z_b}{L^{1+j}} (r+1)^{1+j}
                        \prod_{\ell\mid d}\frac{\nu_\ell}{\ell-\nu_\ell}
$$
for the count. In fact at sieve limit $z_0$ the product with no selected primes removed is $\ll Z_b/(\log z_0)^{1+j}$ by the root counts and Mertens, since the omitted primes dividing $b$ have reciprocal sum $O(L/w)$. Removing a selected prime multiplies this by $\ell/(\ell-\nu_\ell)$, and $1/d$ comes from the class length. For example, use the [fundamental lemma](https://ford126.web.illinois.edu/sieve2023.pdf#page=38) with level $x^{1/5}$ and $J_0$ large. The $O(x^{1/5+o(1)})$ rounding per class is absorbed since $H/d\ge x^{.8-o(1)}$ and the product is $\gg L^{-2}$ on admissible classes.

On the stopped lists multiply by $e^{-Kr/10}d^{Kr/L}\ge1$ for a fixed $K>1000$. The extra exponent in the harmonic product is $O_K(1)$, since $\ell^{Kr/L}-1\ll_K r\log\ell/L$ up to $x^{1/r}$. Also $\nu_\ell/(\ell-\nu_\ell)\le 2/\ell+O(1/\ell^2)$ for selected primes above $w$. The factor $64^{3(r+1)}$ and $(r+1)^2$ are absorbed in the resulting summable series in $r$. For the exhausted list there is only a fixed cost. Summing over $d$ proves (5).

Apply ordinary Fourier inversion to $f,g$ without the exponential factor. The four copies of $J_f(v_m)$ and $2j$ copies of $J_g(h)$, in absolute value after inversion, are bounded under the roughness restrictions by the product in (5) with
$$
     u_\ell=\min(64,\,32 t_* \log\ell/L),\qquad
                t_* = 1+\max_i|t_i|
$$
for $\ell>w$ in $\mathcal P$. Indeed each tested prime dividing a form contributes at least one difference $1-e^{it_i\log\ell/L}$ and there are at most six such factors per prime. The sum of $u_\ell/\ell$ is $O(1+\log t_*)$ by splitting at $\log\ell=L/t_*$ and using Mertens (omit the lower part when the cutoff is below 2). Thus the exponential in (5) is polynomial in $t_*$ and the integral converges. Restoring $(D_w/A)^2\ll L^2$ proves the required bound for $W(v_m)^2$. For $F_w^2$ use $F_w^2\le D_w^2\ll T^2$ and $\sum_h\psi(h/H)G_j(h)\ll H/L^j$ from the one-form estimate when $j=1$. This proves (3).

### 2.2. Reduction of the off-diagonal to a congruence estimate

Take $m\ne n$ and expand the two errors. In each of the four terms the small-prime conditions are precisely $R_w(v_m)R_w(v_n)R_w(h)^j$. At each form $v_m,v_n$ the remaining divisor coefficients are either $c_q(f)/A$ or $1_{q=1}$, and at $h$ they are $c_t(g)$ if $j=1$, $1_{t=1}$ otherwise. Write these three systems as $\alpha_q,\beta_r,\gamma_t$. Their supports have
$$
 q,r\le x^{2a},\quad t\le x^{2\delta},\qquad
 \mu^2(qrt)=1\ \text{on compatible triples},\qquad
 P^-(qrt)>w,\quad(qrt,b)=1.
$$
Indeed each modulus is squarefree and a common prime would divide $b$ or $b(m-n)$ since $m,n,|m-n|<w$. Conversely for pairwise coprime moduli each condition selects one class.

Write $\rho_\ell$ for the number of forbidden classes of $h$ at $\ell\le w$. The assertion needed for any of the four sums is that, **before** the common factor $D_w^2$, the main term is
$$
        H\int\psi\ \prod_{\ell\le w}(1-\rho_\ell/\ell)
        \sum_{q,r,t\ {\rm pairwise\ coprime}}\frac{\alpha_q\beta_r\gamma_t}{qrt}
                                                                  \tag{6}
$$
up to $O(HL^{-20B-40})$. The pairwise conditions in this main term cost $O(HL^{15}/w)$ to remove. Indeed $|c_q(f)|,|c_q(g)|\ll3^{\omega(q)}$ on squarefree indices, each of the three absolute harmonic sums before normalization costs $\ll L^3$, $1/A\ll L$, and each shared prime in the independent sum costs $O(1/\ell^2)$. After removal the sums over $q$ and $r$ both equal 1 exactly. Hence the four main terms cancel with their signs, giving (4).

To justify (6), truncate the small-prime exclusions at adjacent Bonferroni orders near $\lceil C_B T\rceil$. Each retained intersection specifies one residue $c$ modulo $d\le w^{C_B T+3}=x^{o(1)}$, and the total number of residues over all these moduli is $x^{o(1)}$. The next elementary symmetric sum of the local root densities is $O(L^{-100B-100})$ since their sum is $\ll 1+\log\log w$. For a signed term bound the truncation remainder by that next intersection sum with **absolute** divisor weights, replacing each lcm coefficient by its defining sum with absolute values before grouping. Its main term is negligible by the same harmonic bounds. It remains to prove a power saving for the difference between the count with congruences
$$
       h\equiv c\bmod d,\qquad t\mid h,\qquad
                      q\mid v_m,\quad r\mid v_n                       \tag{7}
$$
and its zero frequency $H\int\psi/(dtqr)$, after weighting and summing. We prove this for both signed and absolute systems.

## 3. A reciprocal fourth moment and the nonzero frequencies

We first give the special estimate used below. For $q\asymp Q$, $k\asymp K$, $l\asymp J$, $z\asymp Z$ positive integers in dyadic intervals, let
$$
        S_q=\sum_{k,l,z}a_k b_l c_z e_q(A_q z\bar k\bar l),\qquad
        e_q(y)=e^{2\pi i y/q}.
$$
Only units $k,l$ modulo $q$ occur. The integer $A_q$ is any unit modulo $q$ and all coefficients are bounded by $x^{o(1)}$, possibly depending on $q$. With lengths at least 1 and polynomially bounded,
$$
 \left(\frac{\sum_{q\asymp Q}|S_q|}{QKJ}\right)^4
       \le x^{o(1)} Z^4(1+Q/K^2)
                                  \left(\frac1{JZ}+\frac1Q\right).    \tag{8}
$$
For the proof see also [the reciprocal calculation in Theorem 39](ReciprocalEnergy.md#1-two-estimates-on-a-dyadic-block). Denote the energy of the residues $\bar k$ by $E_q$, counting ordered solutions to $\bar k_1+\bar k_2=\bar k_3+\bar k_4\bmod q$. Then
$$
                 \sum_{q\asymp Q} E_q\ll x^{o(1)}(QK^2+K^4).
$$
Clear the denominators in the corresponding rational equality. A nonzero difference allows $x^{o(1)}$ moduli by the divisor bound. For a zero difference every prime in $k_1k_2k_3k_4$ occurs at least twice, by reduction at that prime. Such products are at most $16K^4$ and can each be written $u^2v^3$ with $v$ squarefree, so their number is $O(K^2)$ by summing $v^{-3/2}$. The number of ordered factorizations costs $x^{o(1)}$.

Group $z\bar l$ in residues $y$, with coefficients $B_y$. Then $\sum |B_y|\ll x^{o(1)}JZ$ and $\sum |B_y|^2\ll x^{o(1)}JZ(1+JZ/Q)$ by counting pairs of congruent products $zl',z'l$ of size $O(JZ)$ using the divisor bound. Hölder bounds $|S_q|^4$ by
$$
       (\sum |B_y|)^2\sum |B_y|^2
                \sum_{y\bmod q}\left|\sum_k a_k e_q(A_q y\bar k)\right|^4 .
$$
The last sum is $\ll x^{o(1)} Q E_q$ by orthogonality. Average over $q$ and use convexity to get (8). This proof does not need $Z=o(K)$.

### 3.1. The phase

Fix $d,c,t$ in (7). Their total number of choices including the small-prime intersections is $\le x^{2\delta+o(1)}$. The first two conditions combine into $h\equiv c_0\bmod dt$. Use dyads of $q,r$. By exchanging $m,n$ and $q,r$ if needed let $Q$ be the shorter modulus scale. When $qr\le x^{1-5\delta}$ throughout a box, the usual $O(1)$ rounding per tuple suffices. Boxes meeting the other range will be treated whole. Write $R$ for the scale of $r$, $\alpha=\log_x Q$, $\beta=\log_x R$. Then
$$
      1-5\delta-o(1)\le\alpha+\beta,\qquad
                   .44<\alpha\le\beta\le2a+o(1).                     \tag{9}
$$
We use dyads with monotone lower endpoints, so a pair of equal scales need not be split. In particular $r$ has a genuine lcm expansion.

Put $v_n=r y$. In the variable $y$ the conditions reduce to
$$
        y\equiv b(m-n)\bar m\bar r\bmod q,\qquad
        y\equiv (b+s n c_0)\bar r\bmod ndt .
$$
Indeed the first comes from $n v_m=m v_n+(n-m)b$. All inverses exist on the indicated coprime support. Since $n$ may share primes with $d$, the entire second modulus $ndt$ is kept. The two displayed moduli are coprime. Poisson summation of the smooth weight $\psi((ry-b)/(snH))$ in this class has zero frequency $H\int\psi/(dtqr)$. With $\widehat\psi$ using $e^{-2\pi i u v}$, its other frequencies have factor $H/(dtqr)$ times
$$
      \widehat\psi\left(\frac{s z H}{dtqr}\right)
          e\left(-\frac{z b}{ndtqr}\right)
          e_q(A_q z\bar r)\,
          e_{ndt}((b+s n c_0)\bar q z\bar r),                        \tag{10}
$$
where $e(t)=e^{2\pi it}$ and $A_q=b(m-n)\overline{mndt}\bmod q$ is a unit. The sign of the Fourier argument is harmless. Use both signs of the nonzero integer $z$. Separate the last phase by prescribing the residues of the two factors of $r$ below modulo $ndt$ and absorbing the resulting character in the $z$ coefficient. This costs $\le(ndt)^2\le x^{4\delta+o(1)}$.

Truncate at $|z|\le x^\delta\max(1,dt QR/H)$, with cost smaller than $H x^{-1}$ after summation, by rapid decay and sufficiently many fixed derivatives. On a dyad of $|z|$ of scale $Z$ put $\nu=\log_x Z$. Then
$$
                   \nu\le\alpha+\beta-1+7\delta+o(1).                \tag{11}
$$
The smooth factors in (10) together with $QR/(qr)$ separate in the logarithms of the variables at total cost $x^{o(1)}$ by ordinary smooth cutoffs and Fourier inversion. Indeed $|b|/(nH)\ll L^B$, and derivatives of the phase are bounded by fixed powers of $L$ times powers of $1+|z|H/(dtqr)$ absorbed by decay. Only a fixed number of derivatives is needed for the Fourier norm.

### 3.2. The two factors of the longer modulus

In the expansion of $c_r(f)$ write the two divisors as $k$ and $l g_0$ where $g_0\mid k$, $(k,l)=1$. Then $r=kl$. Both $k$ and $l$ are at most $x^a$. On squarefree inputs the coefficient of $l g_0$ contains $\mu(l)\mu(g_0)$, and both the rough and the unit masks separate once $(k,l)=1$ is imposed. Separate $f(\log(lg_0)/L)$ by Fourier inversion, keeping $l\le x^a$ explicitly. Sum the resulting divisor weight over $g_0\mid k$ into the $k$ coefficient, costing at most $x^{o(1)}$. The same applies to the absolute weights, since $|f|$ may be chosen equal to $f$ by taking $f$ nonnegative as above. A sharp restriction $kl\asymp R$ can be separated at $O(\log x)$ cost. More explicitly, on each pair of dyads extend the interval in $\log(kl)$ with endpoints placed at the logarithms of half-integers separating the required integers, and smooth the indicator on scale $x^{-3}$. Its transform is bounded by $O(\min(1,1/|t|))$ up to frequency $x^3$ and $O(x^3/t^2)$ beyond, by integration by parts. The condition $(kl,qt)=1$ separates directly.

Call the longer of these new dyads $K$, the shorter $J$ and interchange names if needed. They have $KJ\asymp R$, $K\ge J$,
$$
             Q/K^2\ll 1,\qquad \log_x J\ge\beta-a-o(1).
$$
Open $(k,l)=1$ by $\sum_{v\mid k,l}\mu(v)$. For fixed $v$ rescale the variables by $v$, replacing $A_q$ by $A_q\bar v^2$. Applying (8) to lengths $K/v,J/v$ and restoring the normalization $QKJ$ costs at most a factor $O(v^{-2+3/4})$ relative to its fourth-root bound at $K,J$. Indeed the two brackets in (8) increase by factors at most $v^2,v$ respectively. Lengths between $1/2$ and 1 are handled using a bounded number of singletons. The loss sums to a constant. All estimates hold uniformly in the prescribed residues from (10).

Consequently the fourth power of the normalized reciprocal sum is bounded by $x^{o(1)}$ times the sum of powers of $x$ with exponents at most
$$
\begin{split}
   3\nu-\beta+a
         &\le 3\alpha+2\beta+a-3+21\delta+o(1)
             \le -\Delta+21\delta+o(1),\\
   4\nu-\alpha
         &\le 3\alpha+4\beta-4+28\delta+o(1)
             \le 14a-4+28\delta+o(1).
\end{split}
$$
Both are below $-\Delta/2$ for large $x$. After taking fourth roots, summing dyads, restoring $H/(dtQR)$ and paying even the full $x^{6\delta+o(1)}$ for the choices in Section 3.1, there is still a power saving relative to $H$. In the direct rounding range the cost is $O(x^{1-3\delta+o(1)})$ including these modulus sums without the residue splits. This proves (6), hence (4).

## 4. Evaluation on the short interval

Let $\mathcal M\subset[1,2Y]$ be a fixed interval of length $M\ge c_1Y$ with $c_1>0$ fixed. We work on a box where all arguments are positive. For any fixed $0<\kappa<1/2$, $z_0=L^\kappa$, and $D_0>0$, outside $O(HL^{-D_0})$ integers $h\sim H$ coprime to $b$ we have
$$
   \sum_{m\in\mathcal M} F_w(v_m)
       = D_{z_0} C_b
             \sum_{\substack{m\in\mathcal M\\(m,b)=1}}R_{z_0}(v_m)
                    + o(M).                                        \tag{12}
$$
Since $w>2Y$, all nonunit $m$ contribute zero to the left. For unit $m$ and $(h,b)=1$ primes of $b$ can be dropped from the roughness conditions on both sides.

For a probability calculation take the residues of $h$ at primes $\ell\le w$ **not dividing** $b$ independent and uniform. Write $R_u^*$ for the sieve indicator with the primes of $b$ dropped. Set
$$
 Z=\frac1M\sum_{\substack{m\in\mathcal M\\(m,b)=1}} R_w^*(v_m),\qquad
 U=\frac1M\sum_{\substack{m\in\mathcal M\\(m,b)=1}} R_{z_0}^*(v_m)
        \prod_{\substack{z_0<\ell\le w\\ \ell\nmid bm}}(1-1/\ell).
$$
Then $U$ is the conditional mean of $Z$ given the residues through $z_0$. The product at each $m$ is
$$
          \frac{D_{z_0}}{D_w} C_b
             (1+O_{B,\kappa}(1/z_0+L/w)),
$$
since $m$ has a bounded number of prime factors above $z_0$ and at most $O(L)$ primes divide $b$. After multiplication by $D_w$ this incurs an absolute error $o(1)$.

Reveal the remaining residues in order. A change at $\ell$ affects at most two classes of $m$ since $\ell\nmid b$. For $\ell\le 2Y$ the conditional expectation of $Z$ changes by at most $O_{c_1}(1/\ell)$. For $\ell>2Y$ the range of the change is $O_{c_1}(1/Y)$, but only $O(Y)$ out of the $\ell$ possible residues can eliminate any $m$. The conditional variance in this case is $O_{c_1}(1/(Y\ell))$, by comparison with the value when nothing is eliminated. The martingale differences thus satisfy
$$
       |X_i|\le C/z_0,\qquad
       \sum_i {\mathbb E}(X_i^2\mid{\rm earlier\ residues})
                \le C(1/z_0+\log\log w/Y)\ll 1/z_0.
$$
Use $e^t\le1+t+2t^2$ on $|t|\le1$ and iterate conditional expectations at parameters $\pm\sqrt{z_0}$. This gives $\mathbb E\exp(\pm\sqrt{z_0}(Z-U))\ll1$. In particular for any fixed positive integer $r$,
$$
                   \mathbb E |Z-U|^{2r}\ll_r z_0^{-r}.
$$

For actual integers $h\sim H$ define $Z,U$ by the same formulas, still omitting the primes of $b$. The moment transfers with additive error smaller than every fixed inverse power of $L$. Indeed in the expansion each term avoids at most $2r$ classes per tested prime. Truncate inclusion-exclusion at adjacent orders near $T^2$. The sum of local densities is $O_r(1+\log\log w)$, giving the assertion for the factorial remainder. The CRT rounding per term after division by $H$ is $O((2rw)^{T^2+3}/H)$ and the normalized total absolute coefficient sum is $O_r(1)$. Taking $r>(D_0+2)/\kappa$ and applying Markov at $T^{-2}$ proves (12), since $D_w=O_B(T)$. We only now restrict to $(h,b)=1$.

For any fixed $c_1>0$, all intervals $\mathcal M$ of length $M\ge c_1Y$, and any $h$ with $(h,b)=1$,
$$
    D_{z_0} C_b\!\!\sum_{\substack{m\in\mathcal M\\(m,b)=1}}
                     R_{z_0}(v_m)
           \le (1+\epsilon/100) C_b M h/\phi(h).                     \tag{13}
$$
Here $\kappa$ is chosen sufficiently small depending only on $\epsilon$. Drop the condition $(m,b)=1$ and apply the fundamental lemma with level $M^{1/2}$. Each prime through $z_0$ not dividing $h$ forbids just one residue and the others none. The ratio of the log level to $\log z_0$ is at least $1/(3\kappa)$ for large $x$, independently of the fixed $c_1$. This gives the stated relative accuracy with negligible rounding $O(M^{1/2}D_{z_0})$ before $C_b$. The factor from primes dividing $h$ through $z_0$ is at most $h/\phi(h)$. This last argument does not require any lower estimate for the density of allowed $m$.

## 5. Summing the errors and passing to all intervals

For a box as in Section 4 and a smooth majorant $\psi$ of its $h$ interval as in Section 2, we have
$$
       \sum_h\psi(h/H)G_j(h)
          \left|\sum_{\substack{m\in\mathcal M\\(m,b)=1}}E_m(h)\right|^2
                      \ll H L^{1-j}Y.                               \tag{14}
$$
Indeed $Y^2 L^{-10B-20}\ll1$. In (3) for $j=0$ the bound $\sum_{m\le2Y}m/\phi(m)\ll Y$ suffices. For $j=1$ we use
$$
       \sum_{\substack{m\le 2Y\\(m,b)=1}}\frac m{\phi(m)}
                  \ll Y\phi(|b|)/|b|.
$$
To see this expand $m/\phi(m)=\sum_{d\mid m}\mu^2(d)/\phi(d)$. The contribution of $d>\sqrt Y$ is $O(Y^{3/4})$ by summing $2Y/(d\phi(d))$ with the elementary bound $\phi(d)\gg\sqrt d$. For $d\le\sqrt Y$, the number of multiples $dm'$ in the original range with prescribed factor $d$ and coprime to $b$ is at most the number of integers up to $2Y/d$ avoiding primes of $b$ through $Y^{1/100}$. The ordinary upper sieve at level $(Y/d)^{1/2}$ bounds this by $\ll (Y/d)\phi(|b|)/|b|$. In fact the missing factor from $Y^{1/100}$ through $L$ is bounded by Mertens since $Y\ge L$, that above $L$ is bounded as in the statement above, and $\phi(|b|)/|b|\gg1/T$. Summation over $d$ proves the claim.

Fix a small constant $\tau>0$. By (14) the absolute inner sum is at most $\tau Y$ outside $O_\tau(HL/Y)$ integers and outside $O_\tau(H/Y)$ primes in the box, using $G_1(h)=1$ at primes. For (12) take $D_0>B+2$. From (2) and (12) it follows that, off these exceptions,
$$
     \sum_{m\in\mathcal M}\Lambda_*(v_m)
       \le (11/3+\epsilon/3)
          \left(D_{z_0} C_b
            \sum_{\substack{m\in\mathcal M\\(m,b)=1}}R_{z_0}(v_m)
                               +2\tau Y\right)                       \tag{15}
$$
whenever all arguments are comparable to $x$, including a slightly enlarged central third.

For clarity, partition $h/H\in[1,2]$ and $m/Y\in[0,2]$ at fixed mesh at most $\xi$, with comparable mesh widths. For each $h$ cell use every contiguous block of $m$ cells such that $v_m$ stays in $[x/5,4x/5]$ throughout the rectangle. Enlarge the $h$ cell slightly for $\psi$, ensuring $x/6\le v_m\le5x/6$ throughout the enlarged rectangle. This costs a bounded number of tests at fixed $\xi$, and (15) applies to all of them simultaneously. Endpoint conventions can include either endpoint by enlarging one cell.

Given $I$ and $h$, take an outer block covering the allowed multipliers for $I$ over the entire $h$ cell. The endpoints of $(I-b)/(s h)$ vary by $O(\xi Y)$ over the cell. Thus this block is usable for small enough $\xi$, and adds at most two boundary intervals of length $O(\xi Y)$ for the actual $h$. For their local costs enclose each in an interval of length a fixed multiple of $\xi Y$ and apply (13). The extra amount is $O(C_b\xi Y h/\phi(h))$. Since $C_b\ll_\epsilon 1$ and $|I|/h\ge\epsilon Y/2$, taking $\xi,\tau$ small enough in terms of $\epsilon$ absorbs this and the additive error of (15) in the first bound of (1). Apply (13) on the exact interval of length $|I|/h$ for the second bound. This proves the theorem.
