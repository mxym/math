# A complete Hill hyperplane is impossible at size 118

Author: Zhang, Yongxian.

Suppose a 118-point cap in PG(6,3) exists. By mxym/math
6bdf9d318cfc8b77e4abdde30f68d61b268818d6 every solid has width at
most eight and some hyperplane has width at least 52. Here width means
the number of cap points. **Every hyperplane has width at most 55.**
This does not exclude sizes 52 to 55 for the maximum width.

Indeed, use hillcuts at add49445486c2b428dcb3683525174fd72d747e7
(SHA256 9f2c985acbf8a648aae0a1094cdea02eb31783d338cc789c4ee191a218d8d01d)
for local Hill containment and its cut census. Width cannot exceed
56. At width 56 the hyperplane H carries the complete Hill cap B. Of
the 364 projective normals on H, 252 have a Delta cut of width 20,
56 a Gamma cut of width 20, and 56 a cut of width 11.

Write H as infinity and X for the n=62 affine points outside it,
each with coordinates in F₃⁶. For each nonzero frequency a put

    E(a) = |∑_{x∈X} ω^(a·x)|²,     ω = exp(2πi/3).

Since E(a)=E(−a), sum once per projective normal. Let E20 and E11
be the sums for the two cut widths in B. Parseval, removing the
zero frequency, gives

    E20 + E11 = (729n−n²)/2 = 20,677.

Let D consist of both nonzero representatives of every point of B,
so |D|=112. Its Fourier transform at a with cut width j is
2j−(56−j)=3j−56, hence 4 or −23. No ordered pair x,y in X has
x−y in D: such a pair gives a line with the selected point at
infinity. By finite Fourier inversion,

    0 = 729 ∑_{x,y∈X} 1_D(x−y)
      = 112n² + 8 E20 − 46 E11,
    E20 = [23·20,677−56·62²]/27 = 9,641.

For any width-20 cut the three other hyperplanes in its pencil
all have width at most 43 by 439091f0e39dec87f5ff8bc831d27db9673be92f.
For Delta they have width at most 42: equality at 43 would require
a nine-point solid by c94f2d71dd0e4b50194f9213b4312c035bc2cb29.
Consequently each of the three affine bucket counts n_i for a·x=i
is at most c=22 for Delta and c=23 for Gamma. Since ∑_i ω^i=0,

    E(a) = |∑_i (c−n_i)ω^i|² ≤ (3c−62)²,
    E20 ≤ 252·16 + 56·49 = 6,776,

a contradiction. No Gamma member at width 43 is excluded in this
estimate.
