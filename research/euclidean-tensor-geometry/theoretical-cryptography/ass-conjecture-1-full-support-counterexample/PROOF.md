# A counterexample to ASS Conjecture 1

## 1. Exact scope

For primes p<q and 1≤r<p, let V(a) be the canonical remainder of (X+a)^p in F_q[X]/(X^r−1), with deg V<r. Full support means that every coefficient of X^0,…,X^(r−1) in V is nonzero. Conjecture 1 of Agrawal, Saxena and Srivastava (MFCS 2016, printed p. 6:7) asserts a positive constant probability of full support for a uniform a∈F_q. It does not state a lower cutoff on p or q, and it applies in particular to the prime r used below.

## 2. Every shift fails in one explicit field

Set (p,q,r)=(7,11,5). If a=0, the remainder is X², which lacks full support. For a≠0, Fermat's little theorem gives y=a^(−5)∈{1,−1} in F_11. Observe that in the quotient X^5=1. The coefficient of X^0, divided by a^7, is
```
binom(7,0) + binom(7,5)y = 1+21y.
```
It vanishes if y=1 since 22=0 in F_11. The coefficient of X^1, divided by a^6, is
```
binom(7,1) + binom(7,6)y = 7+7y.
```
It vanishes if y=−1. All eleven shifts have a missing coefficient. Thus the stated full-support probability is exactly zero. This argument neither requires calculation of a divisor of any integer nor makes any claim about the algorithms in the source after their probabilistic hypothesis is removed.

## 3. Exact formula for the two-term rows

For any primes p<q with 2≤r<p and any nonzero a, the coefficient of X^s after division by a^(p−s), for 0≤s<r, is
```
P_s(y)=∑_{j≥0, s+j r≤p} binom(p,s+j r) y^j,    y=a^(−r).
```
The subgroup H=(F_q^×)^r of r-th powers has size (q−1)/gcd(r,q−1). The map a↦a^(−r) has the same image and constant fiber size gcd(r,q−1), so y is uniform on H given a≠0. Every binomial coefficient here is a unit since 0≤s+jr≤p<q. Suppose moreover p<2r. For s>p−r there is just one term and it is nonzero, and otherwise the row has exactly two terms with unique root
```
−binom(p,s)/binom(p,s+r) ∈ F_q.
```
Let B be the set of these **distinct** roots which belong to H. For a=0 there is only one nonzero coefficient and r≥2. Hence the exact full-support probability is
```
((q−1)/q)(1−|B|/|H|).
```
For the counterexample, H={1,−1} and B=H. More generally, without p<2r, the combined number of roots excluded from H is at most the sum of the degrees of the P_s, namely p−r+1: all p+1 coefficients have been assigned to r nonempty rows. This gives a lower bound max(0,((q−1)/q)(1−(p−r+1)/|H|)), which can be zero. Neither bound nor formula asserts an infinite family of counterexamples or identifies a large-prime asymptotic.
