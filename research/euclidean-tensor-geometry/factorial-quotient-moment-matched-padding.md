# Moment-matched padding for pointwise factorial integrality

2026-12-01. Research supplement with an independent proof and arithmetic check. This extends the restrictions on a single input in [The complexity of integrality for balanced factorial quotients](https://github.com/mxym/math/blob/f4dd055e79a850577cce6c3ab2396e808f2c73b7/research/euclidean-tensor-geometry/factorial-quotient-integrality-complexity.md). It does not modify the [archived version](https://github.com/mxym/math/releases/tag/balanced-factorial-quotient-integrality-v1.0.0).

## 1. Results

A factorial quotient consists of two explicit lists of binary integers, all at least 2. Repetitions are written as separate factors. The input lists have equal lengths and equal sums, as in the pointwise hardness theorem. A list pair is moment-matched through $K$ if $\sum_i A_i^j=\sum_i B_i^j$ for every $0\le j\le K$, including equality of lengths at $j=0$.

There is a padding transformation that matches all these moments for every fixed $K$, or for any target $K=O(\log n)$ where $n$ is the written input length. It preserves the **exact positive rational value** of the quotient, not only whether it is integral, and takes polynomial time in $n$ in these regimes. Consequently:

1. For each fixed $K$, pointwise factorial integrality restricted to moment-matched inputs remains coNP-complete.
2. For every fixed $0<c<1$, the problem remains coNP-hard even when the produced instances are promised to be moment-matched through $\lfloor c\log_2 L\rfloor$, where $L$ is the full written length of the output instance. For fixed **rational** $c$, the total language that additionally checks this input condition is coNP-complete. An arbitrary real $c$ does not imply a computable specification of its precise threshold outside the promise.

The encoding is the ordinary explicit binary list encoding, for example writing each argument in binary separated by a delimiter from a fixed alphabet. A standard self-delimiting length overhead has the same size estimates. No factorial arguments, multiplicities, or lists are supplied by arithmetic circuits.

## 2. A value-one mixed-difference correction

Treat a quotient as a signed argument list, with numerator arguments positive and denominator arguments negative in the signed sum. Its $j$-th binomial moment is $\sum_i\binom{A_i}{j}-\sum_i\binom{B_i}{j}$. The moment conditions through $K$ are equivalent in the power and binomial bases, since each basis spans the rational polynomials of degree at most $K$.

For integers $u\ge2$, $x\ge3$, define
$
 G_u(x)=\frac{x!(ux-1)!}{(x-1)!(ux)!}=\frac1u .
$
Its zeroth binomial moment is zero; for $j\ge1$ that moment is
$
 P_{u,j}(x)=\binom{x-1}{j-1}-\binom{ux-1}{j-1}.
$
This follows from Pascal's identity for the differences of the two neighboring arguments. The polynomial has degree at most $j-1$ and leading coefficient at degree $j-1$ equal to $(1-u^{j-1})/(j-1)!$.

Fix $k\ge2$ and positive integer steps $h_1,\ldots,h_{k-1}$. Append the explicit factorial terms in the product
$
 \prod_{S\subseteq\{1,\ldots,k-1\}}
 G_u\left(3+\sum_{i\in S}h_i\right)^{(-1)^{k-1-|S|}},
$
where exponent $-1$ just interchanges the numerator and denominator arguments of that factor. The exponents sum to zero, so the appended quotient has value 1. It contributes equal term counts, and its $j$-th binomial moment is the mixed difference $\Delta_{h_1}\cdots\Delta_{h_{k-1}} P_{u,j}(3)$. The lower moments $j<k$ vanish: a difference lowers polynomial degree by at least one, and the zeroth moment vanishes separately. On a monomial of degree $k-1$, these differences give $(k-1)!\prod h_i$. Hence the $k$-th change is exactly
$
 (1-u^{k-1})\prod_{i=1}^{k-1} h_i .
$
Inverting the entire correction reverses this sign. Every argument is at least 2, and each correction writes at most $4\cdot2^{k-1}$ factors in total.

## 3. Correcting an arbitrary signed moment

Suppose all lower moments are already zero and the $k$-th binomial moment to cancel is $\delta$. Put
$
 a=2^{k-1}-1,\qquad b=(2a)^{k-1}-1.
$
Since $b\equiv-1\pmod a$, take $B$ as the least nonnegative residue of $-\delta$ modulo $a$ (take $B=0$ if $a=1$), and let $A=(\delta-Bb)/a$. These are integers and $\delta=Aa+Bb$. Use the mixed difference with $u=2$ for signed step products totaling $A$, and with $u=2a$ for signed step products totaling $B$. It changes the moment by $-Aa-Bb$ and does not change any earlier moment.

To realize a nonzero signed integer step-product total $M$, let $T\ge2$ be the least integer with $T^{k-1}>|M|$. The base-$T$ expansion of $|M|$ has at most $k-1$ digits. A nonzero digit term $dT^\ell$ is a product of $k-1$ positive factors: $d$, $\ell$ copies of $T$, and $k-2-\ell$ copies of 1. Each step is at most $T$, and orient all the appended corrections by the sign of $M$. The case $M=0$ requires no terms. Thus at most $2(k-1)$ mixed-difference corrections suffice at stage $k$. Apply the procedure successively for $k=2,\ldots,K$, starting with the equal counts and sums. Omitting later stages also covers $K<2$.

For example, padding $3!5!/(4!)^2$ through moment 2 and canceling terms common to the two lists can give
$
 \frac{7!2!6!}{4!8!3!}=\frac54 .
$
The two lists then both have length 3, argument sum 15, and sum of squares 89. The proof does not require cancellation before output.

## 4. Bit size and the logarithmic threshold

Let $t_{k-1}$ be the largest binary argument length at the start of stage $k$, and $M_0=O(n+K2^K)$ an upper bound on the total number of factors at any stage. This count follows from the $O(k2^k)$ terms written at degree $k$. With $H<2^{t_{k-1}}$ bounding the current arguments, $|\delta|\le M_0 H^k$. The correction coefficient $b$ has $O(k^2)$ bits, and $0\le B<a$. Thus both $A$ and $B$ have at most $k t_{k-1}+O(\log M_0+k^2)$ bits. The least-base choice satisfies $\log_2 T\le\log_2(|M|+1)/(k-1)+O(1)$. Since every new argument is at most $(2a)(3+(k-1)T)$ for its choice of $T$, allowing the old terms too gives
$
 t_k\le \frac{k}{k-1}t_{k-1}+O\left(\frac{\log M_0}{k-1}+k\right).
$
Divide by $k$ and sum. The log term uses the summable series $1/(k(k-1))$, and $t_1\le n$, so $t_K=O(K(n+\log M_0+K))$. All binomial arithmetic, integer roots for the bases, and individual factor writing are therefore polynomial-time for $K=O(\log n)$.

For fixed $0<c<1$, choose a fixed integer $C>\max(1,c/(1-c))$ and $K=\lceil C\log_2(n+2)\rceil$. The integer $K$ can be found exactly from $(n+2)^C$ by binary length and a power-of-two check. Then $L=O(nK^2 2^K)$, so
$
 c\log_2 L\le cK+c\log_2 n+O(\log K)\le K
$
for all sufficiently large $n$. Finitely short inputs can first be padded to a fixed sufficient length by adding the same $2!$ terms to both lists. The padding lemma composed with the pointwise hardness in the archived note yields the restricted coNP-hardness. The coNP upper bound on restricted inputs remains the usual negative prime valuation certificate, verified by Legendre's formula as in the archived note. For a fixed rational $c=a/b$, the extra total-language condition is polynomial-time checkable: the exact threshold is the largest $k$ with $2^{bk}\le L^a$, and only $O(\log L)$ integer moments need to be checked. Nonconforming inputs can be rejected deterministically before the certificate test.

## 5. Scope, context, and checks

This is a **pointwise** statement. A value-one factor at the specified arguments need not be value one after multiplying all the arguments by a common scale. For example the first difference $G_2(4)/G_2(3)$ has value 1 at scale 1, but value $77/75$ at scale 2. Separately, off the breakpoints, when sums and lengths both agree the Landau step function satisfies $\Delta(1-x)=-\Delta(x)$. So the all-scale issue with equal lengths requires separate reasoning, and no all-scale hardness under the matching conditions is claimed here.

The signed subset finite differences are classical equal-power-sum machinery, related to [Prouhet–Tarry–Escott; see Roberts](https://doi.org/10.4153/CJM-1964-063-7). The context for factorial ratios and the universal Landau criterion is [Bober](https://arxiv.org/abs/0709.1977). The additional feature used here is that each correction is an exactly value-one factorial quotient, and that the first nonzero binomial-moment change can be chosen to cancel an arbitrary integer error with controlled written size.

An independent finite check performed the staged correction on 144 list pairs for targets between 2 and 10, including 18 cases with arguments exceeding 120 bits. In each stage both binomial and power moments vanished through its target (4,096 paired checks). All 1,152 independent before/after prime-valuation checks agreed. These checks test the padding, not the hardness argument.
