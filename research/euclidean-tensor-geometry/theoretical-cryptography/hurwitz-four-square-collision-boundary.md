# Collision bounds for four-square samples under coordinate symmetries

This note concerns a particular arithmetic model: independent four-square samples of an odd semiprime, signed permutations of their four coordinates, and pairwise Hurwitz divisors. It does not give a general lower bound for using a representation or for integer factoring.

Let $N=pq$ with distinct odd primes and $P=\min(p,q)$. Let $S_N$ be the integral norm-$N$ quaternions, or equivalently the ordered, signed four-square representations of $N$. Compare two laws for drawing $m$ independent samples:

1. the exactly uniform law on $S_N$;
2. the output law of Pollack–Treviño’s unconditional four-square construction, §4, before adding any optional randomization of the output. For this law assume $N>20$ and $p,q>\log N$, in the range of §4 and with no prime removed by preprocessing.

A candidate is a signed coordinate permutation of one of the samples. The allowed output is the norm of a greatest common **left** or **right** divisor of two candidates. Even if the candidates are chosen adaptively from all signed permutations and all samples, the probability of a proper divisor is at most

$$
O_\epsilon\!\left(\frac{m^2+mN^\epsilon}{P}\right)
\qquad(\epsilon>0).
$$

For either law, $m=\Theta(\sqrt P)$ gives constant success probability with just right-divisor comparisons of the original untransformed samples as $P\to\infty$. Consequently the sample scale is $\Theta(\sqrt P)$ for fixed positive probability in the above model on any family $P\ge N^\delta$, $\delta>0$ fixed (choose $\epsilon<\delta/2$). This condition does not require a constant ratio $p/q$. The sufficiency of $O(\sqrt P)$ untransformed samples needs only $P\to\infty$ (and the stated preprocessing condition for the §4 law); the full symmetry upper bound above has the displayed $N^\epsilon$ term, and may be weak outside the fixed-power range.

## 1. Actual divisors versus coincident local lines

Write $H$ for the Hurwitz order. For any odd prime $\ell$, reduction $H/\ell H$ is $M_2(\mathbb F_\ell)$, with reduced norm corresponding to determinant and conjugation to adjugation. One elementary verification uses $a^2+b^2=-1$ over $\mathbb F_\ell$ and maps the two standard quaternion generators to

$$
I=\begin{pmatrix}0&-1\\1&0\end{pmatrix},\qquad
J=\begin{pmatrix}a&b\\b&-a\end{pmatrix}.
$$

The conic is nonempty since two translates of the set of squares, each of size $(\ell+1)/2$, intersect. These matrices satisfy $I^2=J^2=-1,\ IJ=-JI$ and give a basis $1,I,J,IJ$ of the matrix algebra. For $\alpha\in S_N$ its reduction at each $\ell\mid N$ has rank one, not zero: reduction to zero would imply $\ell^2\mid N$. Write $L_\ell(\alpha)$ for its row line.

The greatest common right divisor $\gamma$ of $\alpha,\beta\in S_N$ is a generator of $H\alpha+H\beta$, and its norm divides $N$. At $\ell\mid N$ the rows allowed in this left ideal are precisely the span of the two input row lines. Hence

$$
\ell\mid \operatorname{nrd}(\gamma)
\quad\Longleftrightarrow\quad L_\ell(\alpha)=L_\ell(\beta).
$$

The same assertion with columns holds for a left divisor, or follows by conjugating both candidates. In particular, a collision at **exactly one** of $p,q$ gives a proper divisor, both collisions give the whole $N$, and neither gives $1$.

For the uniform law, the pair of row lines is independent and uniform on
$\mathbb P^1(\mathbb F_p)\times\mathbb P^1(\mathbb F_q)$. To see this, lift a pair of rank-one matrices with the desired row lines to $H$ by CRT and take the left ideal they generate together with $NH$. Its index in $H$ is $p^2q^2$ by local row dimension. It is principal and its generator has norm $N$, since multiplication by a quaternion of norm $n$ has real determinant $n^2$. This ideal is unique for the row pair, as every norm-$N$ principal ideal contains $NH$. All generators are left associates, and each such ideal has exactly eight integral generators: one may first normalize to an integral associate, the eight integral units preserve integrality, and multiplication by a half-integral unit sends an odd-norm integral quaternion to a half-integral one (every numerator is odd). Thus $|S_N|=8(p+1)(q+1)$; conjugation gives the same distribution for the column pair.

