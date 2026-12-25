# Physical 028 axes have at most five edges per shore; the terminal exchange maps to an actual 121

Zhang, Yongxian

No rank or absent-marker assumption is used. A true 028 is an unoriented signed-unit neutral field f with 14 positive and 14 negative stations. Its two sign shores have a common number e of inner edges. **Every such physical line has e≤5**, whether or not it is a 337 difference.

When e=5, every same-positive-pair radius-14 exchange of true 337s along this line gives a **true opposite-charge 121 field c** orthogonal to f. It meets both 337 endpoints at ordinary dot product −1. The fixed unoriented line and c recover the unordered exchange uniquely across *all* choices of the positive pair. No orientation multiplicity is payable. Thus in absence of true 121s the entire e=5 stratum contributes zero exchanges, not necessarily zero 028 lines. In general its population is bounded by the number of actual compatible (028 line,121) flags, without any factor for the possible positive pairs.

For further local prices, set J to the sum of binomial(k,2) over both sign shores, k the inner degree of a station. At e=5 necessarily J≤4. For J=4 a physical line participates in at most **one** such exchange; for J=3 at most **two**. Again these ceilings already cover the entire graph, not one positive pair at a time.

## Integer height identity for arbitrary true 028

Write S,T for the two 14-station shores with f=1_S−1_T, and V for the 71 exterior stations. Use A²=12I−A+2*ones and Af=−4f. Each shore station has k+4 opposite-shore neighbors; counting cross edges from either side shows their inner edge counts equal e. On V the two heights d_S(v),d_T(v) agree; call this common value t_v. The total of the k over both shores is 4e and their squared sum is 4e+2J. Subtracting S,T from the degree and squared-degree sums of A1_S yields

    H1=sum_V t=140−4e,       H2=sum_V t²=336−22e−2J.
    sum_V (t−1)(t−2)/2 = 29−5e−J.

Indeed ||A1_S||²=560−2e; on the other shore d_S=k+4. Each summand in the second line is nonnegative **for every integer height, including zero**, giving the stated bounds.

## A reversible, unoriented physical transfer

Orient the difference f so that the two true 337s are b and b+f. Each has the same two positive sites P. Their other 35 nonzero stations are negative. Thus b is −1 on S and 0 on T. Let x=b+1_S; this vanishes on the two shores and has 2 positive and 21 negative stations on V. In particular its sum is −19 and squared norm 23. Since Ab=−4b−6*1, summing over S gives x·t=−28+2e. Put D=3I−A and, as a 99-vector, define

    c=b+D1_S+2*1−3f.

Because Df=7f, using the other endpoint b+f, switching S to T and replacing f by −f gives exactly the same c. Its sum is 11 and (A+4I)c=2*1 by (A+4I)D=−2*ones. On **both** S and T its value is 1−k. On V it equals x+2−t. The two contributions to its squared norm are

    sum_(S,T)(1−k)²=28−4e+2J,
    sum_V(x+2−t)²=63−10e−2J,
    ||c||²=91−14e.

For e=5 its cost is exactly 21 at absolute charge one, so it is signed unit by the established [minimum charge-one classification](../../unpublished-neighbor-sieve/short-shell-moments.md). Our c has 16 positive and 5 negative stations; −c has the customary orientation for 121. Its sixteen-point shore is independent and the five-point shore spans one edge; see the [121 geometry and transfers](../2026-12-20-unit-26-37-transport.md). Hence k≤2 on the 28 stations, exactly J of them have k=2, exactly 8+J have k=0, and all these 8+J isolated stations in the two shores **together** form an independent set. The positive and negative exterior counts are 8−J and 5−J. Equality of the two shore degree sums gives c·f=0. Also ||c−b||²=130−14e: its coordinates are 2−k on S, 1−k on T, and 2−t outside. At e=5 this is 60, proving c·b=c·(b+f)=−1.

Conversely for this fixed f and c, b=c−D1_S−2*1+3f is uniquely determined, and switching orientation picks exactly the second endpoint. If an exact inventory is wanted rather than an upper bound, one can test the reconstructed pair for true 337 status with identical positive pair and difference f. Orthogonality and angle conditions alone are not asserted sufficient. The negation sign on c is fixed by its charge; ordering the two endpoints or the root pair is unnecessary.

## Integer endpoint prices at J=3 and 4

For all the records on an actual physical line the 71-component exterior vectors x have the same projection on the span of the exterior constant and t. Their squared distance from that projection is

    V0 = 23−361/71 − (−28+2e+19 H1/71)²/(H2−H1²/71).

Here the denominator is positive in the two cases used. Thus two records have squared difference ≤4V0. At e=5,J=3 or 4 this is strictly below 26. Any nonzero neutral integral field w of squared norm at most 24 is signed unit: if |w_i|≥2 then translating by the signed station vector d_i=(3I−A)1_i, of cost 23 and |d_i·w|=7|w_i|, would give a charge-one cost ≤24+23−28=19, below 21. The neutral minimum is 14. These distance tests apply to a difference of records since it equals the difference of two actual 337s with the oriented f fixed. By even parity of the neutral norm, nonzero distance <26 costs at most 24. (No absence assumption.)

On V, the signed-unit vectors y=x+2−t have support 13−2J; their differences are those same neutral fields. At J=4 two records differ on at most ten coordinates and a signed-unit difference therefore cannot cost 14: at most one record. At J=3 two distinct records each have seven sites; to attain cost 14 their exterior supports must be disjoint, and their difference is a true Fano line. A third would give two distinct Fano differences with product 7, by the three equal squared distances 14. This contradicts the rank-free [physical Fano product theorem](../../unpublished-neighbor-sieve/shared-norm-18/original-site-fano-four.md), so at most two records.

Run `python3 -B verify.py` for exact checks of arithmetic and all permitted integer inner-degree moments. This local transfer does not exclude an entire rank or the other 028 edge strata.
