# Mixed physical Sidon wedges price both all short exchanges and the non-7/8 population

Zhang, Yongxian

In a hypothetical rank-38 graph let B be the total genuine 337 population and H the number of actual bad 337s (equivalently 026s equipped with their indicated negative three-path, **not** all 026s). Each 337 occurs in exactly one of 4158 positive nonedge fibers. Write N for the number of distinct unordered within-fiber pairs at radius at most 18, and Q=N−E7−E8 for its genuinely different subpopulation at radii 9 through 18. In the tables, each triple (a,c,k) with denominator d means **dN ≥ aB+cH−4158k**, respectively **dQ ≥ aB+cH−4158k**. The first column is unconditional; j=10 requires no true 018 and j=11 additionally no true 020. Rows are alternatives, not quantities to add.

|j|all shorts: (d;a,c,k)|non-7/8 shorts: (d;a,c,k)|
|---|---|---|
|9|(5;4,15,208), (4;5,14,244)|(5;1,9,123), (4;2,9,156), (4;1,6,86)|
|10|(15;13,40,564), (4;5,14,240)|(9;2,17,237), (2;1,5,86)|
|11|(1;1,3,44), (2;3,8,146)|(4;1,8,114), (2;1,5,85)|

At an illustrative B=90000,H=60000 the pairs of lower bounds (N,Q) are (79028,23714), (81660,23840) and (87048,23997). At B=100000,H=75000 they are (133862,56588), (138020,58706) and (146466,60785). Neither population is asserted feasible. At B=50000,H=20000 or B=85000,H=0 these new supports do not improve the existing price; they should not be used as an exclusion in the small-H region.

## Mixed two-step account at an actual root

