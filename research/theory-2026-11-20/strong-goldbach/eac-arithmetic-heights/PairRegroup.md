# Reusing thirteen fine lower bounds in the factor-restricted Goldbach sieve

This is a deduction **conditional on the component estimates** of [Guo, Li, Luo, Shen and Yan, arXiv:2612.04463v1, Sections 2.4 and 3.4, in particular pp. 33–34](https://arxiv.org/pdf/2612.04463#page=33) and the indicated rows in [their supplement](https://github.com/Nero-17/goldbach-below-two). It does not follow from the statement of their Theorem 3.12 alone. We use their signed-sieve comparison as input and do not claim an independent proof of the distribution estimates or quadratures behind it.

Let $D_b(N)$ count distinct primes $p$ for which $N=p+rq$ with $q$ prime, $r$ prime or 1, $r\le q^b$. Write $L=\log N$ and $H_N=\mathfrak S(N)N/(2L^2)$, so the factor 2 in the usual binary singular series is removed. We use only an asymptotic conclusion on even targets.

**Proposition 62.** With the component inputs below, for all sufficiently large even $N$,
$$
                         D_{.699947}(N)>9\cdot10^{-6}H_N.             \tag{1}
$$
The integer score, roughness cutoff, charged positive part and excluded-pair comparison at $b_0=.699998$ are exactly those of the cited source. Only three positive lower estimates are regrouped. A separate ordinary level-$1/2$ upper bound handles the narrow extra strip. In Li–Liu notation this gives $1+1.699947$ under the stated inputs. It leaves open the case $r=1$ required for a prime pair.

[Pulin Shi, Sections 4–5](https://hexagonmath.org/pdf/2612.00670v1#page=5) discusses expanding coarse rows and reports a stronger numerical candidate $.69979759$ from a different choice of coefficients and meshes, with a further analytic transfer required. Here all thirteen lower estimates used in the replacement already occur with positive coefficients in the original public calculation. We do not use the newer numerical prices or assert priority for the regrouping idea.

## 1. Input and the exact integer identity

Use the frozen weight of Section 2.4 of the cited paper, on squarefree complements of a prime with all prime factors at least $N^{100/1149}$. Prime factors are placed in bands by their logarithms to base $N$. For labels 0 through 6 the successive endpoints are
$$
      100/1149,\ .105,\ .1195,\ .1345,\ .14275,\ .15175,\ .16675,\ .18375 .
$$
Use $n_i$ for the number of positions in band $i$. A fine pair row $T_{ij}$ counts the weight $n_i n_j$ on a complement if $i<j$, and $\binom{n_i}2$ if $i=j$. Sum over prime opponents, with the common roughness condition. Write $T^*_{IJ}$ for the same counts after merging into
$$
        U_0=\{0,1,2\},\qquad U_1=\{3,4\},\qquad U_2=\{5,6\}.
$$
These are precisely the parent indices 100, 101, 102 in the public weight. At each integer separately,
$$
                 T^*_{IJ}=\sum_{\substack{i\in U_I,\ j\in U_J\\i\le j}}T_{ij}
                              \quad(I\le J).                          \tag{2}
$$
Here the notation is also used for the summands. For $I=J$, expand the binomial of the sum, so a pair from two different fine bands is counted **once**. The identity follows without any assumption of independence.

We need the following inputs from the source.

* In the signed comparison divided by 18, after subtracting the original upper bound on the excluded pairs at $b_0$, the directed lower margin with reserve $1/25000$ is greater than $3439258/10^{12}$ in units of $H_N$.
* The positive pair rows have individual lower main-term estimates in the tables recorded below, with a transfer error bounded by the stated $3\cdot10^{-7}$ per unit of absolute coefficient before division by 18. The original aggregate absolute coefficient bound for that error is $739.3281823$. The other aggregate errors are covered by $21\cdot10^{-6}$ after division. Only the specified lower estimates on the same rows are needed, with their original physical cutoffs and error rules.

For the data use `work/below170/weights/advance-actual-seed.json` and the eight original replacements in `work/below170/weights/proof-1700.json` in [sieve-170.zip](https://github.com/Nero-17/goldbach-below-two/blob/main/supplements/sieve-170.zip). Price entries in the following table are in units $10^{-14}H_N$. The weight numerator has denominator $10^7$.

| Parent | Weight numerator | Parent lower | Sum of fine lowers | Increase |
|---|---:|---:|---:|---:|
| 0,1 | 58387598 | 66163932397034 | 66259990925236 | 96058528202 |
| 1,1 | 43869536 | 8877389422637 | 8904189255060 | 26799832423 |
| 1,2 | 27821561 | 26885810022747 | 27022915984643 | 137105961896 |

The individual thirteen numerators are in [the rational calculation](check_pair_regroup.py). The fine pair $(4,5)$ uses the lower $6819363221465/10^{14}$ of Table 2 of the paper.

## 2. Effect of the replacement

Move each displayed positive coefficient to all its fine children in (2). This introduces no new physical sieve estimate. Each child has exactly its original support. Multiplying an existing lower estimate by a larger positive number merely multiplies its error bound by the same factor. Most importantly (2) leaves the total weight of **every** factorization unchanged, including those with repeated band labels and those with other factors outside the seven bands. Hence no nonlinear charge for taking the positive part, no subinterval deduction and no prime or semiprime upper weight changes.

There are 6, 3 and 4 children respectively. The increase in total absolute coefficient count is
$$
       \frac{5(58387598)+2(43869536)+3(27821561)}{10^7}
                      =46.3141745 .
$$
Even with that addition the error allowance
$$
  21\cdot10^{-6}+\frac{3\cdot10^{-7}}{18}(739.3281823+46.3141745)
                             <1/25000
$$
fits the original reserve. The change after division by 18 is
$$
  \Delta=\frac{529941241237902209}{900000000000000000000}
                           >.00058882360.                            \tag{3}
$$
Thus by the **component** inputs we have $D_{b_0}(N)/H_N>3439258/10^{12}+\Delta$ in the large range. This uses the original excluded-pair estimate only at its original endpoint.

## 3. The additional angular interval

For fixed $0<b<b_0<1$ we claim, independently of the component inputs,
$$
       D_{b_0}(N)-D_b(N)\le (8\log(b_0/b)+o(1))H_N.                   \tag{4}
$$
It suffices to upper-bound the number of actual primes $N-rq$ with $r,q$ primes and $q^b<r\le q^{b_0}$. Put $Y=N/L^5$. Products $rq\le Y$ cost at most $Y$ since $r<q$; primes $N-rq\le Y$ also cost at most $Y$. Nonunit terms cost $O(L)$ since the prime must divide $N$.

For $Y<rq<N$, both factors have lengths bounded below by fixed powers of $N$. The unrestricted number of such products in the strip is
$$
                    (\log(b_0/b)+o(1))N/L .
$$
Indeed use the ordinary prime number theorem twice, first on the $q$ interval at fixed $r$ and then by partial summation in $r$, or cover the region by rectangles of side ratios $1+L^{-2}$. Their number is polynomial in $L$, and the boundary rectangles have negligible integral by the change of variables $v=rq$, $t=\log r/\log v$, giving density $dv\,dt/(\log v\,t(1-t))$ with $b/(1+b)<t\le b_0/(1+b_0)$. Deleting the products with a factor dividing $N$ costs a power saving up to logs.

Sieve $N-rq$ for primes up to $D^{1/2}$ off $N$ at level $D=N^{1/2}\exp(-\sqrt L)$. The full-scale convolution proof of [Theorem 41, section 1](AllPrimeMultipliers.md#1-convolution-in-full-scale-progressions) applies to the two prime sequences on dyads. To impose the curved cutoffs exactly, fix $r$ and use the actual prime interval for small conductors. For large conductors separate $rq$ and each of the two rational-power inequalities by truncated Perron on their integer powers, taking the height a sufficiently large fixed power of $N$ and cutting at half-integers. In detail for $b=i/j$ use $r^j>q^i$ with the second integer replaced by $q^i+1/2$ in the Perron ratio. Equality is then excluded and the factors remain separated with bounded modulus. The upper inequality works by subtraction. This costs only fixed powers of $L$ and preserves the large sieve argument. Here only rational $b,b_0$ are required. The resulting summed progression errors save arbitrary log powers. As in [Theorem 47, section 1](FiniteFourPrime.md#1-a-bound-on-the-whole-exceptional-set), deletion of terms with $(rq,d)>1$ in the principal for modulus $d$ has power-saving total cost with sieve coefficients, since $r,q$ are polynomially large. The linear upper sieve therefore gives at most $(4+o(1))\mathfrak S(N)/L$ times the unrestricted count. All remaining prime complements exceed the sifting limit. This proves (4) for the required rational endpoints, and approximation from outside gives the same for real endpoints.

Finally take $b=.699947$. Even using $\log(b_0/b)\le (b_0-b)/b$ the remaining coefficient exceeds $9.36\cdot10^{-6}$ before the $o(1)$ in (4). This gives (1) for sufficiently large even $N$. $\square$

The script runs without the archive using the displayed source entries. With the public ZIP path as an optional argument it also verifies both input file digests and all sixteen entries against the archive. This calculation checks the regrouping and its numerical effect. It cannot validate the analytic inputs of the original paper.
