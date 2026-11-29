# Finite-difference radix lifting with sparse impulses and buffer slots

## 1. Scope and theorem

Let \(N\ge2\) and \(n=\operatorname{bitlength}(N)\). For an integer base \(b\ge 3\), write \(F_{u,b}\in\mathbb Z_{\ge0}[X]\) for the canonical base-\(b\) digit polynomial of a positive integer \(u\), so \(F_{u,b}(b)=u\) and its coefficients lie in \([0,b-1]\). Neither \(b\) nor \(u\) will be supplied. For a polynomial use \(H(P)=\max_j|[X^j]P|\) and \(\|P\|_1=\sum_j|[X^j]P|\), with zero convention for the zero polynomial.

Fix constants: an integer \(a_0\ge1\) bounding the moderate bases by \(n^{a_0}\), a bound \(k\) on filter sparsity, a bound \(c\) on their exponents and coefficient values (both at most \(n^c\) in absolute value where applicable), a bound \(s\) on the number of impulses per factor, and bounds \(h,t\) on the number and maximum width of exceptional slots. We allow the following \(N\)-computable menus:
\[
  b\in[3,n^{a_0}]\quad\text{or}\quad b=2^j,\quad 2\le j\le n;
\]
two integer filters \(L_1,L_2\ne0\), of at most \(k\) nonzero terms each, with degrees at most \(n^c\), coefficient magnitudes at most \(n^c\), and \(L_i(b)\ne0\). All menus are of polynomial size; constants describe the problem class, not advice accompanying an instance. The same argument works with any polynomial-time enumerable filter menu with these size and height bounds.

For a prospective genuine factorization \(N=uv\), \(u,v>1\), let
\[
 F_1=F_{u,b},\quad F_2=F_{v,b},\quad C=F_1F_2,\quad W=(L_1F_1)(L_2F_2).
\]
The input determines the single integer observation
\[
                             W(b)=L_1(b)L_2(b)N.                              \tag{1}
\]
We use either of two structural promises on this pair and these filters.

1. **Moderate-base impulses.** In a moderate base, \(L_i F_i=R_i+S_i\) with at most \(s\) nonzero coefficients of each \(S_i\), all in positions \(0,\ldots,n+n^c\), and \(\big|[X^j]S_i\big|\le 2kn^{c+a_0}\). Require
\[
                                H(W-S_1S_2)<b/2.                              \tag{2}
\]
If \(S_i\) is literally selected coefficients of \(L_iF_i\), its magnitude bound holds automatically. The \(R_i\)'s need not be supplied or independently reconstructed.
2. **Wide slots.** Beyond the ordinary single-coefficient positions, \(W\) has at most \(h\) disjoint intervals of length \(\ell\) with \(2\le\ell\le t\); at start \(j\) of such an interval, \(\big|[X^j]W\big|<b^\ell/2\) and the other \(\ell-1\) coefficients are zero. Every coefficient outside these intervals has absolute value strictly below \(b/2\). We require \(\max(u,v)\ge b\) if \(b\) is not a moderate base.

**Theorem.** Given \(N\) alone, there is a deterministic polynomial-bit-time algorithm that outputs a proper divisor whenever some genuine factorization and some pair of menu filters satisfy either promise. It can return failure outside its guarantee, and never reports a false divisor. It yields complete prime factorization when \(N\) is semiprime. For general \(N\) the guarantee is only a nontrivial split, not hereditary to the two resulting factors.

The novelty sought here is a structural source of exact recoverability even when the true unfiltered digit convolution has large carries throughout: Section 3 gives an innovation budget for the first promise, Section 4 gives an exponential family and its sharp counting exponent within the stated budget model, and Section 5 gives a buffered source for large radix slots. No population claim about balanced prime pairs or generic integer factoring is made.

## 2. Exact reconstruction and extraction

