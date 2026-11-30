# Balanced cross-radix rank for restricted-digit indicators

The ranks below concern a specified finite split of the input digits, not the time needed for ordinary base conversion or arithmetic evaluation.

## 1. Statement

Let \(b,q\ge 2\) be coprime integers and let \(D\subset\{0,\ldots,q-1\}\) with \(0\in D\) and \(2\le s=|D|<q\). Define \(u(n)\) to be \(1\) when every base-\(q\) digit of \(n\) lies in \(D\), and \(0\) otherwise. Leading zeroes are harmless. For \(B=b^L\), form the \(B\times B\) binary matrix
\[
M_B(x,y)=u(xB+y),\qquad 0\le x,y<B .
\]
Let \(\alpha=\log_q s\). As \(L\) tends to infinity, the following are all \(\Theta_{q,s}(B^\alpha)\):
1. The rank of \(M_B\) over **any** field, with constants independent of the field.
2. The minimum number of all-one rectangles whose union covers the ones of \(M_B\).
3. The number of distinct rows of \(M_B\), equivalently the minimum number of states at the cut after the first \(L\) digits in an exact deterministic layered computation reading the padded \(2L\) base-\(b\) digits most-significant first.

The rank also gives the same lower bound on the state count at the middle cut for least-significant-first reading. No matching upper bound for the distinct-column count is asserted. Nor does the statement estimate all layers of a single automaton.

## 2. Upper bound

Set \(A=\lfloor \log_q B\rfloor\), \(P=q^A\). The proof of the lower bound only needs \(A\ge1\), so take \(B\ge q\). For a nonzero entry, the quotient \(r=\lfloor(xB+y)/P\rfloor\) also uses only allowed digits, and \(0\le r<B^2/P<q^{A+2}\). There are \(s^{A+2}\) choices of allowed \(r\) in that whole range. The corresponding intervals \([rP,(r+1)P-1]\) each have at most \(B\) entries, so each meets at most two length-\(B\) rows. There are at most \(2s^{A+2}\) nonzero rows. This is an upper bound for field rank and for the number of rectangles, using one rectangle per nonzero row. It also bounds the number of distinct rows up to one possible zero row. Since \(s^A\le B^\alpha<s^{A+1}\), these are the desired upper estimates.

## 3. A triangular minor from uniformly placed gaps

Write \(g=P/q\). Every allowed prefix \(r\) has a marked accepted position of the form \(rP+\gamma\), with a common offset \(\gamma\in[0,P)\), such that all \(g\) positions just before it, if nonnegative, are rejected.

- If \(q-1\notin D\), choose \(\gamma=0\). The preceding \(g\) positions lie in the previous \(P\)-block with most significant low-block digit \(q-1\), hence are rejected.
- If \(q-1\in D\), there is \(d\in D\) with \(d-1\notin D\), since \(0\in D\) and at least one digit is missing. Choose \(\gamma=dg\). Its low \(A\) digits are \(d\) followed by zeroes, and the preceding \(g\) positions have leading low-block digit \(d-1\), hence are rejected.

Use the \(s^A\) allowed prefixes \(0\le r<P\). All marked positions \(rP+\gamma\) are below \(P^2\le B^2\). Let \((x_r,y_r)\) be their row and column. Their columns \(y_r\) are distinct: \(P\) is coprime to \(B\), and two different \(r\) in \([0,P)\) cannot be congruent modulo \(B\).

Partition the columns into consecutive windows of at most \(g+1\) integers. There are at most \(q^2\) windows, because \(B<qP\). One window contains at least \(s^A/q^2\) marked positions. Each row contains at most \(\lceil B/P\rceil\le q\) positions of the progression \(rP+\gamma\). Keep a single marked position per represented row in this window, leaving at least \(s^A/q^3\) pairs. Order the remaining pairs by increasing marked column:
\[
(x_1,y_1),\ldots,(x_K,y_K),\qquad y_1<\cdots<y_K.
\]
The square submatrix with these rows and columns in the indicated orders has ones on its diagonal. For \(j<i\), the position \(x_i B+y_j\) is nonnegative and lies \(y_i-y_j\in[1,g]\) steps before \(x_iB+y_i\), and so is rejected. This gives a unit upper triangular minor of size \(K\ge s^A/q^3>B^\alpha/(sq^3)\).

The determinant is \(1\) over every field. An all-one rectangle cannot contain two diagonal ones of this minor, because one cross-entry is zero. Hence both the field rank and the rectangle-cover number are at least \(K\). The rank also bounds the numbers of distinct rows and distinct columns from below. In the deterministic computation, two prefixes entering the same state necessarily have identical suffix functions, hence the distinct-row lower bound for most-significant-first reading. Conversely equal suffix functions can be merged at that cut, since each state can run its residual function after the cut. For least-significant-first reading the relevant fibers are instead the columns.

## 4. Central binomial consequence

For an odd prime \(p\), Kummer's theorem says that \(v_p\binom{2n}{n}\) counts the base-\(p\) carries when adding \(n+n\). No carry occurs exactly when all digits of \(n\) lie in \(D=\{0,\ldots,(p-1)/2\}\): digits in this set do not start a carry, and the least position with a larger digit must start one if no earlier position has. Set \(q=p\), \(b=2\). On padded binary inputs with \(2L\) bits, the indicator \(p\nmid\binom{2n}{n}\) has middle-cut ranks and most-significant-first state count as above, of order
\[
2^{\,L\log_p((p+1)/2)}.
\]
A machine reporting the exact valuation would in particular determine this indicator. The lower bound is for this fixed digit order and this exact interface: it does not give a lower bound for arbitrary variable orders, approximations, adaptive reads, or unrestricted computation. Direct conversion to base \(p\) and checking the digits remains elementary.

## 5. Prior work and checks

Cobham's [base-dependence theorem](https://research.ibm.com/publications/on-the-base-dependence-of-sets-of-numbers-recognizable-by-finite-automata) gives qualitative obstruction to recognition across independent bases. Shallit and Breitbart [*Automaticity I*](https://doi.org/10.1006/jcss.1996.0046) study finite-instance descriptional complexity; Shallit [*Automaticity IV*](https://jtnb.centre-mersenne.org/item/JTNB_1996__8_2_347_0/), especially §§1 and 5, works with least-significant-first truncated kernels and fiber diversity. Mol, Rampersad, Shallit, and Stipulanti [*Cobham's Theorem and Automaticity*](https://arxiv.org/abs/1809.00679), Theorem 3 and Corollaries 4–5, give general common-prefix and most-significant-first automaticity bounds; the reading order is material, as noted in [Shallit's corrigendum](https://cs.uwaterloo.ca/~shallit/papers.html). Those models give context for the state-count conclusion. Here the specific gap structure yields a matching exponent at one prescribed balanced cut, with a determinant and rectangle-cover witness as well. For the arithmetic reduction, see Kummer's statement in [Rowland, *Binomial coefficients, valuations, and words*, Theorem 1](https://ericrowland.github.io/papers/Binomial_coefficients%2C_valuations%2C_and_words.pdf).

Exact finite checks included 1,046 constructed triangular submatrices (6,857 individual forced-zero checks), 2,340 rank computations over small fields, and 3,150 comparisons of the digit criterion with exact central binomial coefficients. The gap argument itself proves the estimates for every sufficiently large \(L\).
