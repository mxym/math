# GCD with an automatic prefix polynomial, in product-of-powers form

2026-12-01. Research note with author proof and finite arithmetic checks.

## 1. Statement and encoding

Fix a prime $p$. Let $k=\mathbb F_{p^f}$ be a finite field presented by a monic irreducible degree-$f$ polynomial over $\mathbb F_p$. A deterministic output automaton with $m$ states and the full base-$p$ digit alphabet, reading most significant digit first, is given by its transition table and an output in $k$ for each state. It defines $a:\mathbb N_0\to k$, and put $P_N(x)=\sum_{0\le i<N} a(i)x^i$. The automaton may be normalized to ignore leading zeros, with one additional start state and the appropriate output for 0.

For a nonzero monic dense polynomial $g\in k[x]$, and nonnegative binary $N,M$, there is a deterministic bit-polynomial computation of the monic $\gcd(P_N,g^M)$ as a product of powers of explicitly written pairwise coprime squarefree polynomials of total degree at most $\deg g$, with the powers in binary. The time is polynomial in the stated explicit input lengths. In this statement the dependence on $N$ and $M$ is through their binary input lengths. The computation does not scan $N$ coefficients, expand the gcd densely, or need the irreducible factors of $g$. The field extension degree $f$ is allowed to vary. The proof uses the full digit alphabet and makes no complexity claim for a succinct alphabet with variable characteristic.

For fixed $p,k,a,g$, with $g$ nonconstant, the two-digit-track set $\{(N,e):P_N\ne 0,\ e=\max\{j:g^j\mid P_N\}\}$ is base-$p$ recognizable (arbitrary common leading zero padding). The flag $P_N=0$ is recognizable on the single input track. Thus the valuation, when finite, is a $p$-synchronized numerical function on its domain; it genuinely only takes the binary integer $N$ as input in this fixed-data formulation.

## 2. A uniform digit linearization

First let $h\mid g$ be monic, nonconstant and $h(0)\ne0$. Put $B=k[x]/(h)$, $\alpha=x\bmod h$; $\alpha$ is a unit. For each $s$ set
$
 C_{N,s}=\sum_{i<N}a(i)\binom{i}{s}\alpha^i\in B.
$
Hasse's identity gives $C_{N,s}=\alpha^s D^{[s]}P_N(\alpha)$. No derivative factorials are divided in $k$.

Use equally long base-$p$ strings for $N,s,i$, of length $\ell$ with $N<p^\ell$. For $s\ge p^\ell$ the coefficient is zero, as already for $s\ge N$. The state vector has a coordinate in $B$ for each DFAO state and comparator value (equal-to-$N$-prefix or less-than-$N$-prefix). Larger branches are discarded at once. Initialize the start/equal coordinate to 1, and all others to 0. For a column with digits $u$ of $N$ and $v$ of $s$, let each hidden digit $b\in\{0,\ldots,p-1\}$ of $i$ make the comparator and automaton transition, and send
$
 \binom b v\,\alpha^b\, z^p
$
from the old coordinate $z$ along the corresponding permitted edge, adding contributions. At the end retain only the less coordinates, weighted by the output $a$ of each state.

Inductively an admissible input prefix with numerical value $i_0$ has contributed $\alpha^{i_0}$ times the product of its processed digit binomial coefficients; state aggregation is exact because Frobenius is additive and fixes $\mathbb F_p$. The next numerical prefix is $p\,i_0+b$. Finally the binomial factors multiply to $\binom{i}{s}$ in characteristic $p$ by Lucas, and the strict comparator removes $i=N$. This proves the update, including when many paths sum to zero. The Frobenius map is linear over $\mathbb F_p$ also when $B$ is a product or nonreduced, and no inverse Frobenius or factorization of $h$ is needed.

In $\mathbb F_p$-coordinates this is a fixed vector space $V$ of dimension $D=2m f\deg h$, with transition maps $T_{u,v}:V\to V$ for $0\le u,v<p$, initial vector $w_0$, and output linear map $L:V\to B$. All maps may be written explicitly by modular polynomial operations of bounded degree. In particular their construction is polynomial in the explicit input dimensions.

## 3. Exact first nonzero index without enumerating its predecessors

Fix $N$'s digits $u_1,\ldots,u_\ell$. Let $W_\ell\subseteq V^*$ be the span of the coordinate linear forms of $L$, and define backwards
$
 W_{j-1}=\sum_{v=0}^{p-1} W_j\circ T_{u_j,v}\qquad (j=\ell,\ldots,1).
$
Compute each sum by ordinary Gaussian elimination over $\mathbb F_p$. The generators define precisely the span of all output-coordinate forms after all choices of unread suffix digits, by backwards induction. Consequently an updated state permits a suffix with nonzero output if and only if at least one element of the corresponding suffix-space basis has nonzero evaluation on that state. A nonzero evaluation by a basis form is sufficient: if every actual output coordinate of every suffix were zero, their entire span would vanish as well.

If the starting state is annihilated by $W_0$, all coefficients in the range are zero. Otherwise choose, digit by digit, the smallest $v$ allowed by this suffix test. This returns the least integer $s$ with $C_{N,s}\ne0$ and gives its actual residue $C_{N,s}$ by the forward state. For fixed length numerical and lexicographic orders coincide. The method is deterministic with $\ell$ stages of linear algebra and dimension at most $D$; its count of arithmetic operations is polynomial in $\ell,p,D$ and $\log p$ bits suffice per base-field element. If $P_N\ne 0$, its actual top Hasse index has nonzero constant derivative, so $C_{N,s}\ne0$ there because $\alpha$ is a unit and $h$ is nonconstant. Thus no index is found precisely for $P_N=0$.

