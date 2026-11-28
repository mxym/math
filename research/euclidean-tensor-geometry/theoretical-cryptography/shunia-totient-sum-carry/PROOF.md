# A totient sum with a completely classified carry

## 1. The statement

For integer n≥2 set
$$
 S(n)=\sum_{k=1}^{n-1}\frac{n^{nk-k+1}}{(n^n-1)(n^k-1)},
 \qquad d(n)=\lfloor S(n)\rfloor\bmod n,
$$
with least nonnegative residue. Let φ be Euler's totient. In the pinned Shunia preprint, Conjecture 2 predicts \(d(n)=\varphi(n)-t(n)\), where t(n)=0 if n≡2 or 10 mod 12, and t(n)=1 otherwise.

**Theorem.** The printed identity holds at n=2. For n≥3,
$$
 d(n)=\varphi(n)-1+
 \mathbf1_{\{n\equiv2\bmod4,\ 3\varphi(n)>n\}}.
 \tag{1}
$$
In particular the printed conjecture fails exactly for n≡2 or 10 mod 12 with \(3\varphi(n)\le n\), with smallest failure 770. A noncircular correction for all n≥3 is \(\varphi(n)=2\lceil d(n)/2\rceil\). The separately handled value is \(\varphi(2)=1\).

## 2. The first two Laurent coefficients

Put \(M_k=(n-2)k-(n-1)\). By geometric series, the k-th term evaluated at a real X>1 instead of n as base has the expansion
$$
 \frac{X^{nk-k+1}}{(X^n-1)(X^k-1)}
 =\sum_{u,v\ge0}X^{M_k-nu-kv}.
