# Separation of digit-grammar and field-power representations for Pell data

Mathematical note. The bounds below concern explicit digit-string representations, not the cost of factoring or of computing a Pell unit in another representation.

Let $D\ge2$ be a nonsquare integer and $T$ the length of the primitive period of the regular continued fraction of $\sqrt D$. Set $H=6+2\lceil\log_2 D\rceil$. Every finite segment W from the periodic part with length M≤T has M−H+1 distinct length-H substrings when M≥H. Consequently a run-length straight-line program for W has at least (M−H+1)/(H−1) rules. An iterated straight-line program of the type in Definition 4 of Navarro–Olivares–Urbina has size Ω((M−H+1)/H²), uniformly in its allowed iteration degree. A segment can cross the usual printed period boundary.

## 1. Short windows are unique

A complete quotient in the periodic part is α_i=(P_i+√D)/Q_i with integers P_i,Q_i and conjugate α_i' in (−1,0). These properties follow from α_1=1/(√D−⌊√D⌋) and α_(i+1)=1/(α_i−a_i), with the integer recurrence P_(i+1)=a_iQ_i−P_i, Q_(i+1)=(D−P_(i+1)²)/Q_i. Indeed the conjugate lies in (−1,0) initially and this interval is preserved since a_i≥1. Positivity α_i>1 and α_i'∈(−1,0) imply 0<P_i<√D and 0<Q_i<2√D.

For distinct complete quotients of this same $D$, the signed quadratic norm is

$$
(\alpha_i-\alpha_j)(\alpha_i'-\alpha_j')=\frac{(P_iQ_j-P_jQ_i)^2-D(Q_j-Q_i)^2}{(Q_iQ_j)^2}.
$$

Its numerator is a nonzero integer (D nonsquare), and |α_i'−α_j'|<1. Thus |α_i−α_j|>1/(16D²). Distinct phases of a primitive period represent distinct complete quotients because the Gauss map is deterministic, or by uniqueness of the regular infinite expansion.

A fixed word of H positive continued-fraction digits places the complete quotient in an interval of size at most 1/F_H², where F_1=F_2=1. The word acts on the subsequent tail (>1) by a unimodular fractional-linear transformation with bottom row (c,d), where c≥F_H and d≥0. The endpoints are the images of 1 and ∞, giving length 1/(c(c+d)). The Fibonacci bound F_H²≥2^(H−2)≥16D² then prevents two distinct phases from sharing a length-H word. The formula for M consecutive digits follows, including any rotation.

## 2. Consequences for explicit period strings

