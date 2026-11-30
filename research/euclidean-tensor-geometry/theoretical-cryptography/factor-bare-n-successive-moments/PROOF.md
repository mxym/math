# Integer block products from successive moment lists

The problem here is to construct a genuine split of a binary integer using a numerical promise, without specifying formulas relating its factors. This is not a general integer factoring theorem.

Fix \(h\ge2\) and \(c\ge1\). Given only \(N\ge2\) of bit length \(L\), a fixed deterministic bit-polynomial rule supplies a polynomial-sized list of positive integers \(A\), each of polynomial bit length. The list may be \(\{1\}\). Set \(B=(L+2)^c\).

**Promise.** There are an \(A\) on the list with \(\gcd(A,N)=1\), an unknown \(r\ge2\), and positive integers \(a_i\ge2,b_i\ge1\) with
\[
 N=\prod_{i=1}^r a_i,\qquad A=\prod_{i=1}^r b_i,\qquad m_i=a_i b_i.
\]
The scaled multiset \((m_i)\) has at most \(h\) distinct values, and, writing \(\mu=r^{-1}\sum_i m_i\),
\[
                 \sum_{i=1}^r |m_i-\mu|^h\le B\mu.                  \tag{1}
\]
Only the list of **possible aggregate multipliers** is computed. The individual \(b_i\) are not in a dictionary; they need not have low rank, be small, or be supplied. Neither the block count nor any of the multiplicities or levels is supplied.

**Theorem.** For each fixed \(h,c\) and list rule, this class is recognized deterministically in time polynomial in \(L\). On membership the algorithm constructs an actual decomposition into the \(a_i\), and hence a proper factor. It also recognizes the subclass admitting a witness with every \(a_i\) prime, and gives the full prime-power decomposition on that subclass. In the general case the \(a_i\) can be composite; no full prime factorization of those blocks is claimed.

The split has two steps. First, the exact product gives short lists of integer power sums through degree \(h-1\), despite neither the sum nor the center being known. Second, for a fixed ordered multiplicity tuple these power sums and the product determine a unique ordered positive real tuple of levels if one exists. Both steps have polynomial bit cost. The result does not prove substantial coverage of unrestricted integers; a counting bound for the unscaled promise is given below.

## 1. A short list of sums

Since \(a_i\ge2\), enumerate \(2\le r\le L\). For a guessed \(A,r\), write \(P=AN\), \(G=P^{1/r}\), \(E=B+L\), and \(K=2^{h+4}E\). We deal separately with any witness with \(\mu\le K\). Then its levels are at most \(r\mu\le LK\); enumerate at most \(h\) distinct integer levels in this range and their positive multiplicities totaling \(r\). There are polynomially many guesses. Verification is described in §4.

Now let the true \(\mu>K\) and write \(d_i=m_i-\mu\). By (1), \(\max |d_i|/\mu\le (B/\mu^{h-1})^{1/h}\le1/2\). For each integer \(2\le j\le h\),
\[
              \sum_i |d_i|^j\le r+B\mu\le E\mu.                    \tag{2}
\]
We split the terms at \(|d_i|=1\) for the first inequality. Define the log deficit
\[
 D=r\log\mu-\log P=-\sum_i\log(1+d_i/\mu)\ge0.
\]
Nonnegativity is AM–GM. The linear terms cancel because \(\sum_i d_i=0\). The power-series remainder for \(|t|\le1/2\) gives \(|-\log(1+t)+t|\le2t^2\), hence \(D\le2E/\mu\). In particular \(\mu^r/P=e^D\) is close to one. Also,
\[
       0\le \sum_i m_i-rG=r\mu(1-e^{-D/r})\le\mu D\le2E .
\]
Thus all required candidate sums \(S=\sum m_i\) lie in the integer interval from
\[
 \lfloor rG\rfloor=\left\lfloor(r^rP)^{1/r}\right\rfloor
\]
to that integer plus \(2E+2\). The floor is computed by exact integer root tests; neither a floating-point comparison nor an oracle is needed. This list has polynomial size.

## 2. Recovering more power sums with only rational arithmetic

