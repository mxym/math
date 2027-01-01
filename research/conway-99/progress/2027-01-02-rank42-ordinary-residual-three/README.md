# Rank 42: at most 40 ordinary axes by three-point Gram volumes

Zhang, Yongxian

Let A be the adjacency matrix of a hypothetical SRG(99,14,1,2), and suppose the rank of J−I−2A over F₇ is 42. There cannot be 41 ordinary unoriented 016 axes. There is **no restriction on other markings**. This strengthens the [residual plane bound of 41](../2027-01-02-rank42-ordinary-residual-plane/); it does not exclude the rank itself.

## Integer projections

Assume we select 41 such axes. Use the [rank-42 bucket reduction](../2027-01-02-rank42-ordinary-forty-three/), the [bound of 31 in a bucket](../2026-12-26-rank42-joint-016-schur-frames/), and the [determinant of the integral −4 lattice](../2026-12-22-point-gram-square-minors/). For clarity, let V have the 41 oriented fields as columns and U be the 41 by 4 bucket assignment matrix. Put N=diag(n)=UᵀU. The ordered sizes satisfy n₁≥n₂, n₃≥n₄, (n₁,n₂)≥(n₃,n₄) lexicographically. These normalizations are allowed by swapping orthogonal pairs, or by interchanging members of a pair and reversing signs of whole buckets as needed. As in the preceding plane calculation, we have

    C = [1  0  2  2]       G=VᵀV=14I+2UCUᵀ
        [0  1  2 −2]       B=7I+CN
        [2  2  1  0]       D=det B
        [2 −2  0  1]       R=adj(B) C.

On nonempty buckets the normalized bucket-constant compression of G/2 is 7I+√N C√N, and adding dummy coordinates of diagonal 7 for empty buckets preserves positivity. Its principal minors are those of B by the rectangular determinant identity. Of the ordered populations totaling 41 with each entry at most 31, exactly 35 have no negative principal minor; all have D>0. Thus for every possible selection, by the determinant lemma and direct multiplication,

    det G=2⁴¹·7³⁷ D,          G⁻¹=(I−URUᵀ/D)/14.

The −4 eigenspace has dimension 44 and projector Q/63 for Q=27I−9A+J. Set T=126D(Q/63−VG⁻¹Vᵀ). This is 126D times an orthogonal projector of rank three. Write vₓᵀ for row x of V, mₓ=vₓᵀvₓ and sₓ=Uᵀvₓ. Then

    zₓ=Tₓₓ=(56−9mₓ)D + 9sₓᵀRsₓ,                 Σ zₓ=378D,
    Tₓᵧ=2D+9sₓᵀRsᵧ−9D k,     k=vₓᵀvᵧ+2Aₓᵧ       (x≠y).

These formulas give an integer matrix. List every vector s of signed sums with |sᵢ|≤nᵢ. In each bucket the number of nonzero entries ranges in steps of two from |sᵢ| up to nᵢ rounded down to the required parity. Sum these intervals and keep all m with z≥0. For two **distinct** sites x,y allow all integers k from −min(mₓ,mᵧ) through min(mₓ,mᵧ)+2, retaining only entries with Tₓᵧ²≤zₓzᵧ.

## A necessary square test on three sites

For distinct x,y,t let Δ be the determinant of their three-by-three principal submatrix of T. The Gram of Qeₓ,Qeᵧ,Qeₜ after projecting off V is 63/(2D) times that submatrix. Adjoining these three columns to V gives 44 integer vectors in the integral −4 lattice of determinant 9·7⁴². Their Gram determinant is this lattice determinant times the square of their index ℓ, with ℓ=0 for dependence. Taking a Schur complement gives

    (2⁴¹·7³⁷ D) (63/(2D))³ Δ = 9·7⁴² ℓ²,
    (9·2¹⁹)² Δ = (7D)² ℓ².

Thus Δ≥0 is an integer square (its square root is rational), and 9·2¹⁹√Δ is divisible by 7D. We impose both tests, allowing zero. The previous two-dimensional square test on a **pair** is not used in dimension three.

## Anchors and exact prices

Choose x with the smallest **positive** zₓ. The generated rows include z=0 only at n=(29,12,0,0), and there every zero has |s₁|≥8. Since Σ s₁²=14·29+2·29²=2,088, at most 32 sites have zero diagonal. Therefore 67zₓ≤378D in that case; in all other cases 99zₓ≤378D. A simultaneous sign reversal allows sₓ≥−sₓ lexicographically. When the last two buckets are empty the first two are orthogonal and may be reversed independently, so we also require the second sum nonnegative. No sign normalization is imposed on other sites, and they may have zero diagonal.

For a fixed x the candidate list consists of all (sᵧ,mᵧ,a) for the other 98 sites, with a=Tₓᵧ passing the pair tests and zᵧ zero or at least zₓ. Multiplicities are unrestricted. At a second anchor y from that list, put c=Tᵧₜ. The other 97 sites t must have rows still on the candidate list, with every c allowed by the y,t pair test and the x,y,t square test above. The row type of y itself is not deleted when testing this, since t may use the same type.

To see what a price tests, take S=VU with empty columns omitted. Form W by appending to S the one or two columns of T indexed by the anchor set H. The rows of W are available from the listed sums and the one or two inner products. Their totals and moments satisfy

    1ᵀW=0,       Σ mₜ=16·41,
    WᵀW=diag(14N+2NCN, 126D·T[H,H])

where the empty bucket rows and columns are omitted. This follows from T²=126D T, VᵀT=0, and the fields being perpendicular to constants. Each column of the counting system consists of 1, mₜ, row t of W, then its upper-triangular quadratic products in row order. Subtract the fixed anchor rows from the target before testing the remaining sites.

A price is a sparse integer linear combination of these coordinates, nonnegative on every remaining column but strictly negative on the remaining target. Such a combination proves that no nonnegative multiplicities work. In each anchor record of the certificate, first process the indicated second anchors in order. A passing price for y eliminates that entire row type from the remaining list: if it occurred even once one could fix an occurrence and obtain the forbidden 97-site system. Then a final one-anchor price rules out the remaining 98-site system. This proves exclusion regardless of the ordering of actual sites or any repetitions of types.

The 35 populations give 1,271 first anchors. Of these, 103 use second-anchor eliminations (739 in total). The checker verifies 377,889 one-anchor and 38,151 two-anchor column evaluations, using 12,303 nonzero price terms. All 1,271 first anchors are excluded.

## Reproduce

Use `python3 -IB verify.py` with Python 3.10+ and the standard library. The price banks use zero-based row-type indices in the original generated list and zero-based coordinate indices. Numerical linear programming was used for discovery only. The standalone verifier regenerates all candidate types, entries and third-site constraints and checks every price on unbounded integers.
