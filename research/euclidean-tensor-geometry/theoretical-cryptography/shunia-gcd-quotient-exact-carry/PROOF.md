# Exact polynomial and integer division in Shunia's GCD identity

## 1. The polynomial statements

Let a,b be positive integers, d=gcd(a,b), and D(X)=(X^a−1)(X^b−1). Perform Euclidean division by the monic polynomial D in Z[X]:
\[
 X^{a+ab}=D(X)Q(X)+R(X),\qquad \deg R<a+b .
\]
The exact remainder is
\[
 R(X)=X^a+d\frac{D(X)}{X^d-1}. \tag{1}
\]
In particular R(0)=−d and Q(0)=d. These are the formal polynomial interpretations of Shunia's Conjecture 1 and Theorem 3, respectively the quotient modulo X and the negative remainder modulo X. The source uses floor notation also in the conjecture but calls the expression a polynomial formula and treats integer substitution separately. If the conjecture is instead read as an unrestricted assertion about integer evaluation, the following sections give the exceptions.

To prove (1), put A=a/d, B=b/d, Z=X^d, and let S_m(Z)=1+Z+⋯+Z^(m−1). Consider
\[
 H(Z)=Z^A\,\frac{S_{dAB}(Z)}{S_A(Z)S_B(Z)}.
\]
The roots of S_A are the nonidentity A-th roots of unity, and are simple over C; similarly for S_B. They have no common root because gcd(A,B)=1. The same statement includes A=1 or B=1, since S_1=1. Both A and B divide dAB, so each of S_A,S_B divides S_{dAB}; with no root in common, their product divides S_{dAB} over C. The divisor is monic over Z, hence ordinary monic division gives an integer quotient and a zero remainder already in Z[Z]. Thus H is an integer polynomial and H(1)=dAB/(AB)=d.

Directly substituting Z=X^d gives
\[
 D(X)H(X^d)=X^a(X^{ab}-1)(X^d-1).
\]
Consequently
\[
 X^{a+ab}=D(X)\frac{H(X^d)-d}{X^d-1}
             +X^a+d\frac{D(X)}{X^d-1}.
\]
The displayed quotient is a polynomial over Z since H(Z)−d is divisible by Z−1. The displayed remainder is also an integer polynomial since d divides a and b. Both terms of that remainder have degree strictly below a+b: a<a+b and a+b−d<a+b. This establishes (1) by uniqueness. Evaluating the division at X=0 gives the assertions about constants, since D(0)=1.

## 2. Exact carry on specialization

For any integer x≥2, let q_x and r_x be the integer quotient and least nonnegative remainder of x^(a+ab) divided by the positive integer D(x). Define
\[
 T(a,b,x)=\frac{d}{x^d-1}+\frac{x^a}{(x^a-1)(x^b-1)},
 \qquad c=\lfloor T(a,b,x)\rfloor .
\]
By (1), T=R(x)/D(x). Uniqueness of integer Euclidean division therefore gives
\[
 q_x=Q(x)+c,\qquad r_x=R(x)-cD(x).
\tag{2}
\]
Since D(x)≡1 (mod x) and x^(a+ab)≡0 (mod x), or by reducing (2) directly,
\[
 q_x\equiv -r_x\equiv d+c\pmod x . \tag{3}
\]
No coprimality, exact evaluation approximation, or claim R(x)<D(x) is needed before the carry is computed. Formal and integer division do not in general commute.

## 3. Complete table

| Base | Condition | c |
| --- | --- | ---: |
| x≥4 | all a,b | 0 |
| x=3 | b=1 | 1 |
| x=3 | b≥2 | 0 |
| x=2 | a=b=1 | 3 |
| x=2 | b=1 and a≥2 | 2 |
| x=2 | b≥2 and d=1, or b=d=2 | 1 |
| x=2 | remaining cases | 0 |

Here are explicit bounds proving every row. For x≥3 and d≥2, the first term of T is at most 2/(x²−1)≤1/4, because d/(x^d−1) is decreasing in d: (x^d−1)/d is (x−1) times the mean of the first d powers of x, and that mean is increasing. As a,b≥d, the second term is at most \((x^d/(x^d-1))/(x^d-1)\le 9/64\). Thus c=0 in this case. If x≥3, d=1, b≥2, the bound becomes
\[
 T\le \tfrac12+\frac{3/2}{8}=\tfrac{11}{16}.
\]

For every x≥2 with b=1, one has d=1 and the exact simplification
\[
 T=\frac2{x-1}+\frac1{(x^a-1)(x-1)} .
\]
At x≥4 this is at most 7/9. At x=3 it is strictly above 1 and at most 5/4. At x=2 it equals 3 for a=1 and lies in (2,7/3] for a≥2.

For x=2 and b≥2, if d=1 the first term of T is 1 and the second belongs to (0,2/3], so c=1. If d=2 and b=2, we get \(T=2/3+(2^a/(2^a-1))/3\), strictly greater than 1 and at most 10/9. If d=2 and b≥4 the bound is \(2/3+(4/3)/15=34/45\); these are all the cases d=2, since d divides b. Finally if d≥3, the bound is \(3/7+8/49=29/49\), using the decreasing-in-d estimate above and a,b≥3.

## 4. Consequence in the stated domain

Theorems 2 and 4 in Shunia's Version 4 assume x>max(2,d). In that domain c is zero except at x=3,b=1, where d=1 and c=1. Both integer claims have the very same unique exception family, because their two right-hand expressions give equal residues by (3). For example (a,b,x)=(2,1,3) gives integer quotient 5 and remainder 1 upon dividing 81 by 16. Both residues are 2, not gcd(2,1)=1.

For all integer bases x≥2, including x≤d, equation (3) together with the table specifies the residue; an equality to the integer d, rather than to its residue class, necessarily requires d<x. Nothing here asserts a new bit-complexity bound or concerns other identities in the paper.
