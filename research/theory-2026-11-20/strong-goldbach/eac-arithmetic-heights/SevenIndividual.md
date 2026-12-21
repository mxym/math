# Individual compact multipliers and a major-arc estimate on units

Use the family, notation, determinant and minor-arc inputs of [Proposition 81](SevenCompact.md). In this note we replace its major-arc step. Again [K denotes Karalis and Cleveland, v4](https://doi.org/10.5281/zenodo.24915629) ([PDF](https://zenodo.org/records/24915629/files/A-bilinear-estimate-at-a-Goldbach-target.pdf)). Their Section 16 uses a choice of two different Vaughan cutoffs to apply Burgess on the longer second variable. Here we need a larger set of characters than their Lemma 16.2 permits and allow a much smaller multiplier than their Theorem 1.19. Both variables being rough, the arithmetic factor of an arc can be estimated as one operator on units.

**Proposition 82.** With the indicated analytic component estimates,
$$
 \sum_{a\in\mathcal A}\sup_{I\subset[N/3,2N/3]}
     \left| \sum_{\substack{p+aq=N,\ p\in I\\p,q\ {\rm prime}}}
                 (\log p)(\log q)-\frac{|I|}{a}S_a(N)\right|
                         \ll NL^{-.01}                               \tag{1}
$$
for sufficiently large even integers $N$ in each of the following cases.

1. All targets under a fixed zero-free half-plane $\Re s>\beta_0$, $\beta_0<1$, for Dirichlet $L$-functions.
2. Without a zero hypothesis if $\operatorname{rad}(N)\le(\log N)^H$ for any fixed $H$.
3. Without a zero hypothesis for $N\in[X_0,2X_0]$ outside the multiples of at most $(\log X_0)^{594000006}$ integers all larger than $(\log X_0)^W$, where $W>0$ is any fixed number. The list can depend on $W$ and $X_0$.

These alternatives use K, Lemmas 10.9, 11.7, or 16.5 and 16.7, respectively, without independently proving their estimates on zeros and short character sums. In each case, except for a set of $a$ of reciprocal mass $O(L^{-.005})$ and of vanishing counting proportion, for **the same $a$ at once** on all intervals in (1) of length $\ge NL^{-.002}$, the relative error is $O(L^{-.003})$. Indeed $S_a(N)\gg1$, so take the absolute threshold $NL^{-.005}/a$ in (1). Each band has $\gg L^{v_i}/\log L$ primes, whereas at most $O(L^{499.21-.005})$ multipliers are exceptional. The multipliers here still have seven prime divisors.

## 1. The choice of ranges and characters

Use (2) of Proposition 81, but in K, (8.1) use
$$
              U_0=N^{.011},\qquad V_0=N^{.488}.
$$
In the Type II dyads we have $M_1\ge N^{.010}$, $M_2\ge N^{.487}$ and $N/12\le X=M_1M_2\le N$. These are fixed exponents. For Type I the product of cutoffs is at most $N^{.499}$, and the Bonferroni divisors are $N^{o(1)}$. Hence K, Proposition 8.3 applies as in its Lemma 16.9: with $a\le L^{500}$ the moduli after truncation are $\le(N/a)^{.4995}$ for large $N$, inside maximal Bombieri–Vinogradov. The divisors made out of small primes and the rough part are recoverable from their product. In the remaining Dirichlet series estimates take the lower summation endpoint $U_0^{1/2}$ in K, Lemma 8.4, which still gives arbitrary log savings as $\zeta<1$.

Let $D_1=N\kappa$, $1\le\kappa\le L^{A_0}$ with $A_0=3.05$. Use the first coefficient $\alpha_m$ from the Perron step of K, Corollary 10.11. We need
$$
    \max_{\chi\bmod D_1,\ |u|\le L^{20}}
        \left|\frac1{M_1}\sum_{m\sim M_1}\alpha_m\chi(m)(m/M_1)^{iu}\right|
                          \le L^{-20}.                               \tag{2}
$$
The initial twists in $\alpha$ are at most $L^{2E+4C+34}<L^{45}$, and it is a twisted rough Möbius coefficient restricted to an interval and to units at $N$. The second coefficient has modulus at most $L^C$ and is also rough and supported on units at $N$. Since all primes through $L^{A_0}$ have been excluded, both sequences and all marks are supported on units at $D_1$.

Condition (2) is precisely the cancellation required from K, with the harmless constant phase from normalization. K, Lemmas 10.9 and 11.7 give it in the first two cases. In the third case take
$$
       \delta=.010,\quad A_1=20,\quad G_0=45,\quad \Upsilon=W+5
$$
in K, Definition 16.4. The constant $D=12(A_1+5)/\delta^2=3000000$ gives the list size by Lemma 16.5 since $198D+A_0+2<594000006$. The lower bound there is $(\log X_0)^\Upsilon/(\log X_0+1)^{A_0}>(\log X_0)^W$. Lemma 16.7 gives (2) outside the multiples. No estimate on a nonprincipal character sum over primes in an individual marking band is used.

## 2. Three norm bounds

For one multiplier scale $Y$ meeting $\mathcal A$, put
$$
 B_g(\chi)=V^{-1}\sum_{a\in\mathcal A\cap[Y,4Y]}g(a)\chi(a)/a,\qquad
                  |g|\le 4 .
$$
First, uniformly for any such $g$,
$$
        |\mathcal T|:=\#\{\chi\bmod D_1: |B_g(\chi)|>L^{-10.2}\}
                                  \le N^{.0552}.                     \tag{3}
$$
For $n=\lfloor L/\log(4Y)\rfloor$, the $n$-fold products are at most $N$. Orthogonality and at most $(n!)^7$ assignments to the $n$ factors, by the disjoint bands, give as in K, Lemma 11.8
$$
   \sum_\chi |B_g(\chi)|^{2n}\le
                   \phi(D_1)(n!)^7(16/(VY))^n .
$$
Use $N<(4Y)^{n+1}$ and $n\le L/(498\log L)$ by the **product** lower bound. All fixed constants to the power $n$ cost $N^{o(1)}$. The exponent in (3) need only exceed $(7+20.4)/498<.0551$.

Second, on every set $\mathcal T$ of that size, for any coefficients $b_j$,
$$
 \sum_{\chi\in\mathcal T}\left|\sum_{j\sim M_2} b_j\chi(j)\right|^2
                              \ll M_2\sum_j|b_j|^2 .                  \tag{4}
$$
Indeed, the off-diagonal character Gram entries are at most $M_2^{1/2}N^{3/16+o(1)}$ by the $r=2$ Burgess estimate for arbitrary conductors as in K, Lemma 16.1, using the imprimitive extension there. Thus the off-diagonal row sum divided by $M_2$ is at most $N^{.0552+.1875-.487/2+o(1)}=o(1)$. The diagonal is $O(M_2)$. Duality proves (4).

Third, let $M(\chi),B'(\chi)$ be the transforms of the two coefficient sequences divided by their respective dyad lengths, each permitting a twist by a purely imaginary power of the normalized variable. For each twist,
$$
          \sum_{\chi\bmod D_1}|M(\chi) B'(\chi)|^2
                       \ll\frac{\phi(D_1)}X L^{4C+3(1-\zeta)} .      \tag{5}
$$
In the convolution the product $u$ is at most $4X\le4N$, giving at most four representatives per class. A coefficient before normalization is bounded by $L^{2C}\tau(u) R_z(u)$. Now $\tau(u)^2\le\tau_4(u)$ by the inequality on prime powers. Count one factor trivially, and use
$$
                \sum_{m\le4N}R_z(m)/m
                 \le\prod_{z<p\le4N}(1-1/p)^{-1}\ll L^{1-\zeta}
$$
on each of the other three. This proves (5). The roughness in this fourth divisor moment is relevant to the exponents.

Combining (2) and (4) on $\mathcal T$ with (3) and (5) off it gives, for twists in (2),
$$
  \sum_{\chi\bmod D_1}|B_g(\chi)M(\chi)B'(\chi)|^2
  \ll L^{-40+2C}+\frac{\phi(D_1)}X L^{-20.4+4C+3(1-\zeta)} .           \tag{6}
$$
For unrestricted twists use $|B_g|\le4$ and (5).

## 3. A single operator for each arithmetic phase

In K, (4.1), set $x=bmn,\ y=ars$ and take an arc centered at $j/\kappa$. After absorbing the phases in the individual multipliers $a,b$ into the bounded functions $g$, the arithmetic factor is
$$
         H(x,y)=1_{x\equiv y\bmod N} e_{D_1}(j(x-y)).
$$
Here $e_d(w)=\exp(2\pi i w/d)$. This expression is well defined on the units modulo $D_1$. On the Hilbert space with normalized counting measure on those units the integral operator with kernel $H$ has norm **exactly $1/\phi(N)$**. Indeed first remove the two unit-modulus factors by a unitary conjugation. Reduction from the units modulo $D_1$ onto the units modulo $N$ has fibers of equal size. The remaining operator is the orthogonal projection onto functions constant in each fiber divided by $\phi(N)$. Its coefficient matrix in the orthonormal character basis therefore has the same norm. In particular we can bound the two sums indexed by characters directly by their Euclidean norms, without also paying for a number of character families depending on $\kappa$.

For the real phase write the displacement from the arc center as $\lambda/Y$, $|\lambda|\le2L^{A_0}$. Use the smooth function in K, Proposition 10.3(i), Step 3 on the two log coordinates of $(x/(YX),y/(YX))$, including $\psi_1$ for the extension to both signs. Its support has bounded area and all derivatives of order $i$ are $O_i((1+|\lambda|)^i)$, as $X/N\le1$. Its Fourier transform has $L^1$ norm $O(1+|\lambda|)$ by Plancherel and Cauchy with weight $1+|\boldsymbol\tau|^2/(1+|\lambda|)^2$ in two dimensions. Outside the square $\max|\tau_i|\le L^{20}/2$ its $L^1$ norm is $O(L^{-100})$ by the same argument with sufficiently many derivatives. After separation the multiplier factors, including any restriction to a subset of $\mathcal A$, have the form of $B_g$, and the other two factors are precisely those of (5). This is the normalization in K, Section 4, Step 4, with the phases involving the individual multipliers left in $g$.

There are $O(L^{2A_0})$ arc centers, and the integration measure is $d\lambda/Y$. Thus (6), once for each side in Cauchy, bounds the major contribution divided by $XY$ by
$$
 \ll \frac{X}{\phi(N)} L^{4A_0}
       \left(L^{-40+2C}
               +\frac{\phi(D_1)}X L^{-20.4+4C+3(1-\zeta)}\right)
                           +O(L^{-90}),                              \tag{7}
$$
where the ratio involving $D_1$ may be maximized over the arcs. To see the scale before division, the two normalized triples restore $(YX)^2$, the integration contributes $Y^{-1}$, and the operator gives $\phi(N)^{-1}$. For the tails use (5). Since $\phi(N\kappa)/\phi(N)\le\kappa$ and $X/\phi(N)\ll\log L$, the second term inside the estimate has final exponent
$$
       5A_0-20.4+4C+3(1-\zeta)=-5.143<-5.02 .
$$
This proves the major half of (13) in Proposition 81 for an arbitrary subset of the multipliers.

## 4. Recovering individual intervals

The minor bound of Proposition 81 is uniform under restriction to any subset. In its proof the two endpoint multipliers of an edge acquire indicators of that subset as in K, Proposition 10.10. For linked moves all absolute row and column counts, including the Gram count, only decrease. The unlinked block at fixed shared part in K, (A.10), is compressed by diagonal projections, so its norm does not increase either. The boundary tests do not gain any real-variable discontinuities. These observations concern the individual estimates in the proof, without inferring monotonicity of a signed moment.

We can now use the argument of K, Corollary 10.11. The bilinear estimate after Cauchy works with arbitrary bounded multiplier weights by integrating indicators of level sets of the positive and negative real and imaginary parts. For arbitrary intervals $I_a$ choose half-integer cuts $u_1(a),u_2(a)$ recognizing their integer points. Apply Perron to the two endpoints separately with $s=1/L+it$, $|t|\le L^{2E+4C+34}$. This inserts weights $(u_j(a)/N)^s$ of modulus at most one, allowing an empty interval by zero weights. The near-cut count in that corollary is unchanged, since $\sum_a 1/a=V$ is bounded and $|\mathcal A|\le L^{500}$. The twists satisfy (2). The scale, dyad and endpoint losses are the ones in Proposition 81, part 6. Type I was uniform in the endpoints for each $a$. We therefore get an error $O(N L^{-.01})$ for any such collection of intervals, permitting empty intervals. For each $a$ approximate the supremum by choosing one interval. Split into positive and negative errors and apply the last bound to each collection separately. This proves (1). $\square$

The method improves the treatment of the major arcs when both coefficients are rough. It does not improve the critical exponent $7\iota/2$ in the full-exchange estimate on the other arcs. The seven factors of $a$ are still present in every counted complement.
