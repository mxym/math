# Two cubic obstructions for binary projective three-weight codes

**Theorem.** Neither of the following binary projective linear codes exists:

| length | dimension | allowed nonzero weights |
|---:|---:|:---|
| 56 | 10 | 24, 28, 32 |
| 64 | 10 | 28, 32, 36 |

These two rows are listed as open in Table 1 of M. Kiermaier, S. Kurz, P. Solé, M. Stoll and A. Wassermann, [On strongly walk regular graphs, triple sum sets and their codes](https://doi.org/10.1007/s10623-022-01118-z). The proof is elementary and does not use a classification of codes.

Let the length be n and M be the set of columns of a generator matrix. Projectivity means these columns are distinct and nonzero over the binary field. For messages x in the binary ten-space let w(x) be the weight of the corresponding word and W(x)=n−2w(x) the character sum of M. Every nonprincipal W is in {−8,0,8}. By character orthogonality, ∑ W²=1024n. Hence there are (1024n−n²)/64 messages away from zero with W≠0.

Consider the function

    h(x) = 1 + W(x)/8 mod 2.

At every nonprincipal message it is 1 precisely when W=0. At zero it is 1 precisely for n=64. Thus its weight is

    z = 1023−(1024n−n²)/64 + 1_{n=64},

namely **176** and **64**, respectively. For n=56 the nonprincipal nonzero count is 847 and h(0)=0. For n=64 that count is 960 and h(0)=1.

The function h has binary degree at most three. Indeed w is four-divisible. Its integer multilinear expression has coefficient at a nonempty set I of variables equal to

    (−2)^(|I|−1) times the number of columns meeting every row in I with a 1.

This follows by expanding each binary parity as (1−∏(1−2x_i))/2 on the corresponding rows. Every coefficient is a multiple of four by inclusion-exclusion from the values of w. After division by four the coefficients of degree at least four are even. Since h is w/4 plus a constant modulo two, the assertion follows.

Now every derivative h(x+a)+h(x) has degree at most two and weight at most 2z≤352. A nonzero quadratic-or-lower Boolean function on ten variables with weight at most 352 must have weight 256. To see this, for a polynomial q of degree at most two let R be the radical of its alternating polar form, of even rank r. Squaring the sign sum ∑_x (−1)^q(x) and summing by differences gives

    (∑_x (−1)^q(x))² = 1024 ∑_{a∈R} (−1)^(q(a)+q(0)).

The last exponent is linear on R. Thus the sign sum vanishes or has magnitude 2^(10−r/2). The possible positive weights below 384 consist only of 256.

Finally, summing derivative weights over all 1024 directions gives 2z(1024−z), since every ordered pair of arguments with different values contributes once. For z=64 all derivatives would have weight at most 128, hence zero, a contradiction. For z=176 the sum must be 298496, exceeding 1024·256=262144. This too is impossible.
