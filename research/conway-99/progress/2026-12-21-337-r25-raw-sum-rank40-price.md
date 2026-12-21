# The raw 25-exchange inverse at rank 40: at most eight, or four with more than one native direction

Zhang, Yongxian

Assume the physical graph has no true 018, 024, 026, 121 or 230, and Seidel rank 40. Fix the raw coordinate sum of a pair of co-positive genuine 337s exchanging 25 negative sites. There are at most eight unordered decompositions. If their 50-site difference fields represent at least two distinct native projective lines, there are at most four. Eight decompositions, if attained, force a true 016. This prices a whole-graph raw sum of charge six and cost 98 (or its invertible charge-three fold of cost 65); it does not assert existence. At rank 42 or with both endpoints eligible in a common maximal extension at any rank, the original exchange-25 pair is already impossible, without these five absences.

Write F for a signed difference in one decomposition. The common raw sum reads the two positives and the 50-site moving support, on which all F have entries ±1; F has norm 50. As in the [raw-sum argument](2026-12-21-337-unmarked-sum-high-exchange-price.md) the two complementary half-differences between distinct decompositions are true signed-unit neutral with one-sided exchanges adding to 25. The five absences leave 10+15 or 11+14. Hence distinct F-lines have real product of absolute value 10 or 6. Use the native seven-space with bilinear product normalized to agree with centered physical dot products modulo seven, as in the [native-line calculation](2026-12-21-native-line-variance.md).

Let s denote the centered common sum. Its squared norm is 98−44=54 ≡ 5 mod 7. All F are perpendicular to s, because the two endpoints have equal norm; their squares are 50 ≡ 1. At rank 40 the native space has dimension four, minus type, hence nonsquare determinant. Removing the nonsquare norm 5 leaves s-perpendicular a nonsingular three-space of square determinant, isometric to the standard dot form on F₇³. For a norm-one vector F in this three-space its orthogonal plane has square determinant and is anisotropic (−1 is nonsquare in F₇). Thus if another norm-one vector G has product ±1 with F, subtracting the appropriate signed F gives an isotropic vector in that plane, necessarily zero. Conversely, within one native projective line choose representative signs for all actual fields to have one native vector. Every real offdiagonal product there is −6 (the unique allowed value congruent to 1 modulo seven). Between distinct native lines the real product is necessarily ±10, with residues ±3.

There are 21 native norm-one projective lines in F₇³. Among them a set with pairwise native products ±3 has at most three lines. A small exhaustive check is:
```python
from itertools import product, combinations
V = [a for a in product(range(7), repeat=3)
     if sum(x*x for x in a) % 7 == 1 and a < tuple(-x % 7 for x in a)]
def ok(a, b):
    return sum(x*y for x, y in zip(a, b)) % 7 in (3, 4)
n = [sum(all(ok(a,b) for a,b in combinations(T,2))
         for T in combinations(V,k)) for k in (1,2,3,4)]
assert n == [21,84,84,0]
```

* Within a single native line, nine actual representatives would have sum of squared norm 9·50−9·8·6 = 18, impossible because at each of the 50 sites the sum of nine signs is odd. For eight, the half-sum is integral, neutral and has squared norm (8·50−8·7·6)/4 = 16. It is a genuine 016 (a double station shift would give charge one below its minimum squared norm 21).
* Two distinct native lines cannot each supply two actual representatives. Their oriented pairwise half-sums would each be integral neutral of norm (2·50−2·6)/4=22; the product between the two half-sums is ±10 since all four cross products have the same native residue and hence the same real signed value. Taking their signed difference gives an integral neutral of norm 24. A magnitude-two coordinate would shift to charge one of norm at most 19; thus this would be a true 024.
* If a class with a different class present supplied three representatives, take a fourth from that other class and orient it to have product −10 with all three. The half-sum of these four fields is integral neutral of norm (4·50−2·(3·6+3·10))/4 = 26. If it had a coordinate of magnitude at least two, shift once there to charge one of norm at most 21. Equality is a genuine 121, lower is impossible. Otherwise it would be true 026. Both are excluded.

There are therefore at most three native classes, at most one repeated, and any repeated class has size two if another class occurs. This proves the stated mixed price.

For comparison, the no-common-extension assertion simply uses the two centered 337s: both have norm 26 ≡ 5, and their product is 26−25=1. Their Gram determinant 25−1 ≡ 3 is nonsquare. These two vectors cannot lie in an anisotropic plane over F₇, which has square determinant. This last observation is the existing non-coeligibility criterion, not an exclusion of exchange 25 at rank 40 or 38.

The small native-space enumeration was independently reproduced with the counts `21, 84, 84, 0`.
