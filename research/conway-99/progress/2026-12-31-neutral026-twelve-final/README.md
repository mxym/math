# An unrestricted ceiling of twelve genuine 018 splittings per 026

Zhang, Yongxian

**Theorem.** At station rank 38, no integral neutral 026 axis has more than **twelve** unordered decompositions into signed genuine 018 fields. This includes all palettes, with or without ordinary 016 or genuine 337. In the notation of the [thirteen-split proof](../2026-12-31-neutral026-thirteen-splits/), this gives two unconditional original-inventory inequalities
~~~
 a₅ ≤ 12 T,          2B + 2Y + 4V ≤ 11 a₅ .
~~~
There is no claim of attainability at twelve, nor of exclusion of rank 38.

## Reduction to one shore case

By that proof and [the red-component and small-shore bound](../2026-12-31-neutral026-twelve-on-small-shores/), the only issue is n=13 splits at a genuine 026 owner h with exactly two edges on each shore. Use U,V for the two ownership sign arrays locally, M=UᵀV, C=Σ M_xy². Let b be the number of red pairs on this owner, y the number with absolute doubled midpoint product one. The previous red-component argument gives 8b−y≤88: this bound used neither shore edge counts nor the energy lower bound. With K twice-used private sites, the odd-order energy upper bound from the same proof yields
~~~
 3C ≤ 3·169·13 + 21·13·12 + 26·13 − 26 + 32(8b−y) − 128K
    ≤ 12995 − 128K .
~~~

On each of the 73 exterior sites let j count its neighbors on either shore and r the number of private pools using it. We have r≤2, Σr=65, Σ binom(r,2)=K and Σ binom(j,2)≤60. Since
~~~
 r + binom(r,2) + binom(j,2) − rj = (r−j)(r−j+1)/2 ≥ 0,
~~~
the total J=Σrj satisfies J≤125+K. Equality requires j=r or r+1 everywhere. Every one of the thirteen pools contains at least one height-three-or-higher site. In the equality case such a site is used twice, so **equality requires K≥7**.

## One fixed pair of prices

There are 56 cross edges between the two shores. The sum of M on these edges is S=624−2J, and the sum of all entries is −13. Weight the cross edges by 16 and every other matrix entry by −5. We claim
~~~
 C ≥ 21 S + 65 − 3590 .
~~~
Indeed the right side before subtracting 3590 is the linear weighted sum of M. For a block with entries ±x in a prescribed sign pattern, size l and signed weight sum t, its contribution to the quadratic minus the linear sum is at least
~~~
 c(l,t) = min { l x² − t x : x odd, |x|≤13 }.
~~~
The minimum is unchanged on reversing all signs. An ungrouped entry costs at least −63 on an edge and −6 off an edge.

**Both shores are matchings.** Use the four paired rows and four paired columns of M. Members of each pair are opposites because same-shore endpoints cannot belong to the same daughter. Outside the unpaired 9-by-9 rectangle, split the remaining 88 cells into strips (x,−x) and two-by-two checkerboards. A checkerboard contains at most two edges: three would give a cross edge with two common neighbors. For either kind of block with l cells and s edges the price is at least l−57s. For strips the three minima at s=0,1,2 are 2,−55,2; for squares the corresponding lower bounds are 4,−27,−110. Thus the total is at least
~~~
 −6·81 + 88 − 57·56 = −3590.
~~~

**A shore contains a two-edge path.** Use it as the row shore, with path in endpoint–center–endpoint order. Its cross degrees are 5,6,5. Each pair shares at most one opposite-shore neighbor: the endpoints already share the center and each other pair is adjacent. Since 16 incidences must fit on thirteen opposite sites, each pair shares exactly one there, no triple is shared and all columns are hit. This leaves six columns with just an endpoint, four with just the center, two with center and one endpoint and one with both endpoints. On the three path rows each column looks like (x,−x,x); the respective signed weights are 16,−26,−5,37. The remaining 130 cells include 40 edges. The total price is at least
~~~
 6 c(3,16) + 4 c(3,−26) + 2 c(3,−5) + c(3,37)
 + 40 c(1,16) + 90 c(1,−5) = −3522 .
~~~
This is stronger than needed, and includes a path on both shores.

## Contradiction

Put D=125+K−J, a nonnegative integer. The lower bound reads 3C≥12987−126K+126D. The upper bound therefore gives **2K+126D≤8**. This requires D=0 and K≤4, contradicting K≥7 at equality. Thus thirteen splits are impossible.

Run `python3 -IB verify.py` for the arithmetic, the footprint count and an independent minimization over checkerboard occupancies. The supporting red-graph and energy inputs have separate source verifiers in the two linked proofs. Python standard library only.