## 4. Grouping irreducibles by exact multiplicity, without their factorization

Now suppose $h$ is squarefree and has nonzero constant term. If $P_N\ne0$, its Hasse expansion at each root $\beta$ of $h$ starts at exactly the root multiplicity in $P_N$. For an irreducible factor $f_0\mid h$ over the finite field $k$, all its roots are distinct and have the same multiplicity. Such a factor divides a representative of $C_{N,s}$ exactly when the $s$-th Hasse derivative vanishes at these roots (the unit $\beta^s$ is immaterial). Therefore $\nu_h(P_N)$ is the first nonzero index $s$, and
$
 h_> = \gcd(h,C_{N,s}),\qquad h_= = h/h_>
$
are respectively the products of irreducible factors of multiplicity strictly higher than $s$, and of multiplicity exactly $s$. The representative of $C_{N,s}$ means the unique polynomial of degree less than $\deg h$. Assign $s$ to the nonconstant $h_=$, then repeat only on $h_>$. Its degree strictly decreases, making at most $\deg h$ calls even when the returned indices are exponentially large. The formal mention of irreducibles proves the grouping identity; none need be computed individually.

For general $g$, use its squarefree decomposition $\prod_j h_j^j$ over the perfect field $k$. This is the standard gcd-and-derivative decomposition, with extraction of coefficientwise $p$-th roots when the derivative vanishes (in $k$, inverse Frobenius). Both $j$ and the degree budget are at most $\deg g$. Remove a factor $x$ from its squarefree component if present. The multiplicity at $0$ is the first $i<N$ with $a(i)\ne0$; take the product of the original automaton with the two-state prefix comparator, and perform the finite-state backwards existence test and the same least-digit selection. This test also handles $P_N=0$ before doing any grouping. For a returned component within $h_j$ whose multiplicity in $P_N$ is $s$, the desired power is $\min(s,jM)$. The components from all calls remain pairwise coprime. $P_N=0$, $M=0$, $g=1$, and $N=0$ also follow directly. The repeated-factor correction is essential: in characteristic 2, $P=(x+1)^2=h$ has $\nu_h(P)=1$ but its first nonvanishing Hasse coefficient modulo $h$ is at order 2. The unit check is also essential for the scaled coefficients: $h=x$, $P=x$ makes every scaled coefficient zero modulo $h$.

For the synchronized claim, for fixed squarefree $h$ with nonzero constant term, the digit computation in §2 has a finite set of states, so $C_{N,s}\ne0$ is a recognizable relation. The least $s$ is recognizable by removing pairs with an earlier accepted $t<s$, using the product with a three-way comparator, projection, and complement. Allow enough common zero padding for all three tracks, harmless since witnesses satisfy $t<s<N$. The $x$-valuation comes from the same comparator applied to the original output automaton. For general fixed $g$ and nonzero $P_N$, $e=\min_j\lfloor \nu_{h_j}(P_N)/j\rfloor$, putting the $x$-component into this minimum at its original exponent. Multiplication by fixed $j$, addition, constants, order, and the resulting division with bounded remainder produce synchronized relations by ordinary digit carries (with string reversal if convenient). Taking the minimum of finitely many relations preserves recognizability. The zero flag is the absence of $i<N$ with nonzero output.

The finite index need not be small. For the binary Thue–Morse output $a(i)=s_2(i)\bmod 2$, $N=2^r$, and $h=x+1$, write in $\mathbb F_2[x]$
$
 P_{2^r}(x)=\sum_{j=0}^{r-1}x^{2^j}\prod_{0\le t<r,\ t\ne j}(1+x^{2^t})
 =\sum_{j=0}^{r-1}x^{2^j}(x+1)^{2^r-1-2^j}.
$
For $r\ge1$ the minimum exponent is unique at $j=r-1$, giving $2^{r-1}-1$. This supplies a regime not covered by computing a short initial Taylor jet and sequentially extending it.

## 5. Prior machinery and independent finite checks

The digit product for binomial coefficients is Lucas's theorem. A direct nearby standard result is [Allouche–von Haeseler–Peitgen–Skordev, Linear cellular automata, finite automata and Pascal's triangle](https://webusers.imj-prg.fr/~jean-paul.allouche/ahps96.pdf), which establishes multidimensional automaticity of the Pascal array (also considering residues modulo prime powers); no more general Pascal statement is claimed here. The suffix-space proof uses the finite-horizon, prescribed-track version of linear-span zeroness testing for weighted automata, in the tradition of Schützenberger and [Tzeng's equivalence work](https://doi.org/10.1137/0221017). The fixed-data terminology is from [Carpi–Maggi, On synchronized sequences and their separators](https://www.numdam.org/item/ITA_2001__35_6_513_0/). The combination here gives the explicit gcd output, avoiding exponential state-set construction when $h$ varies. The prior checks did not identify a source for that combined theorem; this is not a priority assertion.

In one finite arithmetic check for $p=2,3,5,7$ with random small DFAOs and monic moduli with nonzero constant term, all 13,902 scaled coefficient residues agreed with direct binomial sums reduced modulo the polynomial. For the 395 squarefree cases including 27 zero words, the first nonzero index (or no-index flag) agreed with successive exact divisibility. A second check independently built the digit matrices from basis coordinates, doing actual backwards row-space elimination, least-digit traversal, and gcd splitting against known small products over $p=2,3,5$: 220 examples, 337 calls, 101 examples with at least two distinct local multiplicities, and 37 zero words. The checks concern finite arithmetic only; the proofs above handle arbitrary lengths.
