# At most fifteen paired native 123 axes at a negative edge

Zhang, Yongxian

Continue the [fixed physical edge orthogonality theorem](https://github.com/mxym/math/commit/d2de89bb966d4c2e788d87da508e5239c569de46). The m pairs of original-native signed-unit 123s at the edge uv are represented by orthogonal neutral fields h_i, h_i²=14. Each has values σ/2 at the 24 private boundary stations P and ±1 at only eight far stations, zero at u,v,c. Within P, both private halves induce a perfect matching, joined by a cross matching. Thus P induces disjoint cycles of length divisible by four: while traversing a component, the internal and cross edges alternate, and the number of changes of private half must be even. Write t for the number of vertices of P in components of length four. If 8+s_i is the edge number on the far eight-set of pair i, there are 2(2-s_i) same-sign edges on P. Then
~~~
m(56+t)+20 sum_i s_i <= 864+14t,         m<=15.
~~~
Thus a fixed physical edge accounts for at most **30** true native 123 fields of this kind. If m=15, then 20 sum s_i<=24-t. With at least eight stations in four-cycles every pair must have s_i=0. This is a uniform local cap, not an exclusion of the edge class.

At every starting boundary station take the four consecutive sites x0,x1,x2,x3 in its directed cycle (orient each cycle arbitrarily), with test z=e0-e1+e2-e3. Every neighboring four-site pattern of private halves is a cyclic shift of A,A,B,B, so the signed sum on each private half is zero. For K=3I-A+J/9, (Kz)_(u,v,c)=0. A long-cycle interval therefore has Bessel budget 2 z^tKz=36; a four-cycle interval has budget 40, since its two endpoints are also adjacent with opposite coefficients. In either case sum_i (z·h_i)^2 cannot exceed that budget.

For each axis, a clean four-site interval with no same-sign edge has (z·h_i)^2=4. A sole same-sign edge in the first, middle or last position costs respectively 3,4,3 units from this maximum. If the only other possible pattern of defects occurs (two at the first and last edges), together they cost 4, not more than their two nominal costs. Consecutive same-sign edges cannot occur because the two same-sign graphs are matchings. Summing over starts in a cycle of length n>=8 with d defects gives a lower bound 4n-10d. In a four-cycle d=0 or 2; all intervals have either value 4 or zero respectively, yielding exactly 4n-8d.

Give four-cycle intervals weight 5/4, ordinary intervals weight one. All defects now cost at most 10 each. Summing over the 24 starts yields for each h_i the lower bound 96+t-10(4-2s_i)=56+t+20s_i. The total upper bound is (24-t)*36+(5/4)t*40=864+14t. Since 16(56+t)>864+14t for every t>=0, m<=15.

## Shared nonlinear cost when multiple axes use a far site

If r_f of the eight-point far supports at this one edge contain f, then
~~~
sum_far binom(r_f,2) <= S+E-4m,
sum r_f=8m.
~~~
Here S counts all original-native true 123s, E the subset with a negative edge; hence the left side is also bounded below by balancing 8m hits over the 72 physical far sites. To prove the upper bound, for each pair at f orient the h's to both equal +1 there. Their sum z is one of the distinct native norm-28 lines h_i±h_j, has z(f)=2. Then Y=z-d_f has sum +11 and square 23, because z·d_f=14. It cannot be a negative station (z=d_f-d_w would have square 0,42 or 56). It is signed-unit by original-native classification. Since f is outside the closed neighborhoods of u,v, both coordinates of Y on uv are zero; none of these receipts belongs to the 2m fields on uv. At fixed Y,f one recovers z and the two axes. Two different receipt sites f,g for one Y would give a difference d_f-d_g of the oriented lines. If nonadjacent, their required mutual product would be 7, whereas the even two-axis roots of this orthogonal system have products 0,±14 or ±28. Thus the receipt sites are pairwise adjacent negative sites of Y, at most one site for an unedged field and two if it has a negative edge. This proves the bound, counting all physical far sites even when a line has both double signs. Inventories across different uv were not assumed disjoint.