For each guessed \(S\) with \(\mu=S/r>K\), set \(R=\mu^r/P-1\), a rational number. Discard a guess if \(R\notin[0,1/2]\). A true witness has \(0\le R\le4E/\mu\le1/2\). Use the rational number
\[
               D_*=\sum_{\ell=1}^{h}(-1)^{\ell+1}R^\ell/\ell .
\]
For a true witness, \(|D_*-D|\le 2(4E/\mu)^{h+1}\), by the series for \(\log(1+R)\).

Let \(T_j=\sum_i m_i^j\) be the integer raw power sums and \(M_j=\sum_i (m_i-\mu)^j\) the centered ones. We know \(T_0=r,T_1=S\) and \(M_1=0\). If \(T_0,\ldots,T_{j-1}\) are available, so are the earlier \(M_k\), and \(M_j-T_j\) is an explicitly known rational number by the binomial theorem. For \(2\le j\le h-1\), define
\[
 \widehat M_j=(-1)^j j\mu^j\left(
           D_*-\sum_{k=2}^{j-1}\frac{(-1)^k M_k}{k\mu^k}\right).     \tag{3}
\]
On a true prefix of moments this differs from \(M_j\) by at most
\[
                   W=2hE+2h(4E)^{h+1}.                          \tag{4}
\]
Indeed the log expansion after order \(j\) has absolute remainder at most \(2\sum_i|d_i|^{j+1}/\mu^{j+1}\le2E/\mu^j\) by (2). The additional error from \(D_*\), after multiplication by \(j\mu^j\), is at most \(2h(4E)^{h+1}\) since \(j\le h-1\) and \(\mu\ge1\). The signs in (3) come from
\(D=\sum_{k\ge2}(-1)^k M_k/(k\mu^k)\), up to the stated remainder.

Subtract the known rational offset \(M_j-T_j\) from (3), and enumerate the integers within \(W+1\) of the result. The true integer is among them. Repeat for \(j=2,\ldots,h-1\); the depth is fixed and each list has polynomial size. Wrong prefixes may yield spurious candidates, all of which will be checked. All denominators arise from powers of the integers \(r,S,P\) with exponents polynomial in \(L\) (in (3), moment order and log truncation themselves are fixed); rational numerator/denominator sizes remain polynomial in \(L\). No analytic log is evaluated by the algorithm.

The exponent \(h\) in (1) controls the number of moments, not the number of blocks. For instance it allows many copies of each of a few arbitrary levels spread on scale \((B\mu/r)^{1/h}\) in an even population; it does not require offsets individually on the scale \(\mu^{1/r}\).

## 3. Ordered level determination

Fix \(d\le h\), positive integers \(e_1,\ldots,e_d\) totaling \(r\), moment data up to order \(d-1\), and a positive product \(P\). Consider the system
\[
 \sum_{i=1}^d e_i x_i^j=T_j\quad(1\le j<d),\qquad
 \prod_{i=1}^d x_i^{e_i}=P,\qquad 0<x_1<\cdots<x_d.         \tag{5}
\]
For \(d=1\), the sole positive value is determined by its power. For \(d\ge2\) the following sign argument proves **global uniqueness**, not just a nonzero Jacobian.

Suppose \(x,y\) are two ordered positive tuples with the same ordered weights and the same data. Let
\[
 F(t)=\sum_i e_i\big(\mathbf 1_{\{x_i\le t\}}-\mathbf 1_{\{y_i\le t\}}\big).
\]
Its sign agrees with the sign of the difference in the numbers of entries passed in the two increasing lists: the difference in weight is a difference of prefix sums of the **same positive weights**. A nonzero excursion of the count difference begins at zero and returns to zero, consuming at least one entry from each list. Simultaneous entries in the two lists do not change that difference. Thus there are at most \(d\) nonzero excursions, and at most \(d-1\) sign changes of \(F\) after zero intervals are ignored.

