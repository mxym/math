# An upper bound with an arbitrary selection of the multiplier

Use $N,L,W=w^2,S,M=M_w,\mathcal A_\eta,X_a,g_N,Q_\eta$ of [Theorem 45](FourPrimeVariance.md). Thus $X_a$ compares a weighted count of primes $p,q$ with $N=p+aq$ to $M/a$. Set
$$
 t_a=1-\frac{\log a}L,\qquad
 d_*=\frac{249}{448},\qquad
 D(t)=\min\{d_*,\max(1-t,6t/5)\},\qquad
 C(t)=\frac{2}{D(t)} .
$$
The two constant ranges for $D$ are separated by the interval $(1-d_*,5d_*/6)$, contained in $(0,1/2)$.

**Proposition 101.** Use [Lichtman, Propositions 3.2 and 5.2](https://arxiv.org/html/2309.08522v1#S5), with the uniformity in the residue and $\theta=7/32$. Then at every fixed $\eta>0$ as in Theorem 45,
$$
 \sum_{a\in\mathcal A_\eta}\frac{(X_a-C(t_a))_+}{a}=o_\eta(1).       \tag{1}
$$
In particular $C(t)\le 11/3$ everywhere, and $C(t)=896/249$ off the indicated interval. This improves the constant 4 in [Theorem 47, (6)](FiniteFourPrime.md). The unweighted four-prime count satisfies
$$
 \limsup_{\eta\downarrow0}\limsup_{\substack{N\to\infty\\2\mid N}}
          \frac{Q_\eta}{e^{-\gamma_E}/\eta}
 \le \frac4{d_*}+\frac{11}3\left(\log\frac{11d_*}6-1\right)
 <3.59904 .                                                         \tag{2}
$$
These are upper estimates, without any zero-free half-plane hypothesis. The [criterion from Proposition 100](CenteredMarks.md) needs leading coefficient 1 and an additive bound. The improvement in (2) still leaves an error of order $1/\eta$ on this scale.

## 1. The distribution estimate needed on a selected source

Take $.54<d<d_*$ and restrict $a$ to a closed set of $t_a$ on which $D(t_a)>d$ with fixed margin. Allow **arbitrary** coefficients $|b_a|\le1$ there. Put
$$
 B(j)=W(j/N)\sum_{a q=j,\ q\ {\rm prime}} b_a\,\frac{\log q}L,\qquad
 \Delta_j(m)=\mathbf1_{j\equiv N\bmod m}
                -\frac{\mathbf1_{(j,m)=1}}{\phi(m)} .
$$
Here and throughout $b_a=0$ off the selected part of $\mathcal A_\eta$. The support of $W$ forces $q\ge N^\eta/3$. We can omit $q\mid N$ at power cost in the distribution estimate, since $\sum_{q\mid N,\,q>N^\eta/4}1/q\ll L N^{-\eta}$. We include such $q$ for convenience.

Take the large-prime upper Rosser list of [Proposition 73, §1](DoubleLinear.md) at level $N^d$. The list primes in decreasing order are between $z=N^\delta$ and $N^{d/3}$, and do not divide $N$. The sign is $(-1)^j$ at length $j$, subject to the cube condition at odd positions. Write $\lambda_r$ for the resulting coefficient at product $r$, with $\lambda_1=1$. For $c\le N^\omega$ supported on primes $\le z$ and coprime to $N$ take arbitrary $|\sigma_c|\le1$. We prove, for every fixed $A$,
$$
       \sum_{c,r}\sigma_c\lambda_r \sum_j B(j)\Delta_j(cr)
                \ll_{A,\eta,\delta,d} NL^{-A}.                      \tag{3}
$$
The margins in $D(t_a)>d$ are fixed in the implied constant. First choose all power losses sufficiently small depending on those margins, $d$ and $\eta$, including $\omega>0$. Then $\delta$ can be taken arbitrarily small and fixed relative to $\omega$. No uniformity in $\delta\downarrow0$ is asserted in (3).

Partition list primes dyadically as in [Proposition 73, §2](DoubleLinear.md#2-dividing-a-list-of-primes-into-groups). Their lower-endpoint exponents $t_i$ in any contributing box obey
$$
                \sum_{i<j} t_i +2t_j\le d .
$$
Thus all of the list, or the suffix after any prefix, fits into **two** specified capacities whose sum is the remaining budget. Insert primes in order, since failure to fit the next one in either group would contradict the displayed condition. Grouping decisions depend just on the dyads. Separate the original comparisons after grouping by the half-integer Perron integrals there, losing only powers of $L$. Each grouped coefficient is bounded in terms of $\delta$ by unique factorization. The small part $c$ is recovered from its disjoint prime support if attached to a group.

Put $b_0=2d_*-1=25/224$. If the dyadic sum of list exponents is below $b_0$, (3) follows directly on these boxes, before expanding the prime, by [Theorem 41, (3)](AllPrimeMultipliers.md#1-convolution-in-full-scale-progressions) at modulus $\le N^{b_0+\omega+o(1)}$. The negligible $q\mid N$ case follows by the divisor bound on $N-j$ and the polylogarithmic reciprocal modulus sum.

For other boxes replace the prime logarithm by $\Lambda(q)\mathbf1_{P^-(q)>z_0}$ with $z_0=(N/3)^{1/(\log\log(N/3))^3}$. Proper powers $q\ge N^\eta/3$ cost $N^{1-\eta/2+o(1)}$ by their reciprocal sum, using the same two bounds. Expand by the order-three Heath-Brown identity with cut at $2(N/3)^{1/3}$ on the Möbius variables. This is allowed since $q\le2N/3$. All slots inherit the roughness condition. Use smooth dyadic partitions of the free variables and ordinary dyads for the others. There are at most six slots in addition to $a$. For an arbitrarily small fixed $\epsilon_0>0$, consider slots of length $N^v$ in
$$
                       \epsilon_0\le v\le 1-d-\epsilon_0 .           \tag{4}
$$
Here we may choose $\epsilon_0\ll\eta$ depending on the distribution margins.

## 2. A slot of intermediate length, or two long slots

When (4) holds for some slot, use it as the first variable of Lichtman Proposition 5.2. Its coefficient has the required Siegel–Walfisz condition with auxiliary masks as in [the angular estimate, §2](../AngularPrimeDomination.md#2-the-true-source-and-the-uniform-progression-hypotheses). Importantly the unrestricted $b_a$ is in the **other** coefficient. The latter is bounded by divisor powers times $O(L)$, so the same trimming at a large log power works by Cauchy and fixed divisor moments of $j,N-j$. Smooth products separate by Mellin inversion, with frequencies truncated at a log power. This leaves the four length conditions of [Proposition 100, (2)](CenteredMarks.md), with shift exponent $1+o(1)$ allowed here since $N=3(N/3)$. We give the choices ignoring arbitrarily small losses and check strict margins first.

Let $v_c=d-2b_0$. For $v\le v_c$ give the shortest prefix reaching $b_0$ to the second group. Its sum $b$ lies in $[b_0,2b_0]$ by decreasing order and $d/3<2b_0$. Pack the remainder with first and third group capacities $v,d-b-v$. At those capacities the last three left sides of the length conditions are at most
$$
        2d-b,\qquad 2d+3b+\theta,\qquad
        2d+3b+2\theta(d-2b) .
$$
The first is strictly below 1 since $2d_*-b_0=1$. The second is strictly below 2 since $2d_*+6b_0+\theta=2$, and the third is smaller since $d-2b<1/2$.

For $v\ge v_c$ pack the full list with first and second capacities $v,d-v$ and leave the third empty. Now the three bounds are
$$
       v+d,\qquad 5d-3v+\theta,\qquad
                 (5-2\theta)d-(3-4\theta)v .
$$
The first is $\le1-\epsilon_0$ and the other two decrease from the preceding bounds at $v=v_c,b=2b_0$. In both constructions decrease the first capacity by a sufficiently small fixed amount and increase its partner by the same amount, then attach $c$ to the third group. This gives the first length condition strictly, while all remaining margins persist for sufficiently small $\omega$. The dispersion parameter in Proposition 5.2 is chosen last. This proves (3) for all boxes having a slot in (4).

With no such slot, all Möbius slots are short. At least one free slot exceeds $N^{1-d-\epsilon_0}$ since their product together with the Möbius slots is $\ge N^\eta/3$. At most two do. If two do, their product is $\gg N^{2-2d-2\epsilon_0}$. Group everything else, including $a$, in the coefficient of [Lichtman, Proposition 3.2](https://arxiv.org/html/2309.08522v1#S3). This is valid since
$$
              d+\omega < (2/3-3\epsilon)(2-2d-2\epsilon_0)
$$
for small enough parameters, by $d_*<4/7$. The free slots carry at most one logarithm. The smooth dyadic cutoffs are allowed by the smooth version in [Maynard II, §7](https://arxiv.org/html/2006.07088#S7), and $W$ by partial summation on the product. The residue bound of the proposition is uniform. This proves (3) on these boxes as well.

## 3. One long free slot with a possibly large multiplier

This case requires a separate argument since $a$ need not be short. The long slot implies $t_a\ge1-d-\epsilon_0-O(1/L)$. The fixed margin in $\max(1-t_a,6t_a/5)>d$ then implies
$$
                   \alpha:=\log_N a <1-5d/6                         \tag{5}
$$
with a fixed margin. More precisely this follows by taking $\epsilon_0$ smaller than a quarter of the original margin. We can use the exponent $\alpha$ of the dyadic length of $a$ in (5), changing only $O(1/L)$.

Write $b$ for the product of the other slots, $b\ll N^{5\epsilon_0}$. For the long variable $m$ expand roughness by inclusion-exclusion on primes $\le z_0$ through $\lfloor(\log\log N)^2\rfloor$ factors. The resulting divisor $s$ has size $N^{o(1)}$. This truncation is sufficient in **absolute** error summed against all the other coefficients. Indeed a nonzero error requires $\omega(m)\ge\lfloor(\log\log N)^2\rfloor$, where $\omega(m)$ here counts distinct prime factors. For $j=abm$ the error majorant, including divisor multiplicities, is bounded by
$$
  L^{O(1)}\,2^{-\lfloor(\log\log N)^2\rfloor}
            \tau(j)^{O(1)}\big(\tau(N-j)^{O(1)}+L^{O(1)}\big).
$$
Use $\tau(j)\ge 2^{\omega(m)}$ on these integers, bounding the untruncated and truncated weights by an additional divisor power. Summation by Cauchy saves arbitrary log powers.

Set $B=bs$ and $m=sl$, so the physical variable is $j=aBl$. We have $(B,a)=1$ by $5\epsilon_0<\eta$ and the cutoff on prime factors of $a$. Fix $b,s,c$. Only $(aB,cr)=1$ contributes to (3), since $(cr,N)=1$. In the principal sum over $l$ replace
$$
 \frac1{\phi(cr)}\sum_{(l,cr)=1} f(l)
                  \quad\text{by}\quad
 \frac1{cr}\int f(x)\,dx ,
$$
where $f$ includes the smooth central and dyadic weights and the possible logarithm on the long slot. The error by divisor expansion is $O(L^{O(1)}\tau(cr)/\phi(cr))$ per tuple, hence $O(N^{\alpha+5\epsilon_0+o(1)})$ after summation. The integral is the zero frequency of Poisson summation on $l\equiv N\overline{aB}\pmod{cr}$.

Take a dyadic product scale for $r$ of exponent $\beta\le d+O_\delta(1/L)$, or equivalently use the product of the dyadic prime lengths up to fixed factors. When $\alpha+\beta$ is below 1 by a fixed amount dominating $5\epsilon_0+\omega$, ordinary rounding suffices. Otherwise the dyadic nonzero frequencies $|h|\asymp H$ have exponent
$$
         \nu=\log_N H\le \alpha+\beta-1+O(\xi)
$$
after truncation with arbitrary power saving. Here $\xi$ is sufficiently small relative to (5), and $\epsilon_0,\omega$ can be taken much smaller than $\xi$. For instance use rounding below $1-2\xi$ and truncate at $N^\xi\max(1,craB/N)$ up to fixed dyadic factors.

Split $r=k l'$ by the two capacities $d/2,d/2$. With dyadic exponents $u_1,u_2$ of $k,l'$ we have
$$
                 u_1+u_2=\beta+o(1),\qquad u_i\ge\beta-d/2-o(1).
$$
Reciprocity and CRT turn the Poisson phase into
$$
 e\!\left(\frac{hN}{aBcr}\right)
 e_a(-hN\overline{Bc}\,\overline r)
 e_B(-hN\overline{ac}\,\overline r),
 \qquad e_j(y)=\exp(2\pi i y/j).
$$
The first factor combines with the smooth transform. Separate these weights on dyadic scales by Fourier inversion in the log variables as in [Theorem 72, §1.3](CoupledQuarter.md#13-the-frequency-sum). In particular the Fourier transform decays rapidly in $hN/(aBcr)$, also after differentiating the combined factor. The last phase is a weight in $h$ at fixed $a$ after splitting $k,l'$ into classes modulo $B$, at a cost at most $B^2$. The middle phase has unit numerator modulo $a$ since $(a,N)=1$.

We now use [Theorem 39, (2)](ReciprocalEnergy.md#1-two-estimates-on-a-dyadic-block) with modulus $a$ and the two grouped variables $k,l'$. Its coefficients can depend on $a$ and its proof permits a different unit numerator for each $a$. The four exponents in the fourth power of its relative bound are
$$
       3\nu-u_2,\quad 4\nu-\alpha,\quad
       3\nu+\alpha-\beta-u_1,\quad 4\nu-2u_1 .
$$
All are strictly negative. Up to $O(\xi)+o(1)$ their respective upper bounds are
$$
 \begin{array}{ll}
 3\alpha+5d/2-3,&3\alpha+4d-4,\\
 4\alpha+3d/2-3,&4\alpha+3d-4 .
 \end{array}                                                        \tag{6}
$$
For the first use (5). For the other three, substitution of $1-5d/6$ gives $3d/2-1$, $1-11d/6$ and $-d/3$, respectively. Thus the third is strictly negative for $d\ge6/11$ by the margin in (5). For fixed $d<6/11$ the long slot itself gives $\alpha\le d+\epsilon_0+o(1)$, so the third is at most $11d/2-3+4\epsilon_0+o(1)<0$ on choosing $\epsilon_0$ sufficiently small.

The lengths of both grouped variables have a positive lower exponent in the relevant boxes since $\beta\ge1-\alpha-2\xi$ and (5) holds. Also $H$ is smaller than either length by a power. We obtain a power saving depending on the fixed margins. Multiplying by the Poisson factor of size $O(L^{O(1)} N/(aBcr))$ on these dyads gives $O(N^{1-\rho}/(Bc))$ before the residue splitting loss, for some $\rho>0$. All remaining losses including $B^2$ and the choices of $b,s,c$ can be absorbed by taking $\epsilon_0,\omega$ small relative to this saving. For $d<6/11$ keep, for instance, half the strict margin $3-11d/2$ before choosing these small parameters. The power savings in (6) do not depend on the number of primes in a fixed list. Dyads and separated comparisons cost only fixed log powers depending on $\delta$. This finishes (3).

## 4. From the selected source to the four-prime sum

For $0\le b_a\le1$ sieve $N-j$ in $B(j)$. The product of the upper Rosser divisor sum and the indicator of survival through $z$ majorizes the prime indicator. The large-prime sum is nonnegative, so use the upper fundamental-lemma weight at level $N^\omega$ on the small primes missing $N$. We can also use the majorant without sieving primes dividing $N$. Use $\log p/L\le1$, drop the restrictions $q>N^\eta,(a,q)=1$ at this upper-bound step, and apply (3).

In the principal sum remove $(aq,cr)=1$ at power cost. Each prime of $aq$ is $>N^\eta/4$ and there are $O_\eta(1)$ of them. The sum of $1/\phi(cr)$ over moduli containing any one of them is $O(N^{-\eta}L^{O(1)})$. This estimate uses bounded multiplicity of $cr$ and is valid before expanding the prime weight. By the prime number theorem
$$
                 \sum_j B(j)=(1+o_\eta(1))\frac{N\int W}{L}
                                           \sum_a b_a/a .
$$
The small-prime product is
$$
 \prod_{\ell\le z,\ \ell\nmid N}\left(1-\frac1{\ell-1}\right)
   =(1+o_\delta(1))\,S\prod_{\ell\le z}(1-1/\ell).
$$
The relative upper sieve error here tends to zero as $\omega/\delta\to\infty$. In the large-prime model one may replace $1/\phi(r)$ by $1/r$ since $P^-(r)>z$ and $r$ has bounded rank. The absolute reciprocal sum is bounded at fixed $\delta$. Now [Proposition 73, (2)](DoubleLinear.md) with the same Rosser construction gives the upper coefficient $2/d$ for $L\prod_{\ell\le z}(1-1/\ell)\sum_r\lambda_r/r$. Its proof works unchanged for $.54<d<d_*$, since here it uses only the linear sieve at ratio 3.

Consequently, first letting $N$ grow and then decreasing $\delta$ at fixed $\omega$,
$$
       \limsup_N\ \sup_{0\le b_a\le1}
        \sum_a\frac{b_a}{a}(X_a-2/d)\le0
$$
on the permitted $t_a$ support. The sum of $1/a$ is bounded at fixed $\eta$. Partition $[0,1]$ into finitely many intervals and use $d$ arbitrarily close to the minimum of $D(t)$ on each closed interval from below. Taking $b_a$ to select the positive excess and shrinking the mesh proves (1) by continuity.

At fixed $\eta$, $X_a\ll_\eta1$ by [Theorem 46, (3)](FourPrimeUpper.md). Thus (1) gives
$$
  Q_\eta \le \sum_a X_a^2/a
          \le \sum_a C(t_a)X_a/a+o_\eta(1).
$$
The first inequality includes the diagonal and $a=1$ on the right. The measures $\sum_a (X_a/a)\delta_{t_a}/(e^{-\gamma_E}/\eta)$ have limiting mass one and converge to Lebesgue measure inside $(0,1/2)$ in the two limits, by [Theorem 46, (2)](FourPrimeUpper.md). Since $C-2/d_*$ is supported strictly inside that interval, the right side after normalization is at most
$$
 \frac2{d_*}
 +\int_{1-d_*}^{5/11}\left(\frac2{1-t}-\frac2{d_*}\right)dt
 +\int_{5/11}^{5d_*/6}\left(\frac5{3t}-\frac2{d_*}\right)dt.
$$
This equals the expression in (2). For the decimal bound use $\log(1+u)\le u-u^2/2+u^3/3$ at $u=11d_*/6-1=17/896$. This proves (2).