For an acyclic binary concatenation / repetition grammar, take a lowest covering occurrence node for a chosen substring of length H. The node cannot be a terminal. A binary concatenation contributes at most H−1 substrings crossing its one boundary. A repetition X^r contributes only substrings that cross at least one consecutive-copy boundary; their starting positions modulo |X| fix the entire substring and there are at most H−1 choices because each starts less than H positions before its first crossed boundary. Counting by rule instead of node is valid because a rule always expands to the same word. Thus g rules generate at most (H−1)g distinct length-H substrings. This is the standard substring-complexity lower-bound argument; see Kociumaka–Navarro–Prezza, [Toward a Definitive Compressibility Measure for Repetitive Sequences](https://users.dcc.uchile.cl/~gnavarro/ps/tit22.pdf). Equivalently, long copy references (even overlap) cannot occur in an LZ77 parse of one period since the corresponding two length-H windows would coincide.

In any reachable rule, if a nonempty word X is repeated r times consecutively, then (r−1)|X|<H: otherwise the length-H words at offsets 0 and |X| in that run would be identical. For an ISLP iteration rule ∏_(i=k₁)^(k₂) B_1^(i^c₁) … B_t^(i^c_t), if one exponent c_j>0 this forces max(k₁,k₂)≤H, since i^c_j≤H for all participating indices; the number of index values is thus at most H. The rule can be replaced by O(tH) binary concatenation/repetition rules. If all c_j=0, concatenate B_1…B_t and use one repetition. A whole ISLP of size g therefore yields an RLSLP with O(gH) rules, proving the claimed lower bound. This is in the precise grammar of Navarro, Olivares and Urbina, [Generalized Straight-Line Programs](https://arxiv.org/abs/2404.07057), Definition 4. Their own Fibonacci-word proposition similarly uses a power bound; the arithmetic input here is the logarithmic window uniqueness for reduced quadratic states.

The claim is about the digit string, not about other representations of its monodromy or of the associated unit. A general algorithm or a Turing-complete generating grammar is outside the model.

## 3. Concrete exponential separation

Put D_n=2·3^(2n), n≥1. The smallest positive norm-one unit >1 of Z[√2] is ε=3+2√2. Let y_m be the coefficient of √2 in ε^m. Modulo 3, ε²≡−1, so y_m is nonzero modulo 3 for m odd, and ε²=17+12√2 has coefficient of valuation one. For a norm-one x+y√2 with 3|y and 3∤x, taking its third power changes y to y(3x²+2y²), increasing its 3-adic valuation by exactly one. Taking a power r prime to 3 preserves that valuation: the term r x^(r−1)y in the binomial has the initial valuation and all other odd-degree terms have larger valuation. Hence v₃(y_(2r))=1+v₃(r). This makes ε^(2·3^(n−1)) the smallest norm-one unit >1 in Z[3^n√2]. The logarithm of this unit is Θ(3^n).

For the primitive period T_n of √D_n, Lenstra’s standard continued-fraction inequality gives R_D < (log(4D)/2)·l where l=T if T even and l=2T if T odd ([Solving the Pell Equation](https://web.math.ucsb.edu/~agboola/teaching/2017/%25spring/115B/lenstra-pell.pdf), p. 184). Thus T_n=Ω(3^n/n), in agreement with Lenstra’s more general fixed-conductor growth discussion on the same page. The explicit digit string of the entire period or a segment of fixed positive fraction of it requires Ω(3^n/n²) run-length grammar rules or Ω(3^n/n³) ISLP size. At the same time the fundamental unit has a field power representation with a binary exponent of O(n) bits. This compact integer exponent does not give a fast computation of the continued-fraction digits. This separates two representations on the same explicit family. D_n has a large square factor and the result says nothing about the cost of factoring D_n, factoring squarefree inputs, or recovering a single mid-cycle state via a different route.

## 4. A weaker consequence for a squarefree family

**Corollary.** For infinitely many squarefree $d$, one whole primitive period of $\sqrt d$ contains $\Omega((\log d)^2)$ distinct partial quotients. This gives the same lower bound in terminal rules for the stated SLP, RLSLP and ISLP models. If each different numerical terminal is independently stored as a binary literal, the proof gives $\Omega((\log d)^3)$ bits for those literals.

By [Yamamoto, Theorem 3.2](https://doi.org/10.18910/5199), fix odd primes $\ell_1<\ell_2$ and take the infinitely many distinct real quadratic fields in his construction for which both primes split into principal ideals. Write each field as $K=\mathbb Q(\sqrt d)$ with $d$ squarefree, and put $O=\mathbb Z[\sqrt d]$ with maximal order $O_K$. Choose a principal prime above each $\ell_i$ with generator $\pi_i$. Its norm is odd, so $\pi_i$ reduces to a unit in $O_K/2O_K$, whose unit group has order $1$, $2$ or $3$. For nonnegative integers $e,f$, let $\gamma=\pi_1^{6e}\pi_2^{6f}$ and $Q=\ell_1^{6e}\ell_2^{6f}$. Then $\gamma\equiv1\bmod 2O_K$, lies in $O$, and $O\cap\gamma O_K=\gamma O$: if $O$ is not maximal, it consists of the elements which are scalar modulo $2O_K$, and multiplication by $\gamma$ preserves that condition in both directions.

Only one of the split primes above each $\ell_i$ divides $\gamma O_K$. For such an unramified prime $\mathfrak l$ above $\ell$, the map from $\mathbb Z$ to $O_K/\mathfrak l^a$ has kernel $\ell^a\mathbb Z$ and is surjective by cardinality. The Chinese remainder theorem and the contraction equality give $O/\gamma O\simeq\mathbb Z/Q\mathbb Z$ via the integers. Consequently $\gamma O$ has a basis $(Q,P+\sqrt d)$, where $\sqrt d$ maps to $-P$ modulo $Q$. For $Q\le M=d^{1/4}/2$, choose $P$ in this class so that $0<\sqrt d-P<Q$. The quotient $\alpha=(P+\sqrt d)/Q$ is reduced. Its basis and the basis $(\gamma,\gamma\sqrt d)$ of the same ideal give a unimodular fractional-linear equivalence to $\sqrt d$. Thus the regular continued-fraction tail equivalence puts $\alpha$ in the principal cycle, since it is reduced.

Its partial quotient is the floor of a number in $(2\sqrt d/Q-1,2\sqrt d/Q)$. Distinct integers $Q,Q'\le M$ give centers separated by at least $2\sqrt d/M^2=8$, so the digits are all different. The integer pairs $0\le e\le\log M/(12\log\ell_1)$ and $0\le f\le\log M/(12\log\ell_2)$ already supply $\Omega((\log d)^2)$ such norms, and the associated digits have magnitude at least $4d^{1/4}-2$. These prove the terminal-rule and literal-bit bounds. This uses Yamamoto's construction of split principal primes and the reduced-ideal correspondence; the count here is of distinct digit labels, not an improved regulator estimate.

The squarefree statement neither yields an exponential lower bound nor requires the radicands to be semiprimes. It concerns grammars with literal terminals, not models that generate the labels by arithmetic.

## Arithmetic checks

 exactly computed primitive periods for the 9,900 nonsquares between 2 and 10,000, then checked all 280,934 cyclic H-windows against other phases of the same period. No collisions. 3,250 periods had length at least H. For n=1,…,8 the D_n period lengths were 2, 10, 26, 78, 234, 734, 2158, and 6490. The proof does not rely on these checks.