Integration by parts on an interval in \((0,\infty)\) containing both lists shows
\[
       \int F(t)t^j\,dt=0\quad(0\le j\le d-2),\qquad
       \int F(t)/t\,dt=0 .
\]
The first equalities use the power sums and the second uses equality of the weighted logs (the log of the product in (5)). If \(F\) is not identically zero away from its jumps, place a simple root of a real polynomial \(q(t)\) in each gap where its nonzero sign reverses. Choose the overall sign to match \(F\). Such a polynomial has degree at most \(d-1\), and \(F(t)q(t)/t\) is nonnegative and positive on a nonempty interval. But \(q(t)/t\) lies in the linear span of \(1/t,1,t,\ldots,t^{d-2}\), giving integral zero, a contradiction. If \(F\) vanishes off the jumps, both lists coincide (positivity and increasing order). This proves uniqueness.

There is also a local algebraic view: at distinct nonzero levels, multiplying column \(i\) of the Jacobian of the equalities by \(x_i/e_i\) gives the constant product in the last row and powers of \(x_i\) of degrees \(1,\ldots,d-1\) in the preceding rows, up to nonzero row factors. The resulting Vandermonde determinant is nonzero. This explains isolation, but the global sign argument is what lets the following simple way of deciding integer coordinates work even if other unordered real or complex solutions exist.

## 4. Exact construction and bit time

Enumerate positive compositions \(e_1+\cdots+e_d=r\) into every \(1\le d\le h\), of which there are \(O_h((L+1)^{h-1})\). For each ordered multiplicity tuple and moment prefix, impose the inequalities \(2\le x_1<\cdots<x_d\le P\) in (5). Determine feasibility using the usual deterministic existential theory of the reals in a fixed number of variables. This is an explicitly available algorithm, not an unimplemented oracle: for a fixed dimension and integer polynomial coefficients, its Turing bit complexity is polynomial in the degree and coefficient bit length. The degrees here are at most \(L\) plus a fixed constant, and coefficient bit lengths are polynomial in \(L\).

If there is a solution, it is unique by §3. Determine, independently for each coordinate \(i\), the smallest integer \(u_i\in[2,P]\) for which the same real system plus \(x_i\le u_i\) is feasible. Binary search takes \(O(\log P)\) such fixed-dimensional tests. These values are the ceilings of the coordinates. Substitute the resulting integer vector in (5) and verify all equalities and required inequalities. This accepts the vector precisely when the ordered solution was integer. There is no approximation to an exact comparison of transcendentals.

For an accepted integer tuple, set \(a(x_i)=\gcd(N,x_i)\) and \(b(x_i)=x_i/a(x_i)\). For the true witness these are exactly its unscaled blocks and scaling factors: any prime in \(N\) cannot divide the scale multiplier \(b_i\), since \(b_i\mid A\) and \(\gcd(A,N)=1\). Thus the full \(N\)-part of a scaled block is its block \(a_i\), including multiplicity, and equal scaled levels have equal unscaled blocks. Directly verify
\[
 \prod_i a(x_i)^{e_i}=N,\qquad
 \prod_i b(x_i)^{e_i}=A,\qquad
 a(x_i)\ge2,\qquad
 \sum_i e_i|x_i-\mu|^h\le B\mu .
\]
Compute the mean from the tuple. The last test is exact rational arithmetic. With at least two blocks counting multiplicity, any verified block \(a(x_i)\) is a proper factor. To recognize the prime-block subclass additionally run exact deterministic primality tests on these values. Use the same validations in the small-mean case.

All enumerated indices, moment branching widths, and the number of calls are polynomial in \(L\) because \(h,c\) and the list rule are fixed. Products of exponents at most \(L\) of polynomial-bit integers have polynomial bit length, including failed guesses. The algebraic tests operate in fixed dimension on dense polynomials of degree \(O(L)\), with polynomially many coefficients. Thus the cost is genuinely polynomial in the **binary** input length, independent of the numerical count of the possible individual scalings.

There is a distinct, simpler split certificate without a level bound: if an arbitrary scaled block multiset with product \(P=AN\) has \(\sum_i(m_i-\mu)^2\le B\mu\) and its sum \(S\) has \(1<\gcd(N,S)<N\), §1 with \(h=2\) gives the split just by testing gcds on the sum list. In the small-mean case \(S\le LK\) so that list can be replaced by the whole short interval. This does not recover the blocks when identifiability fails. The main moment theorem does **not** need this sum-gcd condition.