For an integer modulus \(m\ge3\), use the \(m\) residues in \([-m/2,m/2)\cap\mathbb Z\). In particular a positive midpoint at even modulus is not a second allowed digit. For successive base-\(b\) coefficients \(a_j\) in that range, the residue of the divided evaluation modulo \(b\) recovers \(a_j\); subtract and divide by \(b\). After the last coefficient the quotient is zero. The same induction handles a signed evaluation and the zero polynomial. Restrict the scan to a polynomial length bound and check the final quotient is zero. Since every base-\(b\) digit polynomial of a factor has degree at most \(n-1\), a degree bound \(2(n+n^c)+t\) allows all true observations, including trailing zero guards.

For the moderate promise enumerate the two \(S_i\) separately: their support indices range over the same polynomial length bound, and their nonzero coefficient values are in the given polynomial-size integer interval. For each such pair form the integer
\[
                         L_1(b)L_2(b)N-S_1(b)S_2(b).
\]
At the true pair this is the evaluation of the centered polynomial \(W-S_1S_2\). Decode it coefficientwise by the preceding induction, then restore \(S_1S_2\) as a polynomial. We enumerate at most \(n^{O(s)}\) masks and amplitudes, with constants depending on \(a_0,c,k\), not one independent guess per pair sum. If different impulse pairs collide at the same index their arithmetic sum is already taken in \(S_1S_2\). Subtracting the complete integer contribution *before* decoding eliminates any propagation of carries from the exceptional positions. It does not require a particular carry convention in the original product.

For the wide promise enumerate the starts and widths of the at most \(h\) disjoint intervals. Process positions from zero in order. At an ordinary position the current quotient uses modulus \(b\). At the start of an interval of width \(\ell\), use modulus \(b^\ell\), record the residue only at that start, place zeros in the remaining \(\ell-1\) cells, and divide by \(b^\ell\). At the genuine mask this works because the true start coefficient is a canonical residue and every following coefficient in that interval is zero. The true amplitudes may be exponentially large in \(n\), but we do not enumerate them. All chosen masks number at most \(n^{O(h)}\) when widths and the degree bound are fixed as above. A variable radix is only used after the claimed zero guards; if adjacent freely large coefficients were allowed they could differ by a multiple of \(X-b\) with the same evaluation. No detection of arbitrary guards from the scalar observation is asserted.

After each successful scan, multiply back or insert the reconstructed coefficients as specified and **exactly divide** the proposed \(W\) by the known nonzero polynomial \(L_1L_2\) in \(\mathbb Z[X]\). If the division is not exact, discard. Require the proposed quotient \(C'\) to have nonnegative coefficients and \(C'(b)=N\). A true witness yields exactly \(C=F_1F_2\). The order of division is important: primitive factoring before this division could treat a normalizer value as part of the original unknown factors. We do not assume coprimality of the normalizers with \(N\).

