# Almost all moduli with a logarithmic power for the quotient

This note switches the variable used in the second moment. We keep the quotient very short, average the two short-divisor sums in the **modulus** variable and compare them with a sieve just to a power of the logarithm. For the remaining bilinear term we use published preprints as inputs. The conclusion is a one-sided estimate on the full unweighted set of quotients.

**Proposition 95.** Fix $A_0>0$, $0<\epsilon<1$. For a sufficiently large fixed $B$ the following lower bound holds in the two settings below. Write $\Lambda_*(v)=(\log v)1_{\{v\ {\rm prime}\}}$, $\mathcal M=(Y,5Y/4]$, and $v_m=b+s h m$. For all but $O(HL^{-A_0})$ integers $h$ in the indicated interval with $(h,b)=1$,
$$
     \sum_{m\in\mathcal M}\Lambda_*(b+s h m)
                       \ \ge\ (1-\epsilon)\frac{Y}{4}\frac{h}{\phi(h)}.
                                                                    \tag{1}
$$

* **Fixed class.** Fix a nonzero integer $b$, take $s=+1$, $H\to\infty$, $Y=(\log H)^B$, $x=4HY$, $L=\log x$ and $H<h\le2H$. We use [Karalis–Cleveland, fixed shift, version 4, Corollary 2.4](https://doi.org/10.5281/zenodo.24925514), abbreviated F. No hypothesis on zeros is needed. In particular, for all these moduli outside the stated exception there is a prime $p\equiv b\bmod h$ with $h<p\le 2h(\log h)^B$.
* **Class of an even target.** Take $b=x=N$ even, $s=-1$, $L=\log N$, $Y=L^B$, $H=N/(3Y)$ and $H<h\le3H/2$. Here we use [Karalis–Cleveland, Goldbach target, version 4, Corollary 2.8](https://doi.org/10.5281/zenodo.24915629), abbreviated K, under its hypothesis of a fixed zero-free half-plane for Dirichlet $L$-functions. All the primes counted in (1) belong to $[N/3,2N/3]$. In particular (1) applies to all but $O(HL^{-A_0})$ of the **prime** moduli in the interval after deleting the prime divisors of $N$. In this case it counts $N=p+hm$ with $p,h$ prime and $Y<m\le5Y/4$.

The parameters in the second case can depend on the zero-free half-plane. No assertion of an effective threshold is made. Unlike [Proposition 75](ShortCofactors.md) and [Karalis–Cleveland on one residue class, version 2](https://doi.org/10.5281/zenodo.24891561), (1) only gives a lower bound. Those two estimates have longer minimum quotient ranges. For even fixed shifts F, Theorem 1.9 and Corollary 1.10 as strengthened by Theorem 1.17(iii), already give a logarithmic-power bound for the least prime above almost every **prime** modulus, with seven prime factors prescribed in the multiplier. Here we want the near-full lower count for general moduli and an exception saving in powers of $\log H$, and allow the quotient to have additional factors. We make no priority claim. The reflected estimate does not permit taking $m=1$.

## 1. Two scales and two moments

In both settings $HY\asymp x$ and $v_m\in[x/5,4x/5]$ for large $x$. Choose a precision parameter $D>A_0+20$, with $D>30$. Put
$$
       w=L^{100D},\qquad z=\exp(L^{.4}),\qquad U=x^{.1},\qquad
       F_w(v)=\prod_{\ell\le w}(1-1/\ell)^{-1}1_{P^-(v)>w}.
$$
Prime letters in products are understood to be primes. Use $B_1(v)$ and $R(v)$ from [(4) of Proposition 93](PredecessorInteractions.md#3-a-single-replacement-removes-the-type-ii-term), with the $U,z$ just specified and $B_1$ in place of the name $B$ for the short sum. Thus for the integers under consideration
$$
          1_{P^-(v)>z}\Lambda(v)=B_1(v)+R(v).
$$

Choose $k$ sufficiently large for the bilinear step in Section 2, depending on $D$. A band $\mathcal P_i$ is a union of $J$ consecutive intervals of primes with logarithms in
$$
        (2^u b_i\log L,2^{u+1} b_i\log L],
              \qquad 0\le u<J,
$$
omitting primes dividing $b$. Here $b_i$ are fixed positive real constants with $b_1>200D$ sufficiently large for the same bilinear step and $b_{i+1}\ge 7\cdot 2^J b_i$. Thus any choice of one interval per band is an admissible family for F or K respectively. In F no primes of the fixed $b$ occur once $x$ is large. Put
$$
  V_i=\sum_{\ell\in\mathcal P_i}\frac1\ell=J\log 2+o(1),\qquad
  W(m)=\prod_{i=1}^k\frac{\omega_i(m)}{V_i},\qquad
  \omega_i(m)=\sum_{\ell\in\mathcal P_i}1_{\ell\mid m}.
$$
The omission of primes of $b$ changes each $V_i$ by $O(L^{1-b_1})$. Choose $J$ large after $k$ so that $\prod_i(1+1/V_i)<1+\epsilon/20$ for large $x$. All these choices precede the choice of $B$. We always take $B>300D$ and sufficiently large in terms of the bands and $\epsilon$. On $m\le 2Y$, $W(m)$ is bounded by a constant independent of $x$ because all marks exceed $L^{b_1}$. Constants may depend on the fixed choices.

For $j=1,2$ we will show
$$
 \sum_{h:\,(h,b)=1}\left|
    \sum_{m\in\mathcal M}W(m)^j
           \big(\Lambda_*(v_m)-F_w(v_m)\big)\right|
                                  \ll HY L^{-D}.                     \tag{2}
$$
The interval for $h$ is the one in the statement throughout. The use of two positive moments lets us remove the marks in a lower bound without having to evaluate the prime sum over the integers missing some of them.

## 2. The bilinear term can carry the two weights

First restrict $m$ to $(m,b)=1$. For $(m,b)>1$ a prime $v_m$ must divide $b$, possible on at most $x^{o(1)}$ pairs by the divisor bound on $|v_m-b|$. The sieve $F_w$ is zero here unless every common prime factor exceeds $w$. Such $m$ have count $O(Y L/w)$ by summing over prime divisors of $b$ not exceeding $5Y/4$. This costs $O(HY L^{-D-1})$ since $F_w\ll\log L$. Replacing $\Lambda_*$ by $1_{P^->z}\Lambda$ in the remaining sum costs at most $x^{1/2+o(1)}$ by counting proper powers and factorizations of $|v_m-b|$.

We use F, Corollary 2.4, or K, Corollary 2.8, in the following common form. For any fixed $D_1$, take $k$ large enough and then $b_1$ large enough. For each choice of one subinterval per band let $\mathcal A$ be the products of one selected prime from each. With $I'\subset[x/6,5x/6]$ an interval and $\gamma$ an arbitrary function bounded by 1,
$$
 \left|\sum_{v\in I',\ (v,b)=1} R(v)
           \sum_{a\in\mathcal A,\ a\mid |v-b|}
                  \gamma(|v-b|/a)\right|\ll xL^{-D_1}.              \tag{3}
$$
Here the sign of $v-b$ is the one in the relevant case. In fact use the parameters $\theta_2=.1,\zeta=.4,\iota=.1,\varrho=.4$, length exponent $.09$ and, in K, central margin $1/6$. Split the two factors of $v$ in $R$ into $O(L^2)$ dyads above $U$. Their dyadic lengths have product between $x/24$ and $x$ for contributing boxes. The first coefficient is the rough Möbius function on an interval, with the unit mask, and the second is bounded by $L$ on rough units. In F use $\zeta_\beta=\zeta$ and choose $E>2D_1+20$ in Corollary 2.4, with $k$ meeting Theorem 2.3. The number of multiplier scales there is $O(\log L)$ and the normalized coefficient norm for $|\gamma|\le1$ is bounded. In K use Corollary 2.8 at precision $D_1+4$. In both cases the reciprocal normalizations are bounded above and below by fixed positive constants. The fixed-shift statement includes odd shifts by F, Remark 2.5.

Dualize the absolute sum over $h$ using coefficients $|s_h|\le1$ supported on allowed $h$. Write $V=\prod_iV_i$. Except when a band prime divides $m$ twice, we have
$$
    W(m)^j=\frac1{V^j}\sum_{\mathcal A}\sum_{a\in\mathcal A,\ a\mid m}
                       \prod_i(1+\omega_i(m/a))^{j-1},              \tag{4}
$$
where the outer sum runs over the $J^k$ choices. Both sides are bounded for $m\le2Y$. The exceptional $m$ have count $O(Y L^{-b_1})$ by summing $Y/\ell^2$ over possible primes. Their total cost here is $O(HY L^{3-b_1})$, since $|R(v)|\le L\tau(v)$ and
$$
 \sum_h \tau(b+s h m)^2\ll H L^3\qquad((m,b)=1).                    \tag{5}
$$
For (5) bound $\tau^2\le\tau_4$ and remove a largest factor of an ordered quadruple. Each remaining product $d\ll x^{3/4}$ gives at most $O(H/d+1)$ solutions, weighted by $\tau_3(d)$, since a contributing $d$ is prime to $m$. Here $x^{3/4}=o(H L^{-C})$ for every fixed $C$.

To implement the moving interval $m\in\mathcal M$, split $h$ into $O(L^{10D})$ intervals of length at most $H L^{-10D}$. Freeze $h$ at an endpoint when setting the cutoff for $v=b+s h m$, using the actual $h$ everywhere else. The frozen interval lies within the margin of (3). Only $O(YL^{-10D}+1)$ integers $m$ at the two boundaries can be affected, independently of the segment, and $m\le2Y$ still holds. Equation (5) gives an acceptable total error.

For each segment and $\mathcal A$ the coefficient in (3) is now, up to the fixed normalization,
$$
      c(t)=\sum_{\substack{h\mid t,\ h\ {\rm in\ the\ segment}\\
                                      t/h\le2Y,\ (t/h,b)=1}}
             s_h\prod_i(1+\omega_i(t/h))^{j-1}.
$$
Indeed $t=|v-b|/a=h(m/a)$. In particular $|c(t)|\ll\tau(t)$. Truncate at $\tau(t)\le L^{40D}$. Before summing over segments the error per segment is bounded by a constant times
$$
 L^{1-40D}\sum_{a\in\mathcal A}
      \sum_{\substack{t\ll x/a\\ b+sat\in I'}}
                 \tau(t)^2\tau(b+sat)\ll x L^{11-40D}.
$$
This follows by Cauchy using $\tau^4\le\tau_{16}$ and (5) with $a$ in place of $m$ and length $O(x/a)$, then the bounded reciprocal mass of $\mathcal A$. Apply (3) to the remaining coefficient scaled down by $O(L^{40D})$, with $D_1=60D$. All logarithmic costs, segments and dyads fit within this choice. This proves the part of (2) involving $R$.

## 3. Dispersion of the short sum in the long variable

For each $m$ in $\mathcal M$ coprime to $b$ define
$$
         Z_m(h)=B_1(v_m)-F_w(v_m).
$$
We claim that on the **unrestricted** interval $\mathcal H$ for $h$,
$$
 \begin{split}
    \frac{1}{|\mathcal H|}\sum_{h\in\mathcal H} Z_m(h)^2
                                       &\ll L^6,\\
    \left|\frac1{|\mathcal H|}\sum_{h\in\mathcal H} Z_m(h) Z_n(h)\right|
                                       &\ll L^{-10D}\qquad(m\ne n).
 \end{split}                                                        \tag{6}
$$
Lengths in these formulas can be taken to be the real interval lengths. The first bound follows from (5). We detail the second one, because the variable $m$ here can be shorter than *every* fixed power of $x$.

Let $\rho_\ell(m,n)$ be the number of residues of $h$ modulo $\ell$ at which $v_m v_n$ vanishes. Since $(mn,b)=1$, each form alone has zero or one root. Put
$$
       K_w(m,n)=\prod_{\ell\le w}
             \frac{1-\rho_\ell(m,n)/\ell}{(1-1/\ell)^2}.
$$
For any choices $G_1,G_2$ from $\{B_1,F_w\}$ and $m\ne n$, we have
$$
 \frac1{|\mathcal H|}\sum_{h\in\mathcal H}G_1(v_m)G_2(v_n)
                              =K_w(m,n)+O(L^{-10D}).                \tag{7}
$$
Subtracting the four combinations proves (6).

To see (7), use threshold $z$ on a $B_1$ side and $w$ on an $F_w$ side. On each $B_1$ side open the rough divisor $d\le U^2$ in (4) of Proposition 93. Its coefficient is $O(L)$ with total variation $O(L)$ in $h$. The coefficient for a given product in the second sum is bounded using $\sum_{j\mid d}\Lambda(j)=\log d$. A side with $F_w$ has only divisor 1 and its constant Euler multiplier. All primes of a rough divisor exceed $z$, and $m,n,|m-n|<z$ for large $x$.

For divisors $d,e$ on the two sides the two congruences select at most one class modulo $[d,e]$. For $(d,e)=1$ they select exactly one. Otherwise, writing $g=(d,e)$, compatibility requires $g\mid b(m-n)$ and hence $g\mid b$. The cost of the noncoprime main densities, or of their omission from an independent product, is negligible. In fact
$$
  \sum_{\substack{d,e\le U^2,\ P^-(de)>z\\
             g=(d,e)>1,\ g\mid b}}\frac1{[d,e]}
        \ll L^2\!\sum_{\substack{g\mid b,\ g>1\\P^-(g)>z}}\frac1g
        \ll L^3/z.
$$
For the independent product $1/(de)$ one may also need to discard common primes not dividing $b$ at cost $O(L^2\sum_{\ell>z}\ell^{-2})$.

Independently of these classes, sieve the residues up to the two thresholds. At $\ell\le w$ the forbidden set is the union of the two root sets. Above $w$ through $z$, retain just the roots for the $B_1$ sides. The survival density is the product of the corresponding fractions. To justify this with arbitrary log precision, truncate the union inclusion-exclusion at adjacent orders near $C_D\log L$. The sum of the root densities is at most $2\log L+O(1)$, so the next term of the elementary symmetric sums saves any desired power of $L$ by choosing $C_D$ large. The rough divisor harmonic sums including coefficients cost $O(L^4)$ in the two legs. The moduli of the small-prime restrictions are at most $z^{C_D\log L+2}=x^{o(1)}$, with at most $2^{C_D\log L+2}$ classes each. Counting by CRT and partial summation for the coefficients gives total rounding error $O(x^{.4+o(1)})$ before dividing by $|\mathcal H|$, using $U^4=x^{.4}$. The upper and lower truncations apply with coefficient signs handled separately, or by bounding the absolute remainder by the next nonnegative term.

After these steps the sums of the rough divisor coefficients with weight $1/d$ at each position are
$$
           \prod_{\ell\le z}(1-1/\ell)^{-1}+O_F(L^{-F})
$$
for arbitrary fixed $F$, by the rough Möbius calculation in [Proposition 93, Section 4](PredecessorInteractions.md#4-the-quotient-weight-and-estimates-for-progressions). That calculation applies with $\log U/\log z=.1L^{.6}$. Each $F_w$ side already has its Euler multiplier. Below $w$ the local result is precisely $K_w(m,n)$. Above $w$ the remaining product is $1+O(L/w)$, since the normalized factors at primes not dividing $bmn(m-n)$ differ from 1 by $O(1/\ell^2)$ and the exceptional primes above $w$ have reciprocal sum $O(L/w)$. This uses $m\ne n$. The crude bound $K_w(m,n)\ll (\log w)^2$ suffices. These estimates prove (7), even when a small prime forbids all classes.

Now square $\sum_{m\in\mathcal M,\,(m,b)=1} W(m)^j Z_m(h)$ and enlarge the $h$-sum to all of $\mathcal H$. By (6), the mean square divided by $Y^2$ is
$$
                      O(L^6/Y+L^{-10D}).
$$
Since $B>300D$, Cauchy's inequality proves the rest of (2).

## 4. The elementary sieve and removal of the weights

For each allowed $h$ expand either $W$ or $W^2$ as a positive sum over marked divisors $d$ of $m$, with $d$ the least common multiple of the one or two selected products, respectively. All primes of $d$ exceed $w$ and
$$
           d\le L^{2\sum_i 2^J b_i}.
$$
Choose $B$ large enough that $Y/d\ge w^s$ for a sufficiently large fixed sieve parameter $s$ here, distinct from the sign in $v_m$. The following estimate holds with relative error at most $\epsilon/100$ for all large $x$:
$$
       \sum_{m\in\mathcal M,\,d\mid m} F_w(v_m)
         = \frac{Y}{4d}\prod_{\substack{\ell\le w\\\ell\mid h}}
                          (1-1/\ell)^{-1}(1+O_*(\epsilon/100)).
                                                                    \tag{8}
$$
Here $O_*(a)$ denotes a number of absolute value at most $a$. Indeed on $m=dj$ there is one forbidden residue of $j$ at each $\ell\le w$ not dividing $h$, none at the others because $(b,h)=1$. Apply the [fundamental lemma of the sieve, Theorem 3.6](https://ford126.web.illinois.edu/sieve2023.pdf#page=38) with level $(Y/d)^{1/2}$ and sieve limit $w$. The dimension-one bounds are uniform over the omitted primes. The relative main-term error tends to zero as $s$ increases, and the rounding error $O((Y/d)^{1/2})$ before the Euler multiplier is negligible. The product in (8) is $h/\phi(h)$ up to relative $O(L/w)$.

The sums of $1/d$ with the respective coefficients from the two expansions are
$$
          1,\qquad
          \prod_i\left(1+\frac1{V_i}
                     -\frac{1}{V_i^2}\sum_{\ell\in\mathcal P_i}\ell^{-2}\right).
$$
The second formula distinguishes equal and different marks in each band. By the choice of $J$, (8), (2) and Markov's inequality, outside $O(H L^{-A_0})$ exceptions, with $M_h=(Y/4)h/\phi(h)$ we have
$$
 \sum_{m\in\mathcal M} W(m)\Lambda_*(v_m)\ge(1-\epsilon/20)M_h,\qquad
 \sum_{m\in\mathcal M} W(m)^2\Lambda_*(v_m)\le(1+\epsilon/8)M_h .
$$
By Cauchy's inequality the prime sum on the support of $W$ is at least $(1-\epsilon/20)^2 M_h/(1+\epsilon/8)\ge(1-\epsilon)M_h$. This proves (1), even with a requirement that $m$ have a prime divisor in every band.

There are two separate limitations on taking a single quotient. The diagonal estimate in (6) is divided by the length $Y$ of the family in the second moment. More importantly, the function in (4) vanishes at $m=1$. In particular one cannot infer the Goldbach assertion by applying (1) to smaller and smaller intervals until reaching the first integer.
