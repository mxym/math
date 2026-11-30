# Signed divisor counts and the thirteenth value of Lenstra's set model

This is a cardinality audit of [Hales, *Divisors in Residue Classes Revisited*, arXiv:2410.05030v1](https://arxiv.org/pdf/2410.05030v1), Proposition 4.3, using [Lenstra, *Divisors in Residue Classes* (1984)](https://pub.math.leidenuniv.nl/~lenstrahw/PUBLICATIONS/1984b/art.pdf), §§2–3. The new quantitative pieces are a sharp pair separation for signed unit classes and an exact next entry of Lenstra's abstract table, $a(13)=18/55$. These give a fixed-input signed count across the $S\approx N^{1/3}$ boundary without exponent slack. This is not a method to determine an unknown divisor or an integer factorization bound.

## 1. Exact signed pair separation

Let $S\ge2$ and let $d_1,d_2$ be distinct nonzero integers in one residue class coprime to $S$. Set $g=\gcd(|d_1|,|d_2|)$ and order the magnitudes so $u=|d_1|/g\ge v=|d_2|/g$. Then $\gcd(u,v)=1$ and both are units mod $S$. If the signs agree, $S\mid u-v$ and $u>v$, hence $u\ge S+1$; the pair $u=S+1,v=1$ attains this minimum. If the signs are opposite, $S\mid u+v$ and the minimum is
\[
 \kappa(S)=
 \begin{cases}
 1 & S=2,\\
 (S+1)/2 & S\ge3\ \text{odd},\\
 S/2+1 & S\equiv0\pmod4,\\
 S/2+2 & S\ge6,\ S\equiv2\pmod4.
 \end{cases}
 \tag{1}
\]
Indeed, each stated candidate for $S>2$ is smaller than $S$, so $u+v\ge2S$ cannot beat it. For $u+v=S$, odd $S$ has consecutive coprime halves. If $S=2t$ and $t$ is even, the first unequal halves $t+1,t-1$ are odd and coprime. If $t$ is odd, the unequal halves $t+1,t-1$ are both even and disallowed; $t+2,t-2$ are odd with common divisor dividing $4$, so admissible. Equal halves are disallowed except when $t=1$. Each minimizing pair consists of units, since $\gcd(u,u+v)=1$. Thus (1) is sharp even among signed divisors of some $N$ coprime to $S$: $u,-v$ both divide $uv$. This sharpness is for pairs only, not for the count of an entire class.

For a nonzero divisor $d$ of a positive integer $N>1$, encode $d$ by the set containing all prime powers $p^t$ **dividing $|d|$**, and include a separate sign atom when $d<0$. Put these inside the ambient weighted set consisting of prime powers dividing $N$ and the sign atom. A prime-power atom has weight $\log p$, and the sign atom has weight zero. This is injective, even though the sign contributes no weight. The ambient mass is $\log N$. The larger of the two directed difference weights for $d_1,d_2$ equals $\log u$. In a unit residue class, therefore, dividing weights by $\log N$ gives a family meeting Lenstra's condition at
\[
 \alpha_S=\frac{\log\kappa(S)}{\log N}.
 \tag{2}
\]
This argument needs $\gcd(S,r)=1$ for the specified residue $r$, but not $\gcd(S,N)=1$: the relevant divisors individually are units.

## 2. Exact weighted-set certificate at thirteen members

In Lenstra's model, normalize the total weight to one. Define $a(k)$ to be the largest possible worst-pair value of $\max(w(D_i\setminus D_j),w(D_j\setminus D_i))$ for $k$ distinct sets. His Table I ends with $a(12)=1/3$. Here
\[
 a(13)=54/165=18/55.
 \tag{3}
\]
To see why a finite certificate suffices, order a family by nondecreasing weight, breaking ties arbitrarily. For $i<j$ the larger directed difference is then $w(D_j\setminus D_i)$. A ground-set point has a membership mask $b\in\{0,1\}^{13}$; the directed difference uses exactly the masks with $b_i=0,b_j=1$.

For the upper bound let $e_{ij}$ be the following nonnegative integer edge weights (unlisted entries are zero). Each line lists $j=e_{ij}$ for the given $i$.
```
1: 2=7
2: 3=7 4=5 5=5 6=2 7=2
3: 4=5 5=5 6=2 7=2
4: 5=6 6=3 7=3 8=1 9=1 10=1
5: 6=6 7=6 8=4 9=4 10=1
6: 7=6 8=4 9=4 10=1
7: 8=6 9=6 10=3 11=2 12=2
8: 9=6 10=3 11=2 12=2
9: 10=6 11=5 12=5
10: 11=5 12=5
11: 12=5 13=2
12: 13=7
```
They sum to 165. For every mask $b$, $\sum_{i<j}e_{ij}(1-b_i)b_j\le54$. Multiplying by the point masses and summing shows that thirteen sets have some pair with larger directed difference at most $54/165$.

For the matching lower bound, take only the following atoms with mass equal to the listed integer divided by 165. A hexadecimal mask has bit $i-1$ set if and only if the atom is in $D_i$. All omitted masks have mass zero.
```
0c68=3 0cd4=2 0d62=1 0d94=5 0e32=1 0e62=5 0e92=3
0ea8=1 158c=3 15a2=1 15ca=7 1669=4 1699=9 16a2=1
16ac=3 16b0=1 16e4=2 1712=1 1728=5 1730=1 1744=5
1750=7 17a2=4 1962=2 198c=1 1992=1 1994=1 19a2=6
1a58=4 1a62=2 1aa8=1 1ab0=5 1ac4=6 1ad0=2 1b28=4
1b32=2 1b48=3 1b52=6 1b8a=6 1b8c=2 1cc8=1 1cd2=5
1ce4=9 1d34=11 1d4c=4 1d58=2 1e38=4
```
The masses sum to one, and for every $i<j$ the integer sum of masses before dividing by 165 over masks with $b_i=0,b_j=1$ is at least 54. Hence the sets are distinct and all larger directed differences are at least $54/165$; the lower bound does not require their weights to be sorted. All certificate tests are finite sums: the upper maximum over the 8,192 masks is exactly 54, attained by 538 masks; the lower minimum over the 78 pairs is 54, attained by 50 pairs. The identities were checked by integer arithmetic, not by rounding an LP objective. In addition, 598 fixed comparisons for $2\le S\le300$ checked the two sharp pair minima in §1 by direct enumeration of coprime **quotient magnitudes**, not by integer factorization.

## 3. Arithmetic conclusion and source scope

For any fixed positive $N>1$, $S\ge2$, and unit class $r\bmod S$, if
\[
 \kappa(S)>N^{18/55},
 \tag{4}
\]
there are at most **12 signed divisors** of $N$ in that class. Otherwise thirteen would meet (2) strictly above (3). For example (4) holds whenever $S>2N^{18/55}$. It also holds at the original cubic threshold $S^3\ge N$ for all $N\ge2^{165}$: then $S\ge3$, $\kappa(S)>S/2$, and $N^{1/3}/2\ge N^{18/55}$ since $1/3-18/55=1/165$. This does not assert that 12 signed divisors are possible at that threshold, or that $18/55$ is a best arithmetic exponent. Equality in (3) concerns the abstract set model. Lenstra's at-most-11 result for **positive** divisors with $S>N^{1/3}$ is a different upper bound, using the strict comparison at $a(12)=1/3$.

In Hales's arXiv v1 Proposition 4.3, the displayed $S^{\alpha+\epsilon}>N$ becomes $\log S>(\log N)/(\alpha+\epsilon)$, not the inequality $\log S\ge(\alpha+\epsilon)\log N$ used later in the proof. The displayed definition of $V(d)$ in that proof must also use $p^t\mid|d|$, and the step from $(S|x|-S/2)/(2|x|)$ to its logarithmic lower bound omits a factor $1/2$. The direct signed comparison (1)–(2) proves the intended statement for $\alpha>1/4$, $S\ge N^{\alpha+\epsilon}$, $N\ge2^{1/\epsilon}$, without using those expressions: $\kappa(S)\ge S/2$ gives $\alpha_S\ge\alpha$. More directly its count conclusion holds whenever $\kappa(S)\ge N^\alpha$, with the non-strict weighted-set convention; (4) is a strict test at $a(13)$. This is a clarification of the accessible arXiv text, not a claim about unretrieved revisions of the typeset journal proof.

Hales's signed encoding and Lenstra's weighted family are antecedents, not new here. [Coppersmith–Howgrave-Graham–Nagaraj](https://www.researchgate.net/profile/Nick-Howgrave-Graham/publication/220576906_Divisors_in_residue_classes_constructively/links/56f1619a08ae1cb29a3d0c5c/Divisors-in-residue-classes-constructively.pdf), §§5, 7, already study a separate constructive bound treating both signs. [Martínez, *On divisors in many congruence classes*](https://www.sciencedirect.com/science/article/pii/S0012365X26004723), Theorem 1.3, treats broader residue constraints but expressly does not estimate the constant. The certificates above address the specific finite value missing after Lenstra's Table I; no priority assertion beyond those comparisons is made.

**Cost and output distinction.** The hypotheses in (4) on **supplied** $N,S,r$ are bit predicates: compare $\kappa(S)^{55}$ with $N^{18}$ and test $\gcd(r,S)=1$. The powers have only linearly many bits in the input length and the graph certificate is input-independent. This verifies eligibility for an upper bound and provides neither the count nor the list. The appearance of prime powers in the proof is an existential encoding, not a factorization oracle in a claimed computational task. Lenstra's original list theorem is separately an $O((\log N)^3)$ bit-time theorem (or $O((\log N)^{2+\varepsilon})$ with fast arithmetic) for a supplied coprime residue class and modulus $0<r<S<N$ with $S>N^{1/3}$. None of the signed cardinality statements supplies such a class from $N$ alone or changes a worst-case factoring bound.
