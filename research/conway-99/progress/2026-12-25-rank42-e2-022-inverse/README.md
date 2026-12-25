# Disjoint physical cancellations and a seven-fold common-blank bound for the generated 022

Zhang, Yongxian

On the [actual four-cycle endpoint](https://github.com/mxym/math/commit/a0201f2a3010e54b6a361aba77641ed60f0e9d71), fix the oriented genuine axes u,v with u·v=7 and a genuine 022 w. Count the unordered mutually low triples of common angle-nine roots with
```
r_i·u=r_i·v=9,     r_i·r_j=1 for i≠j,      S:=r_1+r_2+r_3=u+v+w.
```
If none exist there is nothing to prove. The [previous orthogonal-plane bound](https://github.com/mxym/math/commit/a0201f2a3010e54b6a361aba77641ed60f0e9d71) was 20 triples or 13 with a prescribed common blank vertex. The bounds here are **at most eleven**, or **at most seven** when all axes in question vanish on N[x] for a prescribed x. These are upper bounds per fixed parent pair and output, not a claim that any multiplicity or entire endpoint is realized or excluded.

## What a representation must look like on physical sites

Because u−v is a unit 030, u and v agree wherever both nonzero. Write A=Z_u∩Z_v (7 sites), B=Z_u△Z_v (30), O the remaining 62. Each r agrees with both parents on its overlaps. Outside either parent support, low leaves of that parent cannot occupy the same site with the same sign ([low-pair unit proof](https://github.com/mxym/math/commit/1ea9f93211fb56285392e86683bd2ef5300dacec)). At each site of A, the r signs present are the common parent sign and their multiplicity a is 1,2,3: w=S−u−v is unit. Let n_1,n_2,n_3 count these three multiplicities. They depend only on the fixed u,v,w. Set X=sum a and Y=sum binom(a,2) on A.

At a site of B at most one r occurs, aligned with its parent. The number of occupied B sites is 54−2X since the three roots have 54 parent incidences. At a site of O there is either a single r with value w≠0, an opposite-sign pair with w=0 (a *cancellation*), or nothing. All equal-sign pair overlaps of a triple occur in A and all opposite-sign pair overlaps in O. The sum of its three inner products is 3, so the number of cancellation sites in O is C=Y−3. Its singletons on O number H=18+X−2Y, by counting the 66 root incidences. In particular X≥12 and Y≥X−7≥5, so C≥2.

For two distinct representing triples all nine cross products are 8 and they are disjoint as sets of axes, by the previous theorem. **Their cancellation sites are disjoint too.** If y were a cancellation in both, denote the roots with the respective signs there by a_+,a_- and b_+,b_-. Both differences a_+−b_- and b_+−a_- attain +2 at y and have square 28. Their common value is necessarily d_y−s, for the unique extra 123 s, by the [nonunit-028 classification](https://github.com/mxym/math/commit/ba3316cdac81b4405acae1c5889dda0530384fac). In particular a_++a_-=b_++b_-, and subtraction from the fixed S identifies the third roots, impossible. If t triples represent w then tC≤62−H. With a prescribed common blank vertex x, O includes all 15 sites of N[x], unusable by every triple, so tC≤47−H.

## A diagonal bound using the pair and the fixed output

The three differences r_i−S/3 from a triple have Gram 21I−7J, span a real plane, and its orthogonal projector is (1/21) sum_i (r_i−S/3)(r_i−S/3)ᵀ. These planes are mutually orthogonal and orthogonal to L=span(u,v,w). Let
```
Q = Gram(u,v,w) = [[22,7,−2],[7,22,−2],[−2,−2,22]].
```
The projection mass onto L at vertex a is b_aᵀQ⁻¹b_a, with b_a=(u(a),v(a),w(a)). At a site of A having multiplicity 1 or 2, the three centered root coordinates have squared sum 2/3 in every representation, so each plane contributes **2/63** there. The L mass is 13/126 for multiplicity 1 and 22/315 for multiplicity 2. At least one such site exists: multiplicity three on all of A would give H<0. The full −4 projector is E=(3I−A_graph+J/9)/7, with diagonal 4/9. Thus when n_1>0 the number t is at most floor((4/9−13/126)·63/2)=10. When n_1=0 it is at most floor((4/9−22/315)·63/2)=11.

## A common blank rules out the eight-fold critical equality

The 84 remote sites at x are the nonpartner pairs of its fourteen labels, with seven partner pairs. Let B_x be the 14×84 incidence matrix of these two labels and M the 14×14 partner permutation. Let K be the actual adjacency on the 84 remotes. The restriction to neutral −4 fields zero on N[x] is the −4 eigenspace of K on ker B_x. Its orthogonal projector is
```
E^x = (3I−K)(I−B_xᵀ(B_x B_xᵀ)⁻¹B_x)/7.
```
Indeed the space ker B_x is K-invariant and the SRG equation on it is K²=12I−K. Every vector there has zero sum, since 1ᵀB_x=2·1ᵀ. From the label system one has B_x B_xᵀ=11I+J−M, and from the near/remote block of A_graph² one has K B_xᵀ=2J−B_xᵀ−B_xᵀ M. Consequently (4I+M−J)(11I+J−M)⁻¹=3I/8+M/8−J/16. For any remote pair-sites a,y,
```
7 E^x_ay = 3[a=y]−K_ay−3|a∩y|/8−|a∩M y|/8+1/4.
```
The diagonal is exactly 5/14. This computation does not presume the graph has an automorphism permuting the labels.

If n_1>0, at a site a of multiplicity one this cuts the diagonal bound to t≤(5/14−13/126)·63/2=8. At equality the projection onto L and the eight pairwise orthogonal planes exhausts E^x at a. For the difference of two nested orthogonal projectors a zero diagonal forces the entire corresponding row to be zero, hence the row is given by the sum of these projections. Take any remote y outside Z_u∪Z_v∪Z_w. Its L row factor is zero; S(y)=0. For each triple,
```
sum_i (r_i(a)−S(a)/3)(r_i(y)−S(y)/3)
 = sum_i r_i(a)r_i(y)
```
is an integer. It follows that 21 E^x_ay is an integer. Since y≠a, the remote entry formula forces 2−3|a∩y|−|a∩M y| to be divisible by eight. For another nonpartner pair y the first intersection size is 0 or 1 and the second at most 2. The only possible case is |a∩y|=0 and |a∩M y|=2, so y is precisely the one pair formed by the partners of a's two labels. This cannot hold for all such y: at least 84−3·22=18 remote sites are outside the three supports. Hence t≤7.

If n_1=0 write c=n_3, so n_2=7−c. The cancellation and singleton counts reduce to C=4+2c and H=18−3c. Since the cancellations of different triples never reuse a site, t≤floor((29+3c)/(4+2c))≤7. Combining both cases gives the claimed common-blank bound.

Run `python3 -I -B verify.py` for an all-fractions replay of the physical site counts, Gram inverses, projection coefficients and all 84 label pairs. No graph sample, LP solver or floating-point decision is used.
