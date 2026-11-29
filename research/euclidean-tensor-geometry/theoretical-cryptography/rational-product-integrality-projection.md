# An exact integral projection for rational products

For positive rationals \(x,z\), define
\[
d(x,z)=\log\big(\operatorname{num}(x/z)\operatorname{den}(x/z)\big),
\]
where numerator and denominator are taken in lowest terms. Equivalently, \(d(x,z)=\sum_\ell |v_\ell(x)-v_\ell(z)|\log\ell\) over rational primes \(\ell\). This is a distance on positive rationals; it is not the usual maximum-of-numerator-and-denominator height.

**Theorem.** Suppose a tuple \(x_1,\ldots,x_m\) of positive rationals has product \(n\in\mathbb Z_{>0}\), and let \(c_1,\ldots,c_m\) be positive rational weights. Even if the \(x_i\) are supplied as products of positive integer bases with signed binary exponents, one can find a tuple \(z_1,\ldots,z_m\) of positive integers of product \(n\) minimizing
\[
\sum_{i=1}^m c_i d(x_i,z_i)
\]
and decide whether the minimizer is unique, in deterministic time polynomial in the total bit length of the given representation, the weights, and \(n\). The input bases need not be factored into primes, and the \(x_i\) need not be expanded. In the unweighted case the exact minimum is
\[
2\log\left(\prod_{i=1}^m\operatorname{den}(x_i)\right).
\]

## The finite-place optimization

Work first at one prime, suppressing its positive common weight \(\log\ell\). Set \(v_i=v_\ell(x_i)\), \(e=v_\ell(n)\), and \(u_i=\max(v_i,0)\). The constraints on an integer output are \(w_i=v_\ell(z_i)\geq0\) and \(\sum_iw_i=e\), and the cost is \(\sum_i c_i|v_i-w_i|\).

An optimum never has \(w_i>u_i\). In that case \(\sum_i u_i\ge e\) ensures some \(w_j<u_j\); moving one unit from \(i\) to \(j\) strictly decreases cost at both coordinates. Thus the problem is to remove \(D=\sum_i\max(-v_i,0)\) units from capacities \(u_i\), paying \(c_i\) per unit removed at coordinate \(i\). All negative coordinates are raised to zero and incur a fixed cost independent of these removals. Removing from capacities in increasing weight order is optimal: if a larger weight pays for a removal while smaller-weight capacity remains unused, exchanging one unit decreases cost.

Group the positive capacities by equal weights. Every group that is completely filled or completely empty has unique amounts removed. At most one group is partially filled. A partially filled group has a unique allocation if it contains only one positive capacity. If it has at least two positive capacities, every proposed allocation admits an exchange between two distinct coordinates, one with a unit removed and the other with unused capacity. Indeed, if no such pair of distinct coordinates existed, all positive removals and all unused capacity would have to occur at the same coordinate; every other capacity would then be zero. Such an exchange ties the cost. This gives an exact primewise uniqueness criterion. When all weights are one, the fixed cost is \(D\) and the removal cost is \(D\); summing over primes proves the minimum formula.

## Computing without prime decompositions

Apply the [coprime-base construction of Bernstein](https://cr.yp.to/lineartime/dcba-20040404.pdf) to \(n\) and all the ordinary integer bases in the input, ignoring bases equal to \(1\). Write the resulting pairwise coprime bases as \(B_j>1\). Write \(x_i=\prod_j B_j^{a_{ij}}\) and \(n=\prod_j B_j^{b_j}\), with the exponents obtained by integer linear combinations of the supplied binary exponents. The product promise can also be checked by verifying \(\sum_i a_{ij}=b_j\) for every \(j\).

For any prime \(\ell\mid B_j\), the local inputs \(v_i,e\) are the same vector \((a_{ij},b_j)\) scaled by the positive integer \(v_\ell(B_j)\). The greedy allocation in a fixed order within each tie group commutes with this scaling, since it uses only sums, comparisons, and minima of capacities and deficit. The uniqueness criterion also commutes with scaling; it tests only the positivity of capacities and strict inequalities at the partially filled group. Thus one optimizer and the uniqueness verdict are computable by doing the finite-place calculation once for each \(B_j\), even if that block is composite. The resulting integer tuple is optimal among all integer tuples, not just tuples expressed in the coprime bases, by the primewise lower bounds. In particular the uniqueness verdict accounts for the possibility of different choices at different primes in a composite block.

The arithmetic on input and intermediate exponents is polynomial in their binary lengths. Output exponents for block \(B_j\) are nonnegative and sum to \(b_j\), and each \(z_i\le n\), so the integer outputs can be formed at polynomial bit cost. The calculation uses no numerical comparison of logarithmic sums. Coprime-base construction is the classical input; the optimization and uniqueness test follow from the elementary capacity argument above.

This is a theorem about the projection of a **supplied rational tuple**. The integer \(n\) alone does not supply that tuple or its bases, and the result gives no method for constructing arithmetic data from \(n\) alone.