## 2. The law of the actual unconditional sampler

Use the seed notation of [Pollack–Treviño, §4 and Lemmas 2–5](https://www.pollack-math.net/finding4squares.pdf), with the integer to be represented denoted here by $N$. Its accepted quaternion seed is $\beta=U+Vj$, with Gaussian integers $U=x+yi,\ V=z+wi$. Modulo the padded trial modulus (a multiple of $N$) one has $\operatorname n(U)=-r,\ \operatorname n(V)=r$, where $r$ is a unit. The algorithm outputs a normalized right divisor of $(N,\beta)$ of norm $N$; left normalization by a unit does not change any row line. At each $\ell\mid N$ the seed is nonzero and rank one, so this right divisor has the same row line as the seed at $\ell$.

Over a field containing a root $s$ of $s^2=-1$, the seed matrix is

$$
\begin{pmatrix}U(s)&V(s)\\-\overline V(s)&\overline U(s)\end{pmatrix},
$$

where bars on Gaussian integers send $i$ to $-i$. Its row slope is $\tau(s)=(U/V)(s)$; all displayed entries in its first row are nonzero because both Gaussian norms are units. The slope determines the full residue of $\tau=U/V$ in $\mathbb F_\ell[i]$: in the nonsplit case evaluation is an isomorphism, and in the split case the other evaluation equals $-1/\tau(s)$ because $\tau\overline\tau=-1$. Extending scalars does not change whether two row lines agree. In particular, for **any** two such seeds, including correlated ones, the norm of the right gcd of the normalized outputs equals

$$
\gcd\bigl(N,\operatorname{Re}(U_1V_2-U_2V_1),\operatorname{Im}(U_1V_2-U_2V_1)\bigr).
$$

Thus in this chart, quaternion normalization does not turn a double collision into a separable one.

Condition on the accepted $r$ and on the auxiliary choices that determine $V$. The trial accepts through $r$ and these auxiliary choices only, so $U$ is uniform on its norm fiber modulo the padded modulus. In §4 this modulus is $N$ times a product of distinct primes not dividing $N$. CRT splits off the two local fibers at $p,q$, so the projections are independent and uniform there. Division by $V$ gives a bijection onto the norm-$-1$ fiber in each $\mathbb F_\ell[i]$, of size

$$
h_\ell=\ell-\left(\frac{-1}{\ell}\right);
$$

the split algebra has $\ell-1$ possibilities, and in the nonsplit field the norm map has kernel size $\ell+1$. The two conditional laws do not depend on the conditioning, so this is the unconditional law of the sampled row slopes as well. This is not the full-shell law in the split case. In particular, under this sampler each specified output $\alpha\in S_N$ has probability at most $1/(h_ph_q)$, because its row pair is determined. Since $|S_N|=8(p+1)(q+1)\le32h_ph_q$, the point masses are dominated by 32 times the uniform law. No symmetry or independence between the two sides of a single quaternion beyond the stated row laws is assumed.

Without the coordinate permutations, the exact probability that an independent sample pair has a proper right divisor is

$$
\frac1{h_p}+\frac1{h_q}-\frac2{h_ph_q},
$$

where $h_\ell=\ell+1$ for the full-shell law and $h_\ell=\ell-(-1/\ell)$ for the actual §4 law. The subtraction excludes the double collision. At $m$ proportional to $\sqrt P$, the birthday formula at the smaller prime has probability bounded below by a positive constant, whereas the probability that **any** sampled pair collides at both primes is $O(m^2/(h_ph_q))=O(1/\max(p,q))$. Thus a separable collision occurs with constant probability.

## 3. Why the coordinate symmetry menu does not help

There are $2^4\cdot4!$ signed permutations of the four coordinates. Between two independently drawn samples, fixed signed permutations preserve the uniform law. For the actual sampler their joint law is dominated by a constant times that of two uniform samples, by Section 2. Hence each such pair has a proper left or right divisor with probability $O(1/P)$. Taking the union over fixed permutations before allowing adaptive choices gives $O(m^2/P)$.

For two candidates from the **same** sample, transform the first candidate back to the original coordinates in the uniform-law calculation and consider a relative signed permutation $T$. The domination result transfers the resulting probability bound to the actual sampler. It is enough to treat right divisors: conjugation of both candidates preserves the uniform law and exchanges right and left divisors.

All $T$ have one of the forms $T(\alpha)=u\alpha v$ or $T(\alpha)=u\overline\alpha v$, with fixed rational quaternions $u,v$ whose reductions are units at every odd prime. For the classification, left multiplication by $T(1)^{-1}$ makes $T$ fix $1$. The resulting signed permutation of the imaginary coordinates is orientation-preserving, possibly after composing with quaternion conjugation. These orientation-preserving signed permutations are generated by the conjugations by $1+i$ (quarter-turn about $i$) and $1+i+j+k$ (cyclic rotation of $i,j,k$). They act transitively on the six oriented coordinate axes and the stabilizer of $i$ contains its four quarter-turns, accounting for the full 24-element group. Both generators have norms powers of two. These decompositions stay valid modulo all odd primes.

In the orientation-preserving case the right-divisor test compares the row line of $A$ with that of $AV$, where $V$ is the reduction of $v$. If $v$ is scalar, the lines agree at **both** primes for every sample, so this equivalence gives only $N$. In the non-scalar case the imaginary coordinate automorphism is a nonidentity signed permutation, which stays nonidentity modulo every odd prime. Thus $V$ is non-scalar modulo each odd prime and fixes at most two projective lines there. Under a uniform shell sample the probability of any such local collision is at most $2/(p+1)+2/(q+1)$.

In the orientation-reversing case the test compares the row line of $A$ with that of $\operatorname{adj}(A)V$. These lines agree precisely when $\ker A=V^{-1}\operatorname{im} A$, equivalently $AV^{-1}A=0$. For rank-one $A$, the latter product is $\operatorname{tr}(V^{-1}A)A$. Hence the local test is the vanishing of the fixed nonzero rational linear form $L_T(\alpha)=\operatorname{Trd}(v^{-1}\alpha)$ modulo the local prime. Clear its fixed power-of-two denominator to view it as an integral linear form. If it vanishes at both primes the divisor norm is again $N$, not success.

For each fixed nonzero integral linear form $L$, each level set $L(\alpha)=b$ has at most $O_\epsilon(N^{1/2+\epsilon})$ points of $S_N$, uniformly for reachable $b$. Indeed, eliminate a coordinate having nonzero coefficient and fix one of the three remaining coordinates, which has $O(\sqrt N)$ choices. The equation in the last two coordinates is an inhomogeneous positive-definite integral binary quadratic equation with fixed quadratic part. Completing the square after clearing its fixed denominators injects its solutions into representations of some integer $O(N)$ by a fixed positive-definite homogeneous binary form. Such a form gives $O_\epsilon(N^\epsilon)$ solutions at a nonzero represented integer by the quadratic norm identity and the divisor bound: after a fixed integral injective transform, it is $u^2+Dv^2=k$, and the corresponding algebraic integers in the fixed imaginary quadratic field have norm $k$; their principal ideals are among at most $\tau(k)$ ideals of norm $k$, with a bounded number of units per ideal. A zero right-hand side gives at most one point. All transformed coefficients and $k$ are bounded as stated since both $|b|$ and the fixed coordinate are $O(\sqrt N)$.

The levels with $L(\alpha)\equiv0\bmod\ell$ number $O(1+\sqrt N/\ell)$. Dividing by $|S_N|\gg N$ bounds their uniform-shell probability by $O_\epsilon(N^\epsilon(1/\ell+1/\sqrt N))$. Thus the total contribution of all same-sample symmetry tests is $O_\epsilon(mN^\epsilon/P)$, after the finite union and (if necessary) the constant domination factor. Together with the independent-sample term this proves the bound.

## Prior art and scope

[Machiavelo–Roçadas, §1](https://arxiv.org/abs/1201.5817) discuss the two-four-square-representation proposal and the rarity of useful gcds for pairs from the full shell. Neither the full-shell birthday observation nor the transitive group action is claimed new. The additions here are the exact chart and law for Pollack–Treviño’s actual unconditional sampler, and the bound for the same-sample correlated tests introduced by the full signed-coordinate symmetry menu. No arbitrary transformation of representations, arbitrary post-processing of their coordinates or any other sampler is ruled out.

For an independent finite arithmetic check, the orientation-reversing trace identity was verified over fields of orders 3, 5 and 7 for every pair of a nonzero rank-one matrix and an invertible $2\times2$ matrix: 844,800 checks, no mismatches. These checks concern the local matrix identity, not an implementation of integer factorization.
