# At exchanges 24 and 25 a real 337 midpoint cannot repeat at a fixed endpoint

Zhang, Yongxian

**Theorem.** Fix a genuine 337 marking b of an SRG(99,14,1,2). At either of the two largest possible exchanges, 24 and 25, the full symmetric midpoint of a pair (b,b′) determines its co-positive partner b′. The exchange shores need not be independent. No rank, missing type or negative-triangle hypothesis is made. This says neither that the exchanges are impossible nor that the midpoint determines the pair without specifying an endpoint.

## Common model

Use the notation of the [symmetric common-pair midpoint theorem](../2026-12-20-conway-337-common-pair-midpoint/README.md). For two possible partners b₁, b₂ write fⱼ = bⱼ−b = 1_{Sⱼ}−1_{Rⱼ}. Each Sⱼ lies in the negatives of b; each Rⱼ lies in its zeros. All positive roots are the same two nonadjacent sites p,q. Equality of midpoints forces equal exchange r by the charge r−6 formula. Put x = 1_{S₁}−1_{S₂}, y = 1_{R₁}−1_{R₂}. The full midpoint is b−A1_{Sⱼ}+3·1_{Rⱼ}+1, so Ax=3y. Also x−y = b₁−b₂ has eigenvalue −4, so Ay=4x−y. Their supports are disjoint. Symmetry gives 3‖y‖²=4‖x‖². Write X± and Y± for their positive/negative sites, of sizes 3k and 4k on each side. If k=1, the four Y+ sites have all three X+ as common neighbors, impossible. The two partners exchange 7k. The positive-root pair of any true 337 is nonadjacent, with ten negative neighbors at each positive. Two such negative sets therefore overlap in at least six common negatives at each root, and hence at least ten altogether after the possible two hits common to both roots. Thus their exchange is at most 25. A repetition must therefore have k=2 or 3.

## Exchange 25 by hand

Each of (b,b₁) and (b,b₂) has just ten common negatives. The previous overlap bound is attained: its two rootwise intersections each have six sites, the two common neighbors of p,q are in both of them, and no common negative is far from both roots. Therefore the negatives common to all three fields include both common root neighbors. This triple intersection has size 35−r−3k = 10−3k, so k=2. All six sites X+ are common negatives of (b,b₂) but not b₁. Hence each is adjacent to exactly one root: none can be far or one of the two root caps already common to all three.

Let a,6−a be their root split. Each Y+ sees at least three X+ sites by Ax=3y. The common-neighbor budget of all pairs of X+ therefore gives

    8·3 + binom(a,2) + binom(6−a,2) ≤ 2·binom(6,2)=30.

Here the eight Y+ sites are different from the two roots, and the bound uses no assumed adjacencies inside X+. Convexity forces a=3. Every Y+ must meet a pair from the same root side, but there are only 2·binom(3,2)=6 such pairs, and each can meet at most one Y+ since it already shares its root. This contradicts the eight Y+ sites.

## Exchange 24: exact finite projection

Give a nonroot site mask z∈{0,…,7}, whose bits in order 1,2,4 indicate negativity in b,b₁,b₂. Its type sizes in that order are

    62−r−4k, r−3k, 4k, 3k, 4k, 3k, r−4k, 35−r−3k.

In particular masks 5,3 correspond to X+,X− and masks 2,4 to Y+,Y−. Add the common two positive roots as a ninth type. Write d_i for the counts of neighbors in each mask and t for the number of positive-root neighbors. At a nonroot with mask z, the neighbor sum over the four masks negative in field j is Qⱼ = 6+t−4·bitⱼ(z); at either root it is Qⱼ=10 and t=0. This is just the signed site equation for bⱼ, taking b₀=b. Ax=3y, Ay=4x−y then determine all neighbor counts from d₃,d₄,d₇ as

    d₅ = d₃ + 3y,   d₂ = d₄ + 4x − y,
    d₁ = Q₀ − d₇ − d₅ − d₃,   d₆ = Q₁ − d₇ − d₃ − d₂.

Require d₇+d₆+d₅+d₄=Q₂ and total degree 14; nonnegativity and the available sites in each mask then yield every possible base column. The range d₇≤10 follows from any of the Qⱼ.

The checker tries both root profiles up to interchange; it assigns masks to the two common neighbors of the nonadjacent roots. Their union of negative-field masks must contain all three bits: in each genuine 337 at least one common neighbor is negative, by the [unconditional positive-pair result](../2026-12-20-337-short-paths.md). Each mask splits into four cells by contacts (neither, p only, q only, both); their sizes are fixed by the root profiles and common masks. Negative cell sizes are rejected. This leaves 16 possible tables at k=2 and one at k=3. No matching/graph-isomorphism assumption is made.

For each nonroot row and each neighbor mask i, exhaust all allocations of d_i among its four cells, respecting cell sizes and excluding the row itself. A nonroot adjacent to p has one common neighbor with p; otherwise it has two. Likewise for q. Enforce these totals while enumerating allocations. The two root columns are determined by the same four-cell types. Consequently every station of any putative realization yields one of the enumerated columns.

For each nonempty cell (including the two singleton roots), its characteristic function c_i and neighbor count vector d_i satisfy the exact sum equations

    Σc_i = n_i,   Σd_i = 14 n_i,   Σ(c_i d_j−c_j d_i)=0,
    Σ(d_i d_j + c_i d_j − 12 c_i c_j) = 2 n_i n_j.

The last identity is A²=12I−A+2J. Include Σ1=99. The attached Python standard-library verifier generates all 18,630 original columns and checks an integer separating combination nonnegative on each column and strictly negative on the true right side, for every table. This is a proof by integer arithmetic, not a conclusion from solver status. Replay using `python3 verify.py` beside `rays.json`.

The [portable archive](replay.tar.gz), SHA-256 `032cd9a00c488cfc15f7ed6a28fd7edf5e0ea43c15deb4ec6a8eaf6266657bff`, was independently unpacked and replayed. Python 3 with its standard library suffices; all 17 tables and 18,630 columns passed.
