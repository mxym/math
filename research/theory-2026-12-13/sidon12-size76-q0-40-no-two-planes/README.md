# Two planes are impossible in the opposite 24 points

Use [the physical companion hypotheses and notation](https://github.com/mxym/math/tree/5ac28b07ebac63fdd231ca894d4d89dc2c977dd3/research/theory-2026-12-13/sidon12-size76-q0-40-physical-companions). In the size-76, width-at-most-45, nonzero-g, polar-rank-ten, q(a)=0, 36+40 split, assume projected 40-side rank two, signed λ=0 and cell profile (12,12,12,4). We show that the opposite plane counts D_A and D_B cannot be two. Together with the zero- and one-plane obstructions this gives **D_A,D_B≥3**. This does not exclude the full profile.

## 1. Common setting and the rank-two case

Consider T=B∪C in its affine nine-space, translated to M=E⊕F₂. Its last bit distinguishes B and C. In M every nonzero direction is used by at most two unordered pairs: the same is true in X by the two lifts along g. In particular distinct planes in T cannot share two points. Indeed the shared pair would have its own direction also realized by the two different opposite pairs, for at least three unordered pairs. If there are just two planes, the point degrees d(x) in them obey

    0≤d(x)≤2,   ∑_{x in T} d(x)=8,   #{x:d(x)=2}≤1.          (1)

Let F be the Walsh transform of T and J the normalized inverse transform of γ=(−1)^(F/4). The exponent is quadratic since T has size 24 and sum zero. Its sign is constant in the last frequency bit, since the B and C sums are individually divisible by four (their point sums vanish). Thus J is supported inside E. Recall that both cells affinely span E: at nonzero t in E* both the sum and the difference of their two spectral values have magnitude at most eight by the cut bound, so neither separate magnitude can reach twelve.

Suppose D_A=2. By the fourth-moment identity D_A=2+16J(0), we have J(0)=0. Write r for the polar rank of the exponent of γ. Then J is supported on an affine r-space z+H in E missing zero, with z outside the linear space H, and has values ±2^(−r/2) there. Moreover its sign on this affine space is quadratic with nondegenerate polar part. To recall the proof, on the radical of the exponent the latter is linear as its constant is zero. Summation on that radical prescribes an affine support with direction H the annihilator of the radical. On a complement the polar is nondegenerate, and completing the square on the complement gives the stated magnitudes and sign. Since the affine support misses zero, r<8; as it is even, r=0,2,4 or 6.

Off zero F is 0,±4 or ±8. Inverting F³=(40+24γ)F+24·512 δ₀ and subtracting the 70 repeated-index triples through a given point yields

    1+d(x)=4 ∑_{y in T} J(x+y),         x in T.                 (2)

If r≤2 the right side is even, forcing every point to have degree at least one, contrary to (1).

## 2. Opposite cosets

Put G=H+⟨z⟩. Choose a linear complement I of G in M. In each G-coset i+G, i in I, denote the numbers of points in i+H and i+z+H by k_i,l_i; put a_i=k_i−l_i. Formula (2) only involves pairs from opposite members of this pair of H-cosets. Either both are empty, or both nonempty. Summing from each side gives

    k_i + ∑_{x in T∩(i+H)} d(x) = l_i + ∑_{x in T∩(i+z+H)} d(x).  (3)

In particular ∑ |a_i|≤8. For each t of I* extend t to M by killing H and setting its value on z to one. This extended frequency is in the radical of the exponent and has γ=−1: in the direct transform of J every term is multiplied by −1 and ∑J=γ(0)=1. Therefore F is ±4 there. On these frequencies F is exactly the unnormalized transform of a, so

    |â(t)|=4 on I*,          ∑ a_i²=16.                       (4)

## 3. Rank four

Here |I|=16 and 4J has values ±1 on its support. Write â=4(1−2b) with b an indicator. Inversion gives

    a_i=4·1_{i=0} − |b|/2 + ∑_{t:b(t)=1} (t·i),

where dot products in the last sum are integers zero or one. In particular |b| is even, and a_i modulo two is affine on I. A nonempty odd support has size eight or sixteen. This is impossible: ∑|a_i|≤8 would force exactly eight entries of magnitude one and zero elsewhere, contradicting (4). Thus k_i and l_i have the same parity.

For nonempty pairs, (2) says 1+d(x) has the parity of the opposite count. For two even counts all degrees are one by (1), forcing equal counts by (3). For two odd counts all degrees are zero or two. By (1), over all i at most one point has degree two; thus at most one difference a_i can be nonzero, and its magnitude is at most two. This again contradicts (4).

## 4. Rank six: sizes, positions and planes

Now |I|=4, and (2), multiplied by two, has terms ±1 for the opposite points and row sum 2(1+d(x)). Both counts in each nonempty pair must be even. Since H has dimension six in E, each cell spans an affine quotient of dimension two modulo H. It meets at least three H-cosets, hence all four because they occur in opposite pairs. Each of B and C thus has two positive even pairs with total size twelve. The possibilities up to order are

    (2,2)+(2,6),     (2,2)+(4,4),     (2,4)+(2,4).

In a (2,6) pair, the six points have degree zero from their row sums bounded by two. Equation (3) forces degree sum four on the two points, i.e. both have degree two, forbidden by (1). The second pattern contributes zero to ∑a_i², and the last pattern contributes eight. Hence (4) forces the last pattern in **both** cells.

In every (2,4) pair, the four points on the large side have row sum at most two, so have degree zero and all their cross entries are positive. Each point on the small side therefore has row sum four, hence degree one. This gives exactly eight points of degree one, arranged in four small groups of two.

Write their H-cosets as i+ε_i z+H, one per i in I. Since the small side has size two,

    a_i = −2(−1)^ε_i.

In particular (4) at t=0 gives |∑_i (−1)^ε_i|=2, so the four ε_i have odd sum. The four small cosets are affinely independent in M/H: they are distinct and their sum there is z+H, not zero, since the four elements of the two-space I sum to zero. Equivalently the H-coset labels here include the B/C bit. A plane in the eight small points must therefore use two entire groups: four singletons are impossible, as are two different singleton cosets left over after cancelling a repeated coset. There are only two points per group. Consequently the four within-group pair directions take just two values d₁,d₂ in H, one per plane, each nonzero.

## 5. Rank six: a capacity contradiction

Write N for the subset of z+H where 8J=+1. It has size 36 since ∑J=1. The four opposite pairs give 4·4·2=32 unordered cross pairs all with directions in N. Those directions are distinct: a repetition would make a plane containing a large-side point, which has degree zero. Switching the small point to its group mate gives another such positive direction, differing by d₁ or d₂. It follows that

    32 ≤ | [N∩(N+d₁)] ∪ [N∩(N+d₂)] |.                        (5)

Translate the sign on z+H to a function S on H. It has sum eight, values ±1 and a nondegenerate quadratic exponent. For nonzero d the derivative S(x)S(x+d) is a nonconstant affine sign, so summing (1+S(x))(1+S(x+d))/4 gives |N∩(N+d)|=20. If d₁=d₂ this already contradicts (5).

For distinct nonzero d₁,d₂ the two derivative signs are independent since the polar form is nondegenerate. They are simultaneously +1 on sixteen points. Write B₀ for that polar form. The sum of S on these sixteen points is

    (8+8+8+8·(−1)^B₀(d₁,d₂))/4,

by expanding the derivative indicators and using
S(x)S(x+d₁)S(x+d₂)=(−1)^B₀(d₁,d₂)S(x+d₁+d₂).
Thus ten or twelve of the sixteen points are positive. The union in (5) has size at most 20+20−10=30, a contradiction.

This completes all ranks. Interchanging the two companions gives the result for D_B.
