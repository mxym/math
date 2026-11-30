# Partial-factor primality certificates and the first radix carry

This note audits the hypotheses of a published primality certificate and proves an extremal statement about products **with all entries supplied**. It does not find factors, search for certificates, or extend the source to an algorithm on inputs without its stated auxiliary data.

## 1. What the original certificate says

[Brillhart–Lehmer–Selfridge, *New primality criteria and factorizations of $2^m\pm1$*, Mathematics of Computation 29 (1975), 620–647](https://doi.org/10.2307/2005583), [article scan](https://scispace.com/pdf/new-primality-criteria-and-factorizations-of-2-1-2qx5k7wzb4.pdf), §3, takes an odd integer $N$ and writes $N-1=FR$ with $F$ even, the complete prime powers in $F$ supplied, $R>1$, and $(F,R)=1$. Under Condition (I), for each prime $q\mid F$ a supplied $a_q$ must satisfy
$$
 a_q^{N-1}\equiv1\bmod N,\qquad
 \gcd(a_q^{(N-1)/q}-1,N)=1 .
 \tag{1}
$$
The gcd condition is stronger than a single inequality modulo $N$: it is nonvanishing at **every** prime divisor of $N$. For such a prime divisor $p$, the order of $a_q\bmod p$ divides $N-1$ but not $(N-1)/q$, so its $q$-valuation is the full valuation of $N-1$, which is the valuation in $F$. Theorem 4 therefore forces every prime divisor of $N$ to be $1\bmod F$. This is a restriction on all such primes, not a primality conclusion by itself.

Theorem 5 writes $R=2Fs+r$, $1\le r<2F$, and uses an integer $m\ge1$. Its strict inequality is
$$
 N < (mF+1)\big[2F^2+(r-m)F+1\big],                  \tag{2}
$$
and it separately requires the exclusions $\lambda F+1\nmid N$ for all $1\le\lambda<m$. In a hypothetical composite representation $N=(cF+1)(dF+1)$ all coefficients are at least $m$. Since $R$ is odd and $F$ even, $c+d$ is odd and $cd$ even, and then $c+d\equiv r\bmod 2F$. The source uses (2) to eliminate the first possible alias $c+d=r+2F$: indeed $(c-m)(d-m)\ge0$ and $c+d\ge r+2F$ would force $N$ to be at least its right side. Hence in the stated range $c+d=r$, $cd=2s$ and the discriminant for this pair is $r^2-8s$. The published proof concludes that $N$ is prime exactly when $s=0$ or the discriminant is not an integer square. This is **not** just irreducibility of an ordinary radix-$F$ polynomial: the parity step is essential to the larger bound (2).

For $B=\operatorname{bitlen}(N)$ and $k$ supplied distinct prime labels of $F$, the modular checks (1) use $\widetilde O(k B^2)$ bit operations with fast integer arithmetic, plus verifying the supplied factorization of $F$ and primality of its labels. Each modular powering takes $O(B)$ multiplications of operands of $O(B)$ bits. The integer inequalities, dividing $R$ by $2F$, and the perfect-square check here concern integers of $O(B)$ bits when (2) is satisfied: its bracket is positive and $m\le 2F+r\le4F$. The literal check of the $m-1$ exclusions costs $\widetilde O(m B)$ bit operations by direct remainders in this range. An $O(B)$-bit encoding of $m$ does not make that literal part a polynomial bound in $B$ for arbitrary $m$. This does not lower-bound other verifiers; it distinguishes actual auxiliary-data and checking assumptions from what the source asserts. In particular it gives no cost bound for obtaining the factored portion or the witnesses.

A familiar simpler version uses $N<F^3$ and reads the base-$F$ digits as a polynomial of degree at most 2; see [PARI's description of an $N-1$ primality certificate](https://pari.math.u-bordeaux1.fr/dochtml/ref-stable/Arithmetic_functions.html#primecert). Its no-carry justification is made exact next. This is separate from the wider residue-divisor theorem and model of [Lenstra, *Divisors in residue classes*, 1984](https://doi.org/10.1090/S0025-5718-1984-0726007-1), or the extensions in [*Divisors in residue classes revisited*](https://arxiv.org/abs/2410.05030); the result below counts no divisors in a supplied residue class and gives no search procedure for them.

## 2. The first coefficient carry of a supplied product

Take arbitrary positive integers $a_1,\ldots,a_h$ and an integer $F\ge2$. Write
$$
 V=\prod_{i=1}^h(1+F a_i),\qquad \prod_{i=1}^h(1+a_i X)=\sum_{j=0}^h e_j(a) X^j .
$$
A carry occurs in this expansion at base $F$ exactly when some $e_j(a)\ge F$, $j\ge1$. Define $V_{\mathrm{first}}(F,h)$ as the least possible $V$ with a carry among these abstract products with **exactly** $h$ entries. The entries $1+F a_i$ need not be prime; if they are required to be prime, this theorem gives a lower bound on the first carry, not an equality claim.

**Theorem.** For $h=2$, $V_{\mathrm{first}}(F,2)=F^3+1$, with only $(1,F-1)$ up to permutation. For $h\ge3$, put
$$
 C=\binom{h-1}{\lfloor(h-1)/2\rfloor},\qquad
 C'=\binom{h-1}{\lfloor(h-1)/2\rfloor+1}.
$$
For every $F\ge20C^2$, set $a_*=\lceil(F-C')/C\rceil$. Then
$$
 V_{\mathrm{first}}(F,h)=(1+F)^{h-1}(1+F a_*) ,
 \tag{3}
$$
with unique minimizing tuple $(1,\ldots,1,a_*)$ up to permutation. In particular, for fixed $h\ge3$ the leading coefficient on $F^{h+1}$ is $1/C$, not 1. Replacing a cubic size assumption by the corresponding next power without accounting for carries does not follow from comparing the number of factors with the digit degree.

**Proof for $h=2$.** If a carry occurs in $a_1+a_2$, then $a_1+a_2\ge F$ and $a_1a_2\ge a_1+a_2-1\ge F-1$. Substituting gives $V\ge F^3+1$, with equality only if the sum is $F$ and one entry is 1. If instead $a_1a_2\ge F$, its contribution alone is at least $F^3$, and the other terms make $V>F^3+1$. This proves the claim including $F=2$. Under Condition (I), a composite $N<F^3$ can have at most two prime factors counted with multiplicity, each at least $F+1$. The theorem then ensures that its ordinary radix polynomial would reflect its true two-factor product. No prime-factor input is inferred by the proof.

**Proof for $h\ge3$.** Let $P=\prod a_i$. Replacing any pair $(x,y)$ by $(1,xy)$ leaves its product unchanged and increases its sum, since $(x-1)(y-1)\ge0$. In the full generating polynomial it can only increase each coefficient: the constant and quadratic terms of the two-entry polynomial are unchanged and every other polynomial factor has nonnegative coefficients. Repeating yields the upper bound by the coefficients of $(1+X)^{h-1}(1+P X)$. Their maximum is $CP+C'$. Indeed when $h-1$ is odd, the two central binomial coefficients are both $C$, and when it is even the unique central maximum and the largest adjacent coefficient can be paired in either order, with the larger coefficient multiplying $P\ge1$ preferable. All other pairs have neither coefficient exceeding $C'$. In particular $P\ge a_*$ is necessary for a carry, and in a tuple with at most one entry greater than 1 the least feasible entry is exactly $a_*$.

To strictly distinguish tuples with at least two entries greater than 1, first use the same replacements until exactly two entries exceed 1. Call these $x,y\ge2$, with product $P$. Their sum is at most $2+P/2$ by $(x-2)(y-2)\ge0$. Thus all coefficients are bounded by the corresponding coefficients of
$$
 (1+X)^{h-2}\big[1+(2+P/2)X+PX^2\big].
$$
For $1\le j\le h-1$ the coefficient of $P$ in the latter expression is $\binom{h-1}{j-1}-\tfrac12\binom{h-2}{j-1}\le C-\tfrac12$. The constant part is at most $3C$. At $j=h$ the coefficient is simply $P$, still at most $(C-\tfrac12)P+3C$ since $C\ge2$. Consequently a carry in a nonconcentrated tuple requires
$$
 P\ \ge\ \frac{F-3C}{C-1/2}
       \ =\ \frac FC+\frac{F/2-3C^2}{C(C-1/2)}
       \ \ge\ \frac FC+7 .
$$
On the other hand the candidate value in (3), divided by $F^h$, is at most
$$
 (F/C+2)(1+1/F)^{h-1}
 \ \le\ (F/C+2)\big(1+2(h-1)/F\big)
 \ \le\ F/C+6 .
$$
Here $a_*\le F/C+1$, $F\ge2h$, and $C\ge h-1$. The middle inequality follows from $\exp x\le1+2x$ for $0\le x\le1/2$. Every actual $V/F^h=\prod(a_i+1/F)$ is greater than $P$. The strict gap excludes all nonconcentrated tuples from the minimum, proving (3). This is a quantitative minimization of given-product coefficients, not a method for retrieving any $a_i$ from an unknown product.

## 3. Fixed counterexamples to two replacements of hypotheses

These examples have the factored part and every prime label fixed in advance.

- **Dropping strictness in the original inequality (2).** Take $N=205=5\cdot41$, $F=4$, $R=51$, $m=1$. Condition (I) holds with the declared witness $a_2=132$ because $132^2=-1\bmod205$; the exponent $204$ gives 1 and the exponent $102$ gives $-1$, so the required gcd is 1. Here $R=2F\cdot6+3$, so $s=6,r=3$. The right side of (2) is exactly $205$, and the discriminant is $-39$. Replacing $<$ by $\le$ would therefore falsely accept this composite, **even** with all the order witnesses and coprimality of $F,R$.
- **Replacing $N<F^3$ by $N<F^4$ in the ordinary digit irreducibility argument.** The same $205$ has $4^3<205<4^4$ and base-4 digit polynomial $1+3X+3X^3$, irreducible by the rational-root test. The supplied product has raw polynomial $(1+X)(1+10X)$; ordinary carrying has erased this reducibility. The flaw is not confined to a two-prime product below the new degree cap. For $N=931=7^2\cdot19$ and $F=6$, $R=155$ is coprime to $F$ and the common witness $521$ satisfies both conditions in (1) for $q=2,3$ (it has order 6 modulo each listed prime power, and its reduction modulo each prime still has order 6). Here $6^3<931<6^4$. The raw polynomial $(1+X)^2(1+3X)=1+5X+7X^2+3X^3$ becomes $1+5X+X^2+4X^3$ after carrying, an irreducible cubic by the rational-root test. Neither case is a counterexample to the original BLS theorem.

Fixed self-checks compared 162,598 supplied tuples across 114 choices of $(F,h)$, including 135,422 checks of the nonconcentrated coefficient bound. For each fixed choice, the finite comparison enumerated all tuples with $P\le\lfloor V_{\mathrm{first}}/F^h\rfloor$, which suffices for that verification because a smaller value has $P<V_{\mathrm{first}}/F^h$. The two toy witness, boundary, and irreducibility checks used exact integer or rational arithmetic. None of those checks is a procedure for factoring a supplied $N$.