## 5. A distinction example and a coverage limit

For \(h=3\), let \(b\) grow, let \(C\) be an odd positive integer not divisible by \(5\) with \(\log C\asymp b\), and put \(M=2^b C\). Choose \(d\) to be the largest power of \(5\) at most \(M^{1/3}\). Use the synthetic integer
\[
             N=C(M+d)(M+3d),\qquad A=2^b .
\]
The list rule can simply permit \(2^j\) for \(0\le j\le L\). The three scaled values are \(M,M+d,M+3d\). Their centered third absolute moment is \(O(M)\), while the unscaled values include one block exponentially smaller than the others. In particular the promise holds for large \(L\). For large \(b\) the scaled sum \(S=3M+4d\) is coprime to \(N\): its gcd with \(C\) divides \(4d\), with \(M+d\) divides \(d\), and with \(M+3d\) divides \(5d\); in all cases the other integer is coprime to \(d\), and also to the displayed remaining small prime if relevant. Yet the full level reconstruction yields the proper factor \(\gcd(N,M)=C\). This is not merely the sum certificate.

Without scaling (\(A=1\)), the promise has zero natural density. For example uniformly on \(X\le N<2X\) it includes exactly
\[
                         X^{(1+1/h)/2+o(1)}
\]
integers at the exponent scale. For the small-mean case all level and multiplicity tuples have only polynomially many choices. In the other case, the sum bound gives \(\mu\le (2X)^{1/r}+O(B+L)\). For each \(r,d\) and ordered multiplicity tuple there are at most \(X^{1/r+o(1)}\) choices of the smallest level; the other \(d-1\) differ from it by \(\le2(B\mu)^{1/h}\), giving at most \(X^{(1+(d-1)/h)/r+o(1)}\) tuples. Here \(d\le\min(h,r)\), and the exponent is maximized at \(r=2\). The number of choices of counts is only polynomial in \(\log X\). For a matching lower exponent take \(r=d=2\) and \(x\in[\sqrt X,\sqrt{3X/2}]\), \(y=x+s\), \(1\le s\le\lfloor x^{1/h}\rfloor\). For large \(X\) all products lie in \([X,2X)\) and satisfy (1). There are \(X^{(1+1/h)/2+o(1)}\) pairs; any product has at most \(X^{o(1)}\) such pairs by the elementary divisor bound \(\tau(n)=n^{o(1)}\). This count is for the **promised representations**, not a lower bound on any general factoring algorithm. No positive-density result is asserted for the scaled promise.

## Sources and scope

* Cartwright–Field's [refinement of AM–GM](https://doi.org/10.1090/S0002-9939-1978-0476971-2) and Rodin's [sharp variance bounds for the geometric mean](https://arxiv.org/abs/1409.0162) are prior results about the variance and the first moment. The power-series estimate here is elementary and used to recover successive *integer* moment candidates.
* The paper [A generalization of Lehman's method](https://doi.org/10.1007/s11139-024-00959-7) already applies the weighted arithmetic versus geometric mean to the two-level model \(p^r q\). Neither the ordinary Fermat reduction for two equally weighted levels nor that two-level idea is new. The statement here uses arbitrary unscaled blocks, unknown multiplicities, successive recovered moments for \(h\ge3\), and only a list of aggregate multipliers instead of specified individual scalings.
* J. Renegar, [On the computational complexity and geometry of the first-order theory of the reals, Part I](https://www.sciencedirect.com/science/article/pii/S0747717110800033/pdf), Theorem 1.1 (existential decision in the bit model), is the classical exact real-algebraic subroutine used in §4. The applicable number of variables here is bounded before the input.
* This differs from the repository's earlier graph-correspondence and common-parameter promises: the numerical condition here is a bound on the number of distinct scaled values and a centered moment, not a set of algebraic edges, fixed slopes, or a shared parametrized orbit. It also differs from the dyadic output-period promise and does not use it.

The finite replay checks only explicit synthetic moments, positivity and Vandermonde signs, and small products. It is not an implementation for external integers or any generation system. The existence and bit complexity of the real-algebraic decision algorithm are used in the proof, not inferred from the finite replay.
