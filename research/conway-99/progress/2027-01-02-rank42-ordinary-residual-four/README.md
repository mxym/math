# A four-point volume test for ordinary axes in station rank 42

Zhang, Yongxian

We work at station 7-rank 42 in a hypothetical SRG(99,14,1,2). **At most 39 ordinary 016 axes can occur**, irrespective of the other marking counts. This is a constraint on one population, not a nonexistence proof at that rank.

## The residual and its fourth minors

Use the [three-dimensional residual method](../2027-01-02-rank42-ordinary-residual-three/) with exactly **40** selected axes. Keep the same 99-row signed column matrix V, membership U, four-class Gram coefficients C, bucket sizes N=diag(n), B=7I+CN, D=det B, R=adj(B)C, and Seidel projector numerator Q=27I−9A+J. Thus V has 40 columns,
~~~
 C = [1  0  2  2]     G=VᵀV=14I+2UCUᵀ
     [0  1  2 −2]     D=det(7I+CN)
     [2  2  1  0]     G⁻¹=(I−URUᵀ/D)/14
     [2 −2  0  1]     det G=2⁴⁰·7³⁶D.
~~~
As in that proof, the four sizes are between 0 and 31; put both orthogonal pairs in decreasing order, and the pairs in decreasing lexicographic order. The checker tests every principal minor of B for nonnegativity (the necessary bucket compression condition). Exactly 37 ordered populations pass; all have D>0, justifying the inverse. Now T=126D(Q/63−VG⁻¹Vᵀ) is 126D times a projector of rank **four**. Each site x has row vₓᵀ in V, sums sₓ=Uᵀvₓ, and weight mₓ=vₓᵀvₓ. List every integer s with |sᵢ|≤nᵢ and every m from Σ|sᵢ| through Σ(nᵢ−((nᵢ−sᵢ) mod 2)) in steps of two. Retain
~~~
 zₓ=Tₓₓ=(56−9mₓ)D+9sₓᵀRsₓ ≥ 0.
~~~
At distinct sites enumerate all Tₓᵧ=2D+9sₓᵀRsᵧ−9Dk with −min(mₓ,mᵧ)≤k≤min(mₓ,mᵧ)+2 and Tₓᵧ²≤zₓzᵧ. This is necessary since k=vₓᵀvᵧ+2Aₓᵧ. For three different sites require the principal three-by-three determinant nonnegative, **without** the previous perfect-square condition.

For four distinct sites, let Δ be the corresponding principal determinant of T. Projecting the four associated columns of Q off V leaves Gram (63/(2D)) times this four-by-four block. Adjoin the columns to V. The [integral lattice determinant](../2026-12-22-point-gram-square-minors/) gives
~~~
 2⁴⁰·7³⁶ D (63/(2D))⁴ Δ = 9·7⁴² ℓ²,
 (27·2¹⁸)² DΔ = (7D²)² ℓ².
~~~
Here ℓ is the index or zero for dependent columns. Hence DΔ is a nonnegative integer square and 27·2¹⁸√(DΔ) is divisible by 7D². The zero case is allowed. Only necessary conditions are imposed. The verifier evaluates Δ by expansion against the adjugate of the top three-by-three block, which does not require the block to be invertible.

## The certificate

Pick a site x with least positive z. The sum is 504D. Only n=(29,11,0,0) admits any zero, and every such row has |s₁|≥8. Since Σs₁²=2·29²+14·29=2,088, there are at most 32 zeros. Bound z by 504D/67 there and by 504D/99 otherwise. Simultaneously reverse all axes to put sₓ lexicographically at least −sₓ; with the last two buckets empty we may independently make both first sums nonnegative. All subsequent sites allow zero or diagonal at least z, with no sign restriction.

At a list H of one, two or three distinct fixed sites, use the same exact counting system as in the linked three-point proof. W consists of VU with empty buckets omitted, followed by the columns T[:,H]. Column coordinates for a possible site t are 1, mₜ, the entries of row Wₜ and their upper-triangular pairwise products including squares. The targets for all vertices are 99, 640, zeros for column sums and the corresponding entries of
~~~
 WᵀW = diag(14N+2NCN, 126D·T[H,H]).
~~~
Indeed VᵀT=0 and T²=126D T; every column of W is perpendicular to constants. Subtract one column for each reserved anchor. Each price has integer coefficients, nonnegative value on every permitted site column and strictly negative value on the remaining demand. This rules out even nonnegative real multiplicities.

At x list all other row types with the entry to x, allowing multiplicities. To eliminate a type y, reserve one occurrence at a new site, list **all still allowed types**, including that same type, and lift each in turn by every permitted entry to y passing the three-by-three determinant test. At this level the certificate may first eliminate individual lifted types t: reserve one t, then enumerate every remaining lifted type (again including itself) with all permitted entries to t passing the four-point test. A successful price on these 96-site demands proves that t cannot occur. Remove only the type just disproved. A price on the remaining 97-site demands then rules out y. Only after this remove y from the first list. A final price on the 98-site demand gives the contradiction for x. The lists are generated from the whole domain; indices in deletion sequences refer to the initial numbering at that level. No heuristic choice of a branch is required in verification.

The 37 populations yield 1,613 first anchors. Of these, 160 need second-anchor eliminations. The 1,609 second-anchor systems include 508 that require a third level; the 2,489 third-anchor systems use the four-point volume test. There are 55,841 price terms in total.

Run `python3 -IBu verify.py` with Python 3.10+ and its standard library. The numbered text files contain one compressed price bank, checked by digest before decompression. Numerical LPs guided the search only. All proof checks use integer arithmetic.
