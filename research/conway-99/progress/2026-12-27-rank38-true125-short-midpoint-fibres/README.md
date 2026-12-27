# Short midpoint fibres of charge-one 125s contain at most three unordered pairs

Zhang, Yongxian

In rank 38 with no genuine 018 or 026, fix an **integer vector S**, not necessarily a square key, and consider *all* unordered pairs of distinct genuine 125s with Y+Y'=S. Their common squared distance is s=100−||S||². For s≤38 the whole fibre has size at most
```
s≤26: 1;     s=28,30,32: 2;     s=34,36,38: 3.
```
No common clean gate, 230 exclusion, support size, nativity or common square is needed. This immediately applies to a fixed physical key P,M and a fixed previously invoiced **unoriented-pair but oriented-midpoint** field W=Y+Y'−D_P. It is not by itself a global bound on the number of possible sums S.

**What the three exceptional sources require.** Three distinct unordered pairs with the same S and distance s=34 must produce three physically different Fano directions meeting pairwise at acute product four. For s=36 they produce two Fanos and one 016, all at acute four. For s=38 they produce either three Fanos at acute two, or one Fano and two 016s at acute four. All three directions can be oriented together, agree wherever supports meet, and are orthogonal to S. Their associated six genuine 125s give an actual six-vertex subset of a signed affine cube; it is not asserted that the other two vertices are 125s.

**Proof.** Let δ_i be the distinct difference lines Y_i−Y_i' of the fibre, choosing signs at will. They are pairwise nonparallel, have square s and are orthogonal to S. Each δ_i is congruent to S coordinatewise modulo two. Thus u=(δ_i+δ_j)/2 and v=(δ_i−δ_j)/2 are nonzero integral neutral fields, perpendicular, with squared norms summing to s. A nonzero neutral integral field has even norm at least 14; below 20 the only possible norms on the given face are 14 and 16. They are necessarily genuine signed-unit: correcting a double would produce charge of absolute value one with square at most 16−5<21, impossible (a triple gives an even lower square). The angle bounds used below are the [mixed Fano/016 spectrum](https://github.com/mxym/math/commit/03461eee1906), [no-026 mixed angle two](https://github.com/mxym/math/commit/9f2ea1c4745b26af1e49a47b70924bf818c019cf), and the [pure 016 spectrum and predecessors](https://github.com/mxym/math/commit/e5b92805bc52b78263ce8f3e16c44b8ec04d13d7). In particular any two distinct short axes (genuine 014/016) have absolute inner product at most four in this domain. Possible Fano–Fano and 016–016 absolute products lie in {0,1,2,4}, mixed in {0,1,3,4}. Extra impossibilities can only help.

For each pair let w_ij=|δ_i·δ_j|. Its shorter half has norm p=(s−w_ij)/2. The allowed lists are:
```
s      (w,p)
28     (0,14)
30     (2,14)
32     (0,16)
34     (6,14)
36     (8,14) or (4,16)
38     (10,14) or (6,16).
```
For a triple of δ lines, compare the two shorter half-fields sharing δ_i, orienting the two dot products to δ_i acutely before taking half-differences. Their mutual dot (up to separate sign changes) is
```
(s−w_ij−w_ik+σ w_jk)/4,  σ=sign[(δ_i·δ_j)(δ_i·δ_k)(δ_j·δ_k)].
```
They cannot be the same line: equality with the same sign would give δ_j=±δ_k, and with opposite sign would put δ_i at the midpoint of two different vectors of equal length s on the real sphere, impossible by strict convexity. At zero weights choose either sign. For s=28,30,32 the displayed number exceeds four. For s=34,36,38, positive triangle-sign likewise gives product at least six. Thus all triangle products are negative, and the differences can be simultaneously oriented so every δ_i·δ_j=−w_ij. All shorter halves f_ij=(δ_i+δ_j)/2 then meet on a triple with common actual dot (s−w_ij−w_ik−w_jk)/4. Testing the few weights against the actual axis types gives exactly the triple profiles claimed. Distinct axes on disjoint edges also differ: if f_ij=±f_kl, their inner product would have magnitude ≥14, but its formula below gives at most ten.

For four δ's, the inner product on disjoint shorter halves f_ij,f_kl is minus a quarter of the four cross-weights. At s=34 or 38 its magnitude is ≥6. At s=36 it is ≤4 only if all four cross-weights equal four; running the three splits then forces all six weights four, but such a triple was already excluded. There is therefore no four-element fibre.

All listed triples have positive axis products 2 or 4. Their pairwise **differences** have norm ≤24 (the product-two case is Fano/Fano). Were there an opposite-signed overlap, its double could again be corrected to a forbidden charge-one norm ≤19. Hence the three axes agree on every common support point. For each of the triple cases put f_1,f_2,f_3 equal to the three shorter halves and t their common pairwise product. The original six fields are exactly (S±(f_i+f_j−f_k))/2, all sign choices with one exceptional sign. The two remaining integer fields (S±(f_1+f_2+f_3))/2 have charge one and square 25+2t (33 or 29). They need not be signed-unit. A double in one of these can occur **only** on the three-way overlap: on a two-way overlap the appropriate original δ is a double and forces S=0 there; on a single or triple overlap S=±1. If a triple is invoiced on a common signed square, all three short directions vanish on all four corners, and all eight fields retain the same signed square there. No cleanliness is claimed for the two additional fields.

**Recovering a key when both complementary entries are specified.** Given a participating neutral difference line δ and the oriented complementary midpoint field W=Y+Y'−D_P, its parity determines the positive diagonal since D_P≡W+δ modulo two. Indeed if two nonedges P and P' yielded the same parity, K1_T would vanish modulo two on T=P△P', a nonempty set of at most four vertices, K=3I−A. Pick z∈T. At most |T|−1 of its 14 neighbors lie in T itself and at most 2(|T|−1) neighbors lie in neighborhoods of other vertices of T. There is a neighbor of z outside T adjacent to z only among T, where K1_T is odd. Contradiction. Thus W and δ determine both endpoints of the pair up to order and the whole key (the common neighbors of the recovered diagonal are unique as an unordered pair). For fixed S alone a pair may still contribute to distinct keys. The key and midpoint counts must not be conflated.

The stdlib verifier enumerates all triangle weight/sign profiles and four-line splittings. Run `python3 -IB verify.py`.

**Strengthening and further physical invoices:** [cube-payments.md](cube-payments.md) improves s=28 to multiplicity one and proves the globally reconstructible 121–016 receipts; replay with `python3 -IB verify_payments.py`.

**Per-121 price:** [per-121-price.md](per-121-price.md) and `verify_121_price.py` cap the genuine-016 t=2 receipt family at 162 per actual 121 in either no-230 fourth support.
