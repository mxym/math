# Three-prime multiplier systems up to a trillion, at arbitrary centers

**Computational Theorem 19.** Let $2\le h\le10^{12}$ be even. There is no set $P$ of three distinct odd primes such that all prime factors of $hp+1$ belong to $P$ for each $p\in P$. Thus the explicit six-label pairing of [Theorem 14](FourRowBalance.md) with such a multiplier is impossible at **every** center $N$. This exclusion uses no height conjecture. Inferring that an arbitrary component must take that paired form still requires the hypotheses of the structural theorem.

Set $B=10^{12}$. The [search](three_multipliers.cpp) uses integer arithmetic throughout. Its [log](three_multipliers_12.txt) records trials with multiplicity. There is no need to deduplicate a candidate found from different exponents.

## 1. An unconditional inequality

Use [§1 of the three-prime argument](ThreeMultipliers.md#1-a-forced-system-of-three-equations), including the published two-label theorem. We have three odd primes $u,v,c$, $c>\max(u,v)$ and
$$
              hu+1=v^e c^f,\quad hv+1=u^g,\quad hc+1=u^i v^j,          \tag{1}
$$
with $f,g\ge1$, $e,i,j\ge0$. Since $hu+1<u^{g+1}$, $f\le g$.

**Claim.** Necessarily $v<h$, without a bound on $h$.

Suppose $h\le v$. For $g=1$, $u=hv+1$ and $f=1$. The elementary start of [§5](ThreeMultipliers.md#5-first-power-g-equal-to-one) gives $v^e<h$, $i=0$, $v-1\mid h$. Hence $h=v-1$, $e=0$, giving $hc+1=h^2u+h+1\equiv1\bmod v$, impossible.

For $g\ge2$, $u^2\le hv+1\le v^2+1$ forces $u<v$. So $hu+1<v^2$ gives $e=0$, $f=1$. Then $hc+1=h^2u+h+1<v^3$ since $u\le v-2$. Hence $j\le2$. This is exactly (7) of [§4](ThreeMultipliers.md#4-first-power-g-at-least-two), and the contradictions for $j=0,1,2$ there use only $g\ge2$, $u<v$, $c=hu+1$ and (1). This proves the claim.

## 2. Reconstructing one label by integer roots

Write
$$
       m=e+fj+f+1,\qquad n=g(f+1)+1-fi.
$$
The identity from (1) reads
$$
              \frac{v^m}{u^n}
           =\frac{(1+1/(hu))(1+1/(hc))^f}{(1+1/(hv))^{f+1}}.         \tag{2}
$$
Since $m\ge f+1$, taking an $m$-th root yields
$$
             \frac{v}{1+1/(hu)}\le u^{n/m}\le v(1+1/(hv)).
$$
Both endpoints differ from $v$ by less than 1, since $v<h$ and $u\ge3$. In particular $n>0$. Thus $v$ is the unique odd integer among $\lfloor\sqrt[m]{u^n}\rfloor$ and its successor. In the exact-root case a solution must equal the root. Keeping its odd successor if the root is even only enlarges the search. Also $u<v$ implies $n>m$, and $u>v$ implies $n<m$, since $u,v$ are distinct odd integers.

For any recovered pair we check $h=(u^g-1)/v$ for integrality, evenness and $v<h\le B$. From $hu+1$ remove all factors $v$, giving the required $c^f$. Try every exact integer root with $1\le f\le g$, retaining only $c>\max(u,v)$. Remove all factors $u,v$ from $hc+1$. The remaining integer must be 1. No reconstructed label needs to pass a primality test for these necessary conditions.

## 3. The linear row, g = 1

Here $v-1\mid h$, $v^e<h$, $i=0$ and
$$
                   (u-1)^3<v^m<u^3,\qquad u=hv+1
$$
by the elementary part of [§5](ThreeMultipliers.md#5-first-power-g-equal-to-one). Therefore $m>6$ and each $m$ with $v^m<(Bv+1)^3$ gives at most one possible $u$, namely $\lfloor\sqrt[3]{v^m}\rfloor+1$.

It suffices to enumerate $v\le2\,000\,000$. Indeed if $m\ge9$ then $v^6<(B+1)^3$. For the two smaller possibilities put $k=h/(v-1)>1$. The equality $v^{j+e}=h^3v+h^2+h+v^e$ gives $v\mid k^2-k+1$ for $e=0$, and $v\mid k-1$ otherwise. Thus $k>\sqrt v$ in either case. For $m=7$ we get
$$
                      (v-1)\sqrt v<h<v^{4/3},
$$
impossible for $v\ge64$. For $m=8$ and $e>0$, $k\ge v+1$ gives $h\ge v^2-1>v^{5/3}$, again impossible. For $m=8$ and $e=0$, $j=6$ so $hc+1$ is a square, which is impossible since $c>u=hv+1>h+2$ and $c$ is prime.

## 4. The quadratic row, g = 2

Here $v\mid u^2-1$ gives $v<u$. Write $u=kv+s$ with $s=\pm1$ and $k\ge2$ even. We have $h=k(kv+2s)\ge k^2v/2$. If $e>0$, reducing $hu+1$ modulo $v$ gives $v\mid2k+1$. Otherwise $i=0$, since $i>0$ would give $c\equiv v\bmod u$ and $v^f\equiv1\bmod u$, impossible for $f=1,2$ and $v<u$. Hence $v-1\mid h$ and $v-1\mid k(k+2s)$. Unless $k=2,s=-1$, this gives $v\le(k+1)^2$. In the exceptional case, $h\equiv-4$, $c^f\equiv5$, $4c\equiv1\bmod v$, so $v\mid 5\cdot4^f-1$ and $v\le79$.

Thus $v\le3\,000\,000$, since otherwise $k^2\le2B/v<666667$ contradicts the preceding bounds. Test each such prime $v$ and $1\le n\le7$ since $f\le2$. By (2) the quotient is less than 2. Hence $m\ge2$ need only be tried while $v^{2m}\le4(Bv+1)^n$.

In this branch recover $u$ from $v$, reversing the root in §2. From (2),
$$
           (1+1/(hv))^{-3}\le v^{m/n}/u\le(1+1/(hu))^3 .
$$
The possible shortfall of $v^{m/n}$ from $u$ is at most $3u/(u^2-1)<1$ since $u\ge5$. Its possible excess is at most $3/h+3/(h^2u)+1/(h^3u^2)<1$ since $h\ge4$. The same two consecutive integers therefore suffice.

## 5. All larger exponents

Now $u^g=hv+1\le B^2$, so enumerate $u\le10^8$. For $u\le10^6$ take all $g\ge3$ up to $u^g\le B^2$, all $1\le f\le g$, and all $i\ge0$ with $n=g(f+1)+1-fi>0$. For coincident $n$ use the smallest lower bound $m\ge f+1$. Put
$$
                    l=\max(2,\lfloor(u^g-1)/B\rfloor-1).
$$
Since $u^{n/m}>v-1\ge l$, try every $m$ from the lower bound while $l^m<u^n$, skipping $m=n$. Use the reconstruction of §2.

For $u>10^6$ we have $g=3$ and $v>u$, since otherwise $u^3<h u\le Bu$. Now $e+f\le2$ by $hu+1<u^3$. The prime $v$ divides $u^2+u+1$, and $k=(u^2+u+1)/v$ is odd and $<u$. If $i>0$ then $c\equiv v\bmod u$ implies $v^{e+f}\equiv1\bmod u$. This gives $v\equiv\pm1\bmod u$, so $k\equiv\pm1\bmod u$. The only possibility is $k=1$, since $u-1$ is even. But then $h=u-1<v$, impossible. Thus $i=0$, $j\ge2$ by $hc+1>v$, and the only required intervals are
$$
            n=7,\quad 4\le m<7;\qquad n=10,\quad 7\le m<10.
$$

## 6. Verification

The three ranges tested 395,446, 6,930,968 and 44,938,471 root intervals respectively. The last support test was reached 15, 414 and 856,865 times. No candidate survived. Integer powers, roots and division of large values all use GMP. Loop counters fit a 64-bit unsigned word. For example $g\le50$, $n\le2551$ and in §5 $2^m<u^n$ implies $m<70000$. Sieve indices never exceed $10^8$ before multiplication.

An [independent Python replay](check_three_multipliers.py) uses a byte sieve and Python integers. It takes initial roots from gmpy2 and checks **both** inequalities $r^m\le A<(r+1)^m$ using Python integer powers for each of them. It compares all counts with the logs. It shares the stated mathematical reductions. The optional linear checks inspect the margins of Theorem 18 with Z3 over the rationals. They do not prove the external height theorem.

From this directory with C++17, GMP including gmpxx, Python 3.9+, gmpy2 and optionally z3-solver, run

```sh
work=$(mktemp -d)
clang++ -std=c++17 -O3 three_multipliers.cpp -o "$work/three" $(pkg-config --cflags --libs gmpxx)
"$work/three" 1000 > "$work/small"
"$work/three" > "$work/full"
cmp "$work/small" three_multipliers_1000.txt
cmp "$work/full" three_multipliers_12.txt
python3 -B -O check_three_multipliers.py --full --margins
```

For a shorter run omit `--full` to replay only the small log. The bound here concerns $h$. A result with a bound on $N$ would be a different assertion.