For a nonconstant accepted \(C'\), its content \(c_0\) satisfies \(c_0<N\), simply because \(C'\ge0\) coefficientwise and its positive leading coefficient is at least \(c_0\), occurring at a position of exponent at least one. Compute \(\gcd(c_0,N)\); if greater than 1 it is already proper. Otherwise factor the primitive part over \(\mathbb Z[X]\) by deterministic rational polynomial factorization and try the gcds of the absolute evaluations of the nonconstant irreducible factors with \(N\). At the true quotient with content coprime to \(N\), choose any prime divisor \(p\) of \(u\); its occurrence in \(F_1(b)=u\) cannot come from the content of \(F_1\), which divides \(c_0\). Some primitive irreducible factor of \(F_1\), and hence of \(C'\), evaluates to a multiple of \(p\). Its evaluation also divides \(u\), so that gcd is at most \(u<N\) and is proper. This argument uses Gauss's lemma, not irreducibility of either digit polynomial. It works with repeated factors or with \(\gcd(u,v)>1\).

If the true quotient is constant then \(u,v<b\), so \(N<b^2\); this is permitted only in the moderate case. It can be handled by ordinary trial division in polynomial time, no polynomial factoring claim about that integer content. The algorithm can try this whenever a moderate \(b\) has \(N<b^2\), otherwise discard constant candidates. This also covers tiny inputs. Any divisor is checked directly against \(N\).

For the bit budget, \(\log b=O(n)\); the degrees in all scans, filter exponents, and widened radix exponents are polynomial in \(n\); all reconstructed values and coefficients have polynomial bit length. For example evaluate each sparse filter by integer exponentiation at \(b\); the observation and each guessed or widened chunk have bit length polynomial in \(n\). Exact polynomial long division can reject a nonintegral leading coefficient immediately, and each integral subtraction increases bit length by at most a polynomial amount per step; the degree decreases, so the intermediate bit lengths remain polynomial. Primitive polynomial factorization has polynomial bit cost by Lenstra–Lenstra–Lovász. The outer menus, guesses, and gcds preserve polynomial bit complexity. No callback whose input is a hidden factor is used by the algorithm.

## 3. A natural sufficient innovation budget

Suppose \(L_iF_i=R_i+S_i\), where \(\operatorname{supp}S_i\) is the set of at most \(s\) exceptional coefficients and the remaining innovations satisfy \(H(R_i)\le K_i\). Write \(D_i\) for an upper bound on the number of possible coefficient positions of \(R_i\), for example its full digit-filter degree plus one. The elementary convolution estimate is
\[
 H(W-S_1S_2)
 \le \min(D_1,D_2)K_1K_2+K_1\|S_2\|_1+K_2\|S_1\|_1.                           \tag{3}
\]
Indeed the three terms are \(R_1R_2,R_1S_2,S_1R_2\); the first has at most \(\min(D_1,D_2)\) terms per coefficient, and each mixed term is bounded by its \(\ell^\infty\)-by-\(\ell^1\) convolution inequality. One may use a tighter overlap count if known in the proof of a family. This is a sufficient certificate for (2), not necessary when there is cancellation. The impulse-pair term can overflow by arbitrarily large factors of a centered digit. Its sparsity and exact evaluative correction, not a bound on its l-infinity norm below the radix, is what matters.

In particular \(L_i=1-X\) gives the first difference of the digit stream. A word of length \(d\) with digits \(c_0,\ldots,c_{d-1}\) is sent to coefficients
\[
              c_0,\quad c_j-c_{j-1}\ (1\le j<d),\quad -c_{d-1}.                 \tag{4}
\]
A locally smooth digit word can be nonzero at every position and have many independently chosen innovations while the only large filtered coefficients are two boundary pulses and a bounded number of shocks. Other sparse filters, including \(1-X^a\) for an enumerated lag, and bounded higher differences, have exactly the same input/evaluation proof when their digit innovations satisfy the same budget. This is not a claim that random digit streams or standard prime populations meet that budget.

## 4. The count for balanced absolute-budget sources

Here is a precise size statement for the moderate structural mechanism. Fix a rational \(a>1\), replace the moderate cutoff in this subsection by \(b\le n^a\), and allow the same constant-sparsity filter menus and a fixed number \(s\ge2\) of pulses per factor. Count products of two \(d\)-digit base-\(b\) factors with \(d\) common but unknown. Require that after removing the pulses the innovation bands have positive integer radii \(K_1,K_2\) with
\[
                            d K_1 K_2 < b/2.                                   \tag{5}
\]
For definiteness restrict the count to sources obeying (2) as well, so all counted products are in the guaranteed class. The \(K_i\ge1\) assumption matters: a zero innovation band can instead describe an almost enumerated factor; no sharp count incorporating that different model is asserted.

Let \(A_n\) count distinct such products of bit length \(n\). Then
\[
                 \limsup_{n\to\infty}\frac{\log_2(1+A_n)}{n}
                                 =\frac12-\frac{1}{2a}.                        \tag{6}
\]
This is a count of a particular balanced budget source, not an upper bound on all identities (2) obtainable through cancellation, nor on all integers for which the algorithm might happen to split.

For the upper bound, fix \(b,d,L_1,L_2,K_1,K_2\). For a given nonzero filter \(L\), write \(r=\operatorname{ord}_X L\), \(L=X^r L_0\), \(L_0(0)\ne0\). The coefficients of \(LF\) in positions \(r,\ldots,r+d-1\) determine the \(d\) original digits in order, since at successive positions the new digit has multiplier \(L_0(0)\). In each of these \(d\) positions there are at most \(2K_i+1\) possibilities except at a constant number of pulses, where the actual filtered coefficient lies in a polynomially bounded integer interval. If a pulse is used as a summand instead of literally selected, the same estimate follows directly from \(H(L_i F_i)\le kn^c(b-1)\). Thus the number of possible pairs is at most
\[
                 n^{O(1)}\big((2K_1+1)(2K_2+1)\big)^d
                           \le n^{O(1)}(9b/(2d))^d .
\]
The outer possibilities for \(b,d\) and the filters are polynomial, as are the radii because (5) and positivity imply each \(K_i\le b\). For any such \(n\)-bit product,
\[
                2(d-1)\log_2b\le\log_2(uv)< 2d\log_2 b,\quad
                n-1\le\log_2(uv)<n.
\]
In particular \(d\log_2 b\le n/2+\log_2 b\) and \(d>(n-1)/(2a\log_2n)\). Also (5) gives \(b>2d\), so \(\log b\ge \log n-O(\log\log n)\) and \(d=O(n/\log n)\). Consequently
\[
 \log_2\big(n^{O(1)}(9b/(2d))^d\big)
     \le n/2-d\log_2d+O(d+\log n)
     \le (1/2-1/(2a)+o(1))n .
\]
Counting distinct products can only decrease the bound.

For the lower bound, let \(d\to\infty\), set \(K=\lfloor d^{(a-1)/2}\rfloor\), and choose a prime \(p\) between \(8192\lceil d^a\rceil\) and twice that number (Bertrand), with \(b=p+1\). Write \(A=\lfloor b/(128K)\rfloor\). Independently choose each of the \(d-1\) successive increments of each stream in \([-K,K]\cap\mathbb Z\). For the first stream start at \(A\) or \(A+1\); for the second start at \(2A\) or \(2A+1\). In each case choose a start for which the digit sum is not zero mod \(p\). This is possible since increasing the start by 1 increases the total digit sum by \(d\), not divisible by \(p\). The integer value of the digits is congruent to their digit sum modulo \(p=b-1\), so the normalizer is not giving a trivial common gcd on any of these examples.

For sufficiently large \(d\), \(dK\le A/32\); all digits lie within \([A/2,3A]\subset[1,b-1]\). The normalized streams have only their two endpoints as impulses, each within magnitude \(3A\). Applying (3) with interior length at most \(d\) gives
\[
 d K^2+12A K\ \le\ b/8192+3b/32\ < b/2 .
\]
The amplitudes are moderate, and \(b\le n^a\) for large \(d\) since \(n\) grows as \(2d\log_2 b\). In the unfiltered product every column has a summand at least \(A^2/4\). Since \(b/K^2\) grows on the order of \(d\), \(A^2/(4b)\to\infty\). All unfiltered columns are above the centered radix range, not just a few. The \(d\) digits of both factors are nonzero throughout; increments can vary independently and there is no promise that either factor is an enumerably specified sparse polynomial.

Different increment lists give different words. Thus there are at least \((2K+1)^{2(d-1)}\) ordered pairs. Their products have only \(O(1)\) different bit lengths for fixed \(d\), because the leading digit in each factor lies between constant multiples of \(A\) and the lower digits are bounded by \(b-1\); each value is between fixed multiples of \(A b^{d-1}\). Also \(n=2d\log_2 b+O(\log b)\). The number of ordered pairs producing any given \(N\) is at most its divisor count, which is \(2^{o(n)}\) uniformly in \(N\) (split primes below a fixed threshold, and for the rest use \(e+1\le2^e\le p^{\epsilon e}\) for \(p\) sufficiently large). Pigeonholing bit lengths therefore gives
\[
                \log_2 A_n\ge 2(d-1)\log_2(2K+1)-o(n)
                  =(1/2-1/(2a)-o(1))n
\]
along an unbounded sequence. This proves (6); no claim is made that either factor is prime in this large constructed population.

## 5. Buffered large bases with unguessed amplitudes

A distinct useful source of wide slots also follows from the first difference. Fix \(0<\theta<1/2\), use \(d\) tending to infinity through powers of two, and \(b=2^d\). Put \(K=\lfloor b^\theta\rfloor\), \(A=\lfloor b/(128K)\rfloor\), and restrict the small innovations only in their positions:
\[
                 J=\{2,\ldots,\lfloor d/2\rfloor\},\qquad
                 c_j-c_{j-1}\in[-K,K]\ (j\in J),\qquad
                 c_j-c_{j-1}=0\ (j\notin J).
\]
These choices remain independent on \(J\) for both factors. Start both streams in \([A,2A]\). For large \(d\), \(dK=o(A)\) and all digits are within \([A/2,3A]\). The same (3) bound is \(dK^2+12AK<b/2\). Further, the two endpoint-support sets are both \(\{0,d\}\), so the support of their product is contained in \(\{0,d,2d\}\). The positions immediately after them, \(1,d+1,2d+1\), are **entirely zero** in \(W\): \(J+J\subset[4,d]\), and \(\{0,d\}+J\) contains none of those guard positions. Thus use three intervals of width two, with starts \(0,d,2d\). Their start coefficients are bounded by \(18A^2+b/2<b^2/2\) for large \(d\). All other ordinary coefficients are in the centered range. No high amplitude is enumerated. For this family \(n=2d\log_2 b+O(\log b)\), \(b\) is superpolynomial in \(n\), and the decoder still runs in polynomial bit time. The unfiltered large carry conclusion remains true since \(A^2/b\) tends to infinity. The family has at least \((2K+1)^{2|J|}\) genuine ordered pairs before any multiplicity deduplication, not a fixed short list of digit words.

If desired, each increment list also has starts coprime to the observable normalizer \((b-1)^2\). To see this, as the starting digit changes by \(s\), the digit sum changes by \(ds\); \(d\) is a power of two and \(m=b-1\) is odd. By inclusion–exclusion, in an interval of \(H\) consecutive starts the number having that linear digit sum coprime to \(m\) is \(H\varphi(m)/m+O(2^{\omega(m)})\), since each squarefree divisor imposes one residue class. Here \(2^{\omega(m)}=m^{o(1)}\) by the elementary bound that the product of \(j\) distinct primes is at least \((j+1)!\), and \(\varphi(m)/m\ge2^{-\omega(m)}\). With \(H\) of order \(A\), the main term is positive and dominates the error. This is elementary modular avoidance, not a claim about primes in the digit family. Irrespective of coprimality, the decoder always exactly divides out its chosen filters.

## 6. What is and is not new

Signed Kronecker unpacking, exact polynomial division, deterministic factoring of a primitive integer polynomial, and gcd extraction from a true evaluated product are classical. The content caveat cannot be dropped for an unrestricted base with both unknown factors shorter than a single base digit. This result instead uses a polynomially enumerable observable normalization with a sufficient discrete-innovation source, then reconstructs despite arbitrary carries above the regular digit width at the designated terms. The impulse and guarded-window variants remove, respectively, a guessed per-column carry path and enumeration of large amplitudes. Neither gives a generic source of low innovations, a claim of efficient factorization of arbitrary integers, or a no-auxiliary theorem beyond the stated structural range. The prime fixtures are fixed arithmetic illustrations only.
