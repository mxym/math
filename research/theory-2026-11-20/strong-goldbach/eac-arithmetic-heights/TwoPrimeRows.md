# Two genuine prime entries in a product of three rows

Use $N,L,I,G,S,\mathcal R$ and the Liouville sign $\lambda$ from [Proposition 103](RoughCharacterGap.md). Fix sufficiently small $\eta>0$ and write
$$
      \mathcal P=\{p\in\mathcal R:p\text{ prime}\},\qquad
      \mathcal R_\sigma=\{n\in\mathcal R:\lambda(n)=\sigma\}.
$$

**Proposition 104.** With the real-zero gap used in Proposition 103, for all sufficiently large even $N$, every $u\in G$ and either sign $\sigma$,
$$
 \#\{(p,q,n)\in\mathcal P^2\times\mathcal R_\sigma:
                        pqn\equiv u\bmod N\}
                     \gg \frac{|\mathcal P|^2|\mathcal R|}{\phi(N)}.   \tag{1}
$$
The constant can be absolute for all sufficiently small fixed $\eta$. The three rows can be required to be distinct up to reflection. One can insist that both $n,N-n$ be composite. There is no claim that $p+q=N$. The prime entries are in **different** decompositions $p+(N-p)$ and $q+(N-q)$.

We use multiplicative transference as in [Matomäki and Teräväinen, Products of primes in arithmetic progressions](https://arxiv.org/abs/2301.07679). The additional conditions here include the rough reflected entries, a central interval throughout, and the prescribed parity of a rough third variable. For the latter we need a version of the parity argument inside every coset of a bounded-index subgroup.

## 1. Two distribution inputs for bounded-order characters

Fix a constant $B\ge2$. If $H\le G$ has index $\le B$, set $K=G/H$, and let
$$
      \pi(d)=(dH,\chi_3(d))\in J_0\subseteq K\times\{1,-1\},
               \qquad (d,3N)=1 ,
$$
where $J_0$ is the image of the unit group modulo $3N$, and $\chi_3$ is the nonprincipal character modulo 3. All characters on $K$ or $J_0$ pull back to characters of bounded order modulo $3N$.

We will use [the Burgess estimate, (1) in Heath-Brown's account](https://arxiv.org/pdf/1203.5219#page=1). For any nonprincipal character of order $\le 2B$ on these groups, an interval of length $X$ has character sum
$$
                      \ll_{B,\epsilon} X^{9/10} N^{11/400+\epsilon}. \tag{2}
$$
Indeed the primitive conductor is cube-free except for a bounded part. At odd primes $p$, a primitive component of exponent $v\ge2$ has order divisible by $p^{v-1}$ by the cyclic group of principal units. At 2 the analogous divisor is $2^{v-2}$ for $v\ge3$. Thus all prime powers of exponent at least three in the conductor have bounded product. Split into classes modulo this bounded factor and apply Burgess with parameter 10 on the cube-free part. If that part is 1 use periodicity of the bounded nonprincipal character instead. Removing further prime factors of the ambient modulus by inclusion-exclusion costs $N^{o(1)}$. The same bound holds for sums along arithmetic progressions with step coprime to the modulus, measured in the number of terms.

First, the split-prime conclusion (3) of Proposition 103 holds with $.32$ in place of $.8$ and some possibly smaller absolute $a>0$:
$$
        \sum_{\substack{N^a<p\le N^{.32}\\\psi(p)=1}}\frac{\log p}{p}
                          \gg L\qquad(\psi\text{ real modulo }3N).    \tag{3}
$$
Repeat that proof with $N^{.30}\le X\le N^{.32}$ and $D=N^{.29}$. For intervals of length at least $D$, (2) gives an error $O(X' N^{-.001})$ at length $X'$. In the hyperbola decomposition each long prefix has length at least $D$, and partial summation or dyadic summation controls the Dirichlet series tail beyond $D$. The total error is $O(D+X L N^{-.001})$. This proves (3).

Second, (2) allows a prescribed class in a group $J_0$ or $K$ inside a sieve on an interval of length $\gg N^{.30}$ at level $N^{.005}$. In the applications below the unsifted variable is required to be a unit modulo $3N$. Sieve terms assigning it to zero modulo a prime of $3N$ vanish, and all other sieve moduli can be taken coprime to $3N$. For a nonprincipal character the remaining progressions have length $\gg N^{.295}$. The estimate (2) saves a fixed power on these. The total after summing absolute sieve coefficients is still power-saving relative to the unsifted interval length, since the reciprocal sum of moduli with multiplicity at most $3^{\omega(d)}$ is $L^{O(1)}$. We specify below how the principal count is evaluated in each use.

## 2. Both signs in every coset of bounded index

For every fixed $B$ there is $c_B>0$ such that for all sufficiently small fixed $\eta$, all sufficiently large even $N$, and every specified $g\in K$,
$$
                     |\{n\in\mathcal R_\sigma:nH=g\}|
                                        \ge c_B|\mathcal R| .         \tag{4}
$$
Suppose on the contrary that one sign in the coset has size $o(SN/(\eta^2 L^2))$ along a sequence as in Proposition 103, Section 2. We can again ignore squares at this scale. Choose $0<\beta<\min(.00001,a/1000)$ and take $\eta$ sufficiently small depending on $B,\beta$. Use the windows of that section, now with indices
$$
          .30 J\le i\le .69 J,\qquad
          J=L/\log b,\qquad b=1.01,\qquad D_i=b^i .
$$
Thus $\mathcal B_i=(D_i,bD_i]$ and $\mathcal D_i$ comprises the units in $(D_i,b^3D_i]$ without prime factors $\le N^\beta$.

In **every** class $x\in J_0$, the number of elements of $\mathcal D_i$ in $\mathcal B_i$ is $\gg_B D_i/L$, with constants also allowed to depend on the fixed $\beta$. The same holds on the overlap of consecutive windows. Use the fundamental lemma at level $N^{.005}$ on primes through $N^\beta$ and insert the class by character orthogonality. The principal count is the ordinary rough count divided by $|J_0|$, up to the negligible exclusions of primes of $3N$ beyond the cutoff. Indeed the principal-character restriction simply requires a unit, and the small primes of $3N$ are already sifted. The nonprincipal estimates follow from Section 1.

For $d,d'\in\mathcal D_i$ of the same class $x$, carry out the common-$l$ comparison of Proposition 103 with the additional requirement $lH=g(dH)^{-1}$. The lower bound (7) there holds with a further absolute factor $\gg 1/B$. The unsifted length is $\gg N^{.31}$. The roots at primes of $N$ are all zero. To impose the class use characters on $K$ modulo $N$, so only moduli sharing primes with $N$ need to be dropped in the nonprincipal terms. In particular when $3\nmid N$ the condition at 3 remains in the sieve and is admissible since $d\equiv d'\bmod3$. Use (2) at level $N^{.005}$, with the ordinary three-form count for the principal part. More explicitly, sandwich the count in the specified class by the upper and lower sieve sums with its indicator inserted. For the principal character the sums on units have the same main product as in Proposition 103, up to the fundamental-lemma relative error. This follows either by sieving outside $N$ with unit density $\phi(N)/N$ and a rounding loss $\tau(N)$ per class, or directly by inclusion-exclusion at primes of $N$. Use of modulus $N$ instead of $3N$ in (2) is immediate.

The upper count (8) there needs no class restriction. Thus for each index $i$ there are signs $s_i(x)$ on $J_0$ such that
$$
  \sum_i \frac{L}{D_i}
          \#\{d\in\mathcal D_i:\lambda(d)\ne s_i(\pi(d))\}=o(L).     \tag{5}
$$
Indeed the exceptional products counted in the analogue of (9) there are in the single prescribed coset. Two multipliers in the same class with opposite signs force an exception for every allowed $l$. The $\beta$-rough condition again bounds the number of divisors used from any one exceptional product independently of $\eta$. The class lower bounds and the overlaps show that $s_{i+1}=s_i$ as functions, except at $o(L)$ indices.

## 3. Determining the sign pattern by multiplication

For all but $o(L^2)$ admissible pairs of indices $i,j$ with $i,j,i+j$ in the stated window, one has simultaneously for all $x,y\in J_0$
$$
                 s_{i+j}(xy)=s_i(x)s_j(y).                         \tag{6}
$$
To prove this, discard $o(L)$ input bins so the class lower bounds in Section 2 still hold on entries with the predicted sign. Multiply two entries of the required classes in the respective short bins. There are $\gg D_{i+j}/L^2$ ordered choices. Their products lie in $\mathcal D_{i+j}$. All products for a failing pair are exceptions in (5), and each has at most $2^{1/\beta}$ factorizations of this kind, including the choices of the input bins. Summing at each fixed output index and using (5) proves (6).

In particular we can choose $i_0$ in $[.30J,.31J]$ and $j_0$ in the same interval for which (6) holds. The function
$$
                  \theta(x)=s_{i_0}(x)/s_{i_0}(1)
$$
is a homomorphism to $\{1,-1\}$. This follows by taking $x=1$ or $y=1$ in (6) and comparing with the general pair. We choose $i_0$ also satisfying the typical-row condition in the next paragraph.

Let $j$ range through $[aJ/16,.33J]$ and let $p$ be a unit prime in $\mathcal B_j$. For all but $o(L)$ choices of the base index $i$ in $[.30J,.69J]$ in the averaged sense below, we have the translation rule
$$
             s_{i+j}(x\pi(p))=-s_i(x)\qquad(x\in J_0).              \tag{7}
$$
More precisely, for base indices with $i+j$ still admissible, if $E_{ij}$ counts primes failing the displayed rule for any $x$, then
$$
                        \sum_{i,j}(L/D_j)E_{ij}=o(L^2).
$$
For a good base bin as in the proof of (6), every such prime supplies $\gg D_i/L$ deviations at output $i+j$ by multiplication. The marked prime can be chosen in at most $1/\beta$ ways in a given product, since $a/16>\beta$, and the two short bins are determined. The bound follows by summing (5), just as for (6). Bad base bins cost $o(L^2)$ by the prime number theorem. In choosing $i_0$ above require that the sum of the failures in its row, weighted by $L/D_j$, be $o(L)$. Such a choice with a suitable $j_0$ exists by averaging.

For all but $o(L)$ indices $j$ there is a prime in $\mathcal B_j$ obeying (7) at $i_0$. Since $s_{i_0}$ is a sign times $\theta$, (7) implies that $s_{i_0+j}$ also is. Hence a sign $\rho_j$ can be chosen with
$$
 \lambda(p)\theta(\pi(p))=\rho_j
         \quad\text{for primes in }\mathcal B_j
       \text{ outside exceptions of total }(\log p)/p\text{ weight }o(L)
                                                                    \tag{8}
$$
over all these $j$ together, ignoring primes dividing $3N$. Set arbitrary signs at the omitted indices. In fact if $u_i=s_i(1)$, then $\rho_j=u_{i_0+j}u_{i_0}$ at all the good indices. Thus $\rho_{j+1}=\rho_j$ outside $o(L)$ indices.

The relation
$$
                         \rho_{j+k}=\rho_j\rho_k                      \tag{9}
$$
holds outside $o(L^2)$ pairs for which $j,k,j+k$ are all in $[aJ/16,.33J]$. Indeed $s_{i_0+j}$ and $s_{i_0+j+k}$ are both signs times $\theta$ outside the stated number of exceptions. Apply (7) at $i=i_0+j$ with a prime in $\mathcal B_k$ that also obeys (8). Except for $o(L^2)$ pairs such a prime exists by the two total exceptional bounds and the lower prime counts. This gives $u_{i_0+j+k}=\rho_k u_{i_0+j}$, as required.

Apply the three identities with indices $(h,u),(h-u,u),(h-u,h+u)$ from [Proposition 103, Section 3](RoughCharacterGap.md) to (9), for $2h\in[aJ,.32J]$, $u\in[aJ/10,aJ/8]$. Each index and output lies in the allowed range. This gives $\rho_{2h}=1$ apart from $o(L)$ indices, and the overlap rule supplies the odd ones. By (8) the real character $\theta\circ\pi$ modulo $3N$ is $-1$ on all primes in the range of (3) outside logarithmic weight $o(L)$ and the divisors of $3N$. This contradiction proves (4).

## 4. A prime entry with rough reflection

As in Proposition 103, normalize functions and convolution by the uniform probability on $G$. Set
$$
       P=\frac{|G|}{|\mathcal P|}\mathbf1_{\mathcal P},\qquad
       F_\sigma=\frac{|G|}{|\mathcal R|}\mathbf1_{\mathcal R_\sigma}.
$$
For $F_\sigma$ we already have the majorant (12) of that note with mean $1+o_*(1)$, and its own mean is $1/2+o_*(1)$ by (13). Here $o_*(1)$ means a quantity whose absolute upper limit as $N$ grows tends to zero as $\eta\downarrow0$.

We claim that
$$
 \begin{aligned}
 |\mathcal P|&=(1+o_*(1))\,\frac{|I|S e^{-\gamma_E}}{\eta L^2},\\
 0\le P&\le\nu_P,\qquad
       \widehat\nu_P(1)\le 40/11+o_*(1),\qquad
           \max_{\chi\ne1}|\widehat\nu_P(\chi)|\le N^{-.02}.         \tag{10}
 \end{aligned}
$$
For the first assertion sieve $N-p$ on the primes in $I$ at level $N^{.2}$. The factors are $1-1/(l-1)$ at primes $l\le N^\eta$ missing $N$. Their product is $(1+o_\eta(1)) S e^{-\gamma_E}/(\eta L)$ by Mertens. Use prime Bombieri–Vinogradov for the progression errors and the fundamental lemma as in (5) of Proposition 103. Prime divisors of $N$, and squares of primes above $N^\eta$ in the complement, cost $O(N^{1-\eta}L)$, sufficient for fixed $\eta$.

For the majorant use the ordinary integer variable $n\in I$. First apply the nonnegative large-prime Rosser sum of [Proposition 73, Section 1](DoubleLinear.md) with $d=.55$ on $n$, for list primes between $z=N^\eta$ and $N^{d/3}$ missing $N$. Multiply this by the nonnegative upper fundamental-lemma sum through $z$ on $n(N-n)$ with level $N^{.01}$. This product majorizes the desired indicator, since $n$ is a central prime on that support. Restrict it to units and multiply by $|G|/|\mathcal P|$.

The unrestricted sum of the majorant before normalization is at most
$$
     |I|\,(1+o_*(1)) S V_z^2
                      \sum_r\lambda_r/r+O(N^{.56+o(1)}),
      \qquad V_z=\prod_{l\le z,\ l\ {\rm prime}}(1-1/l),
$$
where $\lambda_r$ are the signed large-list coefficients. Indeed the small and large primes are disjoint, so CRT gives a product of the two model sums. The small sum has relative error $o_*(1)$ and the large sum is nonnegative. Each progression has rounding error at most one. The linear sieve at ratio 3 gives $L V_z\sum_r\lambda_r/r\le2/d+o_\eta(1)$ by (2) of Proposition 73, which uses only the list model for this bound. Deleting nonunits reduces the mass. This proves the mean bound in (10).

For a nonprincipal character, terms with a modulus sharing a prime with $N$ again vanish. The remaining progressions have modulus $m\le N^{.56}$ and character sums
$$
       \ll_\epsilon (N/m)^{1/2}N^{3/16+\epsilon}
$$
by Burgess with parameter 2 for arbitrary moduli. There are at most divisor multiplicities of classes. Summing gives $N^{1/2+.28+3/16+o(1)}=N^{.9675+o(1)}$, which proves (10) after normalization.

## 5. Transferring the product count

Take $B=100$ in (4). We detail the transfer to functions of bounded height. Each of $f=P,F_\sigma$ is nonnegative with mean at most 1, squared norm $\ll_\eta L^2$, and a majorant $\nu_f$ of mean at most 4 with all nonprincipal coefficients $\le N^{-.02}$ in absolute value. For $\mathcal X=\{\chi:|\widehat f(\chi)|\ge N^{-.005}\}$, Parseval gives $|\mathcal X|\ll_\eta N^{.01}L^2$. By the argument for (15) of Proposition 103, now using Cauchy against $f$,
$$
             \sum_{\chi\in\mathcal X}|\widehat f(\chi)|^2\le 5
$$
for sufficiently large $N$. In particular $\sum_\chi|\widehat f(\chi)|^{5/2}\le6$, as the rest costs $O_\eta(N^{-.0025} L^2)$.

For a small fixed $\tau>0$ choose
$$
 E_f=\{x\in G:|\chi(x)-1|\le\tau\text{ for every }\chi
                              \text{ with }|\widehat f(\chi)|>\tau\}.
$$
There are at most $5/\tau^2$ such characters. Their argument vectors can be placed in $O_\tau(1)$ cells of coordinate diameter $\le\tau$ on the unit circles. Dividing a largest cell by any of its elements gives $|E_f|\gg_\tau |G|$. Let $b_f$ be its indicator normalized to mean one and $\widetilde b_f(x)=b_f(x^{-1})$. With $f'=f*b_f*\widetilde b_f$ we have
$$
 \begin{aligned}
     \widehat f'(1)&=\widehat f(1),\qquad
     \|\widehat f'-\widehat f\|_\infty\le2\tau,\qquad
     |\widehat f'|\le|\widehat f|,\\
          0&\le f'\le\widehat\nu_f(1)+o_{N\to\infty}(1).
 \end{aligned}
$$
The last bound follows by convolving $\nu_f$ with the same two functions. The nonprincipal error is $\le N^{-.02}\sum|\widehat b_f|^2\ll_\tau N^{-.02}$. By telescoping and the $5/2$ bounds,
$$
   \|P*P*F_\sigma-P'*P'*F'_\sigma\|_\infty\ll \tau^{1/2}.             \tag{11}
$$
Indeed from a difference factor take out its supremum to power $1/2$, then use Hölder with exponents $5,5/2,5/2$ on its remaining square root and the other two factors.

By inversion on the quotient, each coset of any subgroup of index $\le100$ retains mass at least $c_{100}-2\tau$ under $F'_\sigma$, measured relative to $G$. This follows since its indicator is a sum of at most the index many characters each with coefficient of absolute value the reciprocal index.

## 6. The possible subgroup obstruction

For $\eta$ sufficiently small, then $N$ large, the mean of $F'_\sigma$ is $\ge .499$, its supremum $\le1.001$, and the supremum of $P'$ is $\le3.65$. Take a fixed $0<\delta<\min(.001,c_{100}/10)$ and sets
$$
                     A=\{P'\ge\delta\},\qquad
                     C=\{F'_\sigma\ge\delta\}.
$$
For $\tau<c_{100}/10$, their densities are greater than $.27$ and $.49$ respectively with a fixed margin, by their means and supremum bounds. The set $C$ has density relative to $G$ bounded below in each coset of index $\le100$ by a constant depending only on $c_{100}$. Thus these properties, with bounds $.27,.49$ and nonempty intersections in the cosets, survive deletion of a sufficiently small fixed fraction of $G$ from each of two copies of $A$ and from $C$.

After any such deletions write the sets $A_1,A_2,C_0$. For each $u\in G$ there must be a solution of $a_1a_2c=u$ in these sets. Otherwise $A_1A_2$ misses $u C_0^{-1}$, so has density $\le .51$. By [Kneser's theorem](https://arxiv.org/abs/1303.3539), its stabilizer $H$ has density at least $.27+.27-.51=.03$ and hence index $\le100$. The nonempty product is a union of $H$-cosets, whereas $u C_0^{-1}$ meets them all, a contradiction.

The [arithmetic removal lemma for groups, Král', Serra and Vena](https://iti.mff.cuni.cz/series/2008/385.pdf) now gives $\gg |G|^2$ ordered solutions before deletion, since otherwise the above deletions would eliminate all solutions. Apply it with the last set translated by $u^{-1}$. Thus $(P'*P'*F'_\sigma)(u)$ has a fixed positive lower bound, using also the factor $\delta^3$. The bound is independent of $\tau$ subject to the condition above. Choose $\tau$ sufficiently small in (11). Undoing the normalizations proves (1).

The repeated or reflected coincidences cost $O(|G|)$ by fixing one entry, negligible by (5) of Proposition 103 and (10). To exclude prime entries in the third row use the deletion estimate in Section 5 of Proposition 103. Its relative loss $O(\eta)$ is smaller than $c_{100}/2$ for sufficiently small $\eta$. Repeat the transfer with this smaller third set and the same upper majorant. This proves the remaining claims.

The argument fixes the product of entries from the three rows. Even the special choice $u=1$ permits all three reflected entries to be composite, and does not impose any equality of the form $p+q=N$.