$$
Here n and k in the exponents are fixed parameters. Absolute convergence holds at X=n. Write \(c_j(k)=\#\{(u,v)\in\mathbb Z_{\ge0}^2:nu+kv=M_k+j\}\) and \(C_j=\sum_k c_j(k)\), for j≥0. At X=n all positive powers contribute an integer multiple of n. Therefore
$$
 d(n)=\left(C_0+\left\lfloor T_n\right\rfloor\right)\bmod n,
 \qquad T_n=\sum_{j\ge1} C_j n^{-j}.
 \tag{2}
$$
The carry here means the floor of the entire negative-power part, not the sum of the separate usual fractional parts. At n=2 the only term is 4/3, and its formal polynomial part is zero. This gives the stated boundary directly.

For every n≥3, \(C_0=\varphi(n)-1\). Indeed \(D=\gcd(n,k)\) must divide \(1\) for \(c_0(k)>0\), since \(M_k=nk-2k-n+1\). At k=1 the target is −1, with no solution. For k≥2 coprime to n, the least nonnegative candidate u obeys \(u+1\equiv n^{-1}\pmod k\), so u≤k−2; there is at most one solution since \(M_k<nk\). If u≤k−3, then \(M_k-nu\ge2n+1-2k>0\). If u=k−2, then k divides n+1; it is a proper divisor since k<n, so \(M_k-nu=n+1-2k\ge0\). In both cases the remaining nonnegative multiple of k gives a solution.

For j=1, a nonempty equation requires \(D\mid2\). When D=1, k=1 gives one solution because the target is zero. For k≥2 the least u obeys \(u+1\equiv2n^{-1}\pmod k\). The only way to have u=k−1 is k=2, which in the coprime case means n is odd, and then \(M_2+1=n-2<n\) gives none. For k>2 and u≤k−3 the remaining target is positive by the previous bound plus one; for u=k−2 the condition k divides n+2 gives \(M_k+1-nu=n+2-2k\ge0\) again. There is at most one solution since \(M_k+1<nk\). Thus the coprime contribution is \(\varphi(n)-1\) for odd n and \(\varphi(n)\) for even n.

For D=2 write n=2N and k=2K, with K<N and \(\gcd(N,K)=1\); N≥2 in the current domain. The equation is
$$
 Nu+Kv=(N-1)(2K-1).
$$
For K=1 there is one solution. For K≥2 the least u obeys \(u+1\equiv N^{-1}\pmod K\), so u≤K−2. Both u and u+K give nonnegative residuals: for u≤K−3 the residual for u+K is at least \(2N-2K+1>0\); for u=K−2 it is \(N+1-2K\ge0\) since K is a proper divisor of N+1. A third candidate would have u≥2K and exceed the target. Counting coprime \(1\le K<N\) gives \(2\varphi(N)-1\) additional solutions. In summary,
$$
 C_1=
 \begin{cases}
 \varphi(n)-1,& n\ \text{odd},\\
 \varphi(n)+2\varphi(n/2)-1,&n\ \text{even},\ n\ge4.
 \end{cases}
 \tag{3}
$$

## 3. Uniform tail bounds

If \(c_j(k)>0\), then \(D=\gcd(n,k)\) divides j+1. The possible values of nu in the interval \([0,M_k+j]\) are spaced by \(nk/D\). For j≥1 this gives
$$
 c_j(k)\le 1+\frac{M_k+j}{nk/D}
       \le D+1+\frac{j-1}{n}
       \le j+2+\frac{j-1}{n},
$$
since \(M_k<nk-1\) and \(D\le k\). The inequality is vacuous if there are no solutions. Summing the geometric tail over k yields, for s≥2,
$$
 B_s:=\sum_{j\ge s} C_jn^{-j}
 \le n^{1-s}\left(s+2+\frac{s-1}{n}+\frac{1+1/n}{n-1}\right).
 \tag{4}
$$
In particular for n≥4 we have \(B_2<5/n\) and \(B_3<6/n^2\). When j=2 the target is strictly below nk, so \(c_2(k)\le D\), where D is either 1 or 3. If 3 does not divide n, this gives \(C_2\le n-1\), and the more precise bound (4) for s=3 gives \(B_2<2/n\) for n≥5: the extra term after \(1/n\) is at most \((4+2/n+(1+1/n)/(n-1))/n^2<1/n\). Without the coprimality restriction \(C_2\le3(n-1)\), giving \(B_2<4/n\) for n≥9 by \(B_3<6/n^2\).

The only small cases needed below follow by exact rational substitution:
$$
 \begin{array}{c|rrrr}
 n&3&4&6&8\\
 \lfloor100T_n\rfloor&68&88&96&94
 \end{array}
$$
One check using only small integers is to sum \(r_k/D_k\) with \(D_k=(n^n-1)(n^k-1)\) and \(r_k=n^{nk-k+1}\bmod D_k\): these are the individual negative-power parts for these four n. For verification of that identification, (3)'s per-k count for j=1 is at most two, and the per-k bound behind (4) at s=2 bounds its total tail by \(2/n+B_2^\ast/(n-1)<1\) for n≥4, where \(B_2^\ast\) denotes the right side of (4). At n=3 the two tails are 27/52 and 35/208. Thus the table requires only multiplying and adding these exact small fractions.

## 4. Determining the carry

For n≥8, (3) gives \(C_1/n\le 3/2-1/n\): for even n use \(\varphi(n)\le n/2\) and \(\varphi(n/2)\le n/2\). Then (4) gives \(T_n<3/2+4/n\le2\). For n between 3 and 7, the cases below give \(T_n<1\), including 3, 4, 6 in the table. Thus the carry is either zero or one throughout n≥3.

- If n is odd and 3 does not divide n, use \(C_1\le n-2\) and \(B_2<2/n\). If odd n≥9 is divisible by 3, we have \(C_1\le2n/3-1\le n-4\) and \(B_2<4/n\). The remaining odd case n=3 is in the table.
- If 4 divides n, then \(\varphi(n)=2\varphi(n/2)\) and \(C_1=2\varphi(n)-1\le n-1\). Strict inequality means \(C_1\le n-5\) since both \(\varphi(n)\) and n/2 are even. Use \(B_2<5/n\). At equality \(\varphi(n)=n/2\), so n is a power of two by the totient product formula. Only odd k can contribute to C₂, one each, so \(B_2\le 1/(2n)+B_3<1/n\) for n≥16. The smaller powers 4, 8 are in the table.
- If n≡2 mod 4 and n≥6, then \(\varphi(n/2)=\varphi(n)\), so \(C_1=3\varphi(n)-1\). If \(3\varphi(n)>n\), the positive difference is even, so \(C_1\ge n+1\) and the carry is one. If \(3\varphi(n)<n\) and 3 does not divide n, then \(C_1\le n-3\) and \(B_2<2/n\). If 3 divides n and the inequality is strict, the difference is at least six, giving \(C_1\le n-7\); use \(B_2<5/n\).
- Finally, in that last congruence class \(3\varphi(n)=n\) forces \(n=2\cdot3^a\) for a≥1: n must be divisible by 3 and the totient product has reached exactly the upper bound supplied by its prime factors 2 and 3. For a≥2 there are \(n/3\) indices of gcd 1 contributing at most once to \(C_2\), and \(\varphi(n/3)=n/9\) of gcd 3 contributing at most three each. Hence \(B_2\le 2/(3n)+B_3<1/n\) for n≥18, while n=6 is in the table.

This proves the carry in (1). There is no final reduction wrap, because \(0\le\varphi(n)-1+\lfloor T_n\rfloor<n\). Since the reduced residues pair under k↔n−k with no fixed point for n≥3, \(\varphi(n)\) is even. Rounding d(n) up to even consequently gives exactly \(\varphi(n)\), without knowing the carry.

## 5. Printed failure set and first failure

A positive carry for n≥3 implies \(n\equiv2\pmod4\) and 3 does not divide n (otherwise \(\varphi(n)\le n/3\)), so it can occur only at n≡2 or 10 mod 12. The printed prescription instead takes the carry to be one throughout those two classes. Including the direct check at n=2, its exact failure set is therefore the one in the theorem.

At n=770, \(\varphi(n)=240\), \(C_1=719\), and (1) returns 239 instead of the predicted 240. If \(2<n<770\) lies in either class, N=n/2 is odd, not divisible by 3, and less than \(5\cdot7\cdot11\). It has at most two distinct prime factors, each at least 5, so \(\varphi(N)/N\ge(1-1/5)(1-1/7)=24/35>2/3\). This forces \(3\varphi(n)>n\) and proves minimality. In fact every \(770j\) with j coprime to 6 also fails, by the same residue conditions and the monotonicity of the totient ratio under divisibility.

The exact identities above still involve a sum of n−1 rational terms and large integer powers. They neither shorten a fixed-length arithmetic term nor give a bit-complexity improvement for totient evaluation or factoring.