Fix a root, or any subfamily with that root. Write m,b,g=m−b for its total, bad and good counts, n,q for its actual short and noncheap pair counts, c=n−q for its cheap edges, p for the radius-seven ones. Let T(x,k) be the convex balanced lower bound on sum of binomial pairs in k bins. Set T(0,0)=0 and regard positive loads with zero bins as forbidden. The [all-rank physical Sidon theorem](https://github.com/mxym/math/commit/68c894405e364862f64083233f6c5e1167f6a1a1) and [two-step geometry](https://github.com/mxym/math/commit/ab88ceb44b107daa71866eef349b4fce9bfa4a1b) yield the following **simultaneous** count. At least
~~~
 w=T(2p,g)
~~~
different noncheap pairs are endpoints of seven-seven wedges: both ends of every seven-switch are good, its remote radius is 10,12 or 13, and two middles would require two disjoint Fano supports, impossible. Among all cheap two-step walks at least
~~~
 y=max(0,T(2c,m)−q)
~~~
different noncheap pairs have two middles. A noncheap pair has at most two middles by Sidon; a used double has width 15 or 16, and **only 16** if p=0. Thus w and y pay from *disjoint* real populations, w+y≤q. Also 4c²≤3mn. The actual deficit sum(19−r) over all within-fiber pairs is at least D=−L(m,b), where L is the [physical four-region bound](https://github.com/mxym/math/commit/90192cc1292fc874d2fc74e13051d9da7da40d02). Long pairs contribute nonpositively. Its short contribution is at most
~~~
 (19−j)q + 11c + p − (t−j)w − (v−j)y ,
 t=10 for j=9,10 and 12 for j=11;    v=15 for p>0 and 16 for p=0.
~~~
Indeed a true same-root exchange of radius 9/10 produces a true signed-unit 018/020 difference. We use only necessary conditions on integer p,c and do not equate two walks with two exchanges.

For the all-short price at (m,b), test the largest n violating dn≥am+cb−k. The test is monotone in n: at fixed c,p increasing n lowers y and increases the right side. For the noncheap price analogously test the largest q violating its line, keeping c,p and increasing n=q+c. The earlier cheap triangle bound gives c≤q+floor(m/2), independently of Sidon. The test retains the pointwise [bad-only and cheap traffic rows](https://github.com/mxym/math/commit/ab88ceb44b107daa71866eef349b4fce9bfa4a1b), [10-bad subset count](https://github.com/mxym/math/commit/6b70da609a490a363bafccf9ec98bf0fa9c12728), [mixed fifteen sampling and four local support rows](https://github.com/mxym/math/commit/69fc4561e9a037571cdf180822ddddd2bd24cd19) and the [whole-rank 8-for-11 row](https://github.com/mxym/math/commit/a50b041aa7a2253bdd49ec5bc718e6e24c953869). Each one applies to every physical selected family, not solely to global sums. The reported `baseline intercept` is the finite-range comparison with exactly these listed pointwise lower terms, not all previously possible pooling.

## The unbounded integer tail

For m≤63 the checker tests every b directly. For m≥64, replace each balanced binomial expression T(n,k) by (n²/k−n)/2 in D and take the unconstrained real minimum over the first aggregate x. It occurs at x=(36m+14b)/13, giving
~~~
  D ≥ (7/260)(14m²+8mb+29b²) − 19m/2 .
~~~
In particular 12n≥D, and 24q+6m≥D since n=c+q≤2q+m/2. For each linear support multiply by 260d and subtract the desired linear expression. The result is increasing in m≥64 at fixed b≥0. At m=64 its quadratic in b is positive semidefinite even with unrestricted real b, by the exact discriminant test. This covers every larger population; neither an LP tolerance nor an arbitrary candidate-size cutoff is used.

## A physical noncheap bad-only cap, including scarce receipt inventories

On the b bads at one root consider the graph with just its noncheap edges. Every independent set in it has cheap short graph of maximum degree one: two meeting cheap edges give a noncheap wedge diagonal among the same selected vertices. Ten bads cannot have only a matching (they require at least six shorts). Thus this noncheap graph has independence at most nine. Complement Turán gives Qbb,P≥T(b,9), hence globally Qbb≥T(H,9·4158), in particular Qbb≥H−37422. At H=42106 this forces 4684 distinct bad–bad noncheap pairs regardless of B. Under the hypotheses forcing five edges among every nine in the [nine-bad receipt classification](https://github.com/mxym/math/commit/6de843fbb9a174fff36a12a4ca278c259b2c9ded) one may instead use eight bins.

More precisely define K9 to count roots with an independent nine for this noncheap bad graph. It necessarily has four cheap edges, all genuine eights, and is a special case of the genuine nine/four receipt theorem. With u,v the actual 335,333 stocks,
~~~
 Qbb≥T(H,8·4158+K9),    4K9≤E8,    8K9≤680u,
 12K9≤680u+1089v,       4K9≤binom(u,3)+binom(u,2)v .
~~~
Use nine slots only at the K9 actual roots, and eight elsewhere; pool all slots by convexity. Choose one witness per such root; its four physical E8 edges cannot recur at any other root. In the complete absence of genuine 230 or 016 there are no such witnesses. These are necessary prices, not assertions of an open branch closing.

## Physical inverse for a fixed 8+8 wedge diagonal, across all roots

Let h be an unoriented genuine difference of remote endpoints of an 8+8 wedge at any physical root. Binary Sidon on actual 016 supports determines its two distinct physical line supports from supp(h). Each supports only one signed line up to sign. The unordered oriented choices f,g with h=f+g are therefore unique up to changing h's overall sign: the two supports differ and neither contains the other, so an exclusive site for each fixes the orientations. Fix a canonical choice of which f to use.

For an actual 230 midpoint color z of the wedge's f-edge, the pair (z, unoriented f) determines that actual 337 edge *globally*: the oriented-016 to 127 correspondence reconstructs its two ends from z, as in the [published actual-color theorem](https://github.com/mxym/math/commit/68c894405e364862f64083233f6c5e1167f6a1a1). Orient this edge a to a+f. A wedge of diagonal h using this edge has its other endpoint either at a−g or a+f+g. Both are impossible simultaneously: at any site in supp(g) outside supp(f), the two f-ends agree, and cannot admit opposite switches +g and −g between the allowed entries 0 and −1. This proves at most one actual wedge per fixed (h,z), including when its endpoint pair is a square diagonal. Its two middle vertices then spend **different** (h,z) tickets.

Consequently if U230 is the true color stock and L2r counts true unoriented neutral signed-unit lines of cost 2r, the all-root wedge counts satisfy W_(8,8;r)≤U230 L2r for every r=9,…,16. No further factor 4158 and no raw-shell-to-unit identification is needed. This is a conditional upper supply to combine with the actual walk demand, not a freestanding bound on all N.

Reproduce: `python3 -IB verify.py`. No third-party dependencies.
