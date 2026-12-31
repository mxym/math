# At thirteen splits a genuine 026 must have two edges on each shore

Zhang, Yongxian

Assume rank 38, without palette restrictions. In the [thirteen-split theorem](../2026-12-31-neutral026-thirteen-splits/) replace the five bounds by **12,12,13,12,2** for shore edge counts e=0,1,2,3,4. In particular only e=2 could reach thirteen; this does not assert that thirteen is feasible there.

Use the preceding notation and take n=13. Write b for the number of red pairs (absolute doubled midpoint product seven) and y for the number with absolute doubled product one, i.e. (22,24,26) boxes at this owner. Necessarily
~~~
 8b−y ≥ 91 for e=0;  ≥90 for e=1;  ≥63 for e=2.
~~~
In particular an owner with thirteen splits requires at least eight red pairs. If both of its two-edge shores are matchings the last lower bound is 65.

## More precise energy

On each of the y pairs we have |z+w|=2; the maximum of 3zw+z+w is 5, not 21. Also each of the 26 ownership columns has odd sum, so their squared sums total at least 26. Thus counting the two orders separately gives
~~~
 3 C ≤ 3·169n + 21n(n−1) + 26n − 26 + 256b − 128K − 32y.
~~~
The height test and the lower bound for C are unchanged except for using stacks of odd numbers from −13 to 13 instead of even numbers. Minimize the following expression over the necessary height data, then divide by 32 and round upward:
~~~
 3 C_lower − 507n − 21n(n−1) − 26n + 26 + 128K.
~~~
For (e,u,v)=(0,−,−), (1,10,10), (2,10,10), (2,10,11), (2,11,11) the resulting lower bounds on 8b−y are 91,90,65,63,63.

## The red graph forces too many product-one pairs

The previous proof gives b≤13; every connected component is a path (possibly an isolated vertex), a three-leaf star, an isolated triangle or a cycle of length at least five. On every simple red path of length two outside a triangle, or length three, the endpoints contribute to y. A path on r vertices therefore costs at least max(r−2,0)+max(r−3,0); the same formula gives three at r=4 for a star, using the three leaf pairs. Cycles of orders five and six cost at least five and nine internal pairs, respectively, and a cycle of order s≥7 costs at least 2s.

**Two isolated triangles cost at least two additional pairs across them.** Orient each triangle to have all doubled products −7 (switch the common center in the star calculation). Each sum of two midpoints in it is an ordinary 016. Form the 3-by-3 matrix X of doubled products across the triangles. All entries are ±1 or ±3, and every 2-by-2 rectangle has sum in 0, ±2, ±4, ±8 by taking the product of the two 016s. A coincidence is impossible since the absolute product is at most six. With at most one entry of absolute value one, 72 matrices pass these rectangles. For all of them det(4I−XᵀX) is 3 modulo seven. But twice the Gram on the six points has diagonal blocks 2I modulo seven, so its determinant is this same expression. Rank six is impossible in the five-dimensional perpendicular to the owner.

**A five-cycle costs at least eight extra pairs.** Orient its vertices successively along four edges of doubled product +7. The last edge is positive too: the two path arcs between vertices at distance two require doubled product −1 when oriented along either arc, so the sign products along the arcs agree. Twice the Gram modulo seven is now the Laplacian of a five-cycle on the distance-two pairs: its diagonal is two, all row sums vanish and a four-by-four principal minor is five. The five residues cannot be independent, since otherwise they would span the nondegenerate five-dimensional perpendicular. Their dependence is therefore the sum of the five vertices. For each of the eight outside splits the sum of the five doubled products vanishes modulo seven. Five numbers ±3 cannot do this, so at least one has magnitude one. We charge this across just one chosen five-cycle; no edge is charged twice.

If b≤11 then 8b−y≤88. At b=12 the component list consists of cycles and exactly one tree. At b=13 there are only cycles. Enumerating the integer partitions of thirteen consistent with these alternatives, the above separate costs require y≥9 or y≥16, respectively. Thus 8b−y≤88 in every case. This contradicts both of the first two shore cases.

Run `python3 -IB verify.py` in a complete checkout, or pass the preceding thirteen-split verify.py as one argument. It checks the source digest, uses that source's cost functions with the odd entry grid and altered elementary bracketing, and checks the triangle and cycle calculations independently. Only the Python standard library is needed.
