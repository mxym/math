# At least sixty rich 230s, and a common-Hoffman pair, on the rank-42 three-type face

Zhang, Yongxian

In an SRG(99,14,1,2) of Seidel rank 42 over F7 whose selected genuine types are contained in {026,125,230}, the total number of actual Hoffman 22-cocliques satisfies **48 ≤ M ≤ 54**. There are at least **60** distinct actual genuine 230s with independent positive shores, each making product 8 with at least 28 of these cocliques. Two of these 230s have the same signed seven-residue, a neutral difference of squared norm in {28,42,56,70}, and at least **14** actual Hoffman cocliques simultaneously at product 8 with both. The branch remains open.

## Source rows and integer slices

Use the notation of the [original physical middle-incidence certificate](../2026-12-22-rank42-28-middle-cocliques/README.md). Let W=N/8 be the original normalized genuine 230 population, and t8=K/8 its normalized middle angular population averaged over the same M actual cocliques; N here counts physical fields. The earlier bound M≥95/2 rounds to M≥48. The original 107-coordinate certificate named U gives −M≥−337/6, using the two-line ceiling F≤4. The [new hand result](../2026-12-22-two-fano-hoffman-cap/README.md) rules out two eligible Fano lines given M≥48, so F≤2. The joined 164-coordinate certificate Ban55 uses this sharper row and gives −M≥−325/6, hence M≤54. No provisional premise M≥55 is used by Ban55 (the name reflects its purpose only).

For each true integer m in [48,54] set M=m by an equality. In the extreme-339 budget use the true coefficient m, namely
[
2 W_{339}-44 M+7 F-m L+22m-462ge0,
]
where L is the actual mean K123[-3]. The per-field cap of two underlying this budget does not require F≤2. The seven certificates give these lower bounds on m t8−27W:

| m | exact lower bound | actual 230s with at least 28 middle incidences |
|---:|---:|---:|
| 48 | 220207/1406 | 60 |
| 49 | 46637807/103371 | 165 |
| 50 | 57516673/95056 | 211 |
| 51 | 326284/457 | 238 |
| 52 | 99953137/120648 | 266 |
| 53 | 381910291/379584 | 310 |
| 54 | 25379109/21088 | 357 |

If β is the exact middle-column bound, the sum over actual 230s of their middle count minus 27 is at least 8β. A field with at most 27 contributes nonpositively, and each of the others contributes at most m−27. Thus the last column is the ceiling of 8β/(m−27). The earlier hand bound of 26 for a positive edge shows that all these rich 230s have independent positive shores.

## Twenty-eight incidences per field force shared incidences

At rank 42 the seven-residual plane is anisotropic. Centering a charge-two field subtracts the constant component of squared norm 44/9, so genuine 230s have fixed nonzero residue norm (the literal squared norm is 30). A nonzero norm in the two-dimensional anisotropic plane has exactly eight vectors: identify the plane up to scale with the norm from F49 to F7, whose nonzero norm fibers each have eight members. Among the rich fields one signed residue class therefore has at least a ceiling of the rich count divided by eight.

A pair in a single residue class has integral neutral difference of squared norm divisible by 14 (divisible by seven because the difference has zero residue, by two because the sum of coordinates is zero). Squared norm 14 is a Fano vector. There is at most one eligible Fano line, and incidence by this possible difference is a matching: a vector of a fixed squared norm cannot have both its translates by +r and −r at that same squared norm for nonzero r. Select at least half the fields in this class with no such matched pair. The resulting sizes k may be taken as 4,11,14,15,17,20,23 for the seven values of m above.

For each of these k fields retain exactly 28 of its actual incidences. If d_i is the number of fields incident to the i-th of the m cocliques, ∑d_i=28k. The integer sum ∑ binom(d_i,2) is minimized by balancing the d_i, differing by at most one. Dividing this sum by binom(k,2) and taking a ceiling gives at least 14 in every m slice. This counts actual cocliques in a single graph, not independent per-site averages. The two fields it produces are distinct and not different by a Fano vector. Their difference and sum have squared costs totaling 120 by the parallelogram identity; the sum has charge four, so its cost is at least 44. The difference has cost at most 76, hence one of 28, 42, 56, 70.

At least one shared coclique contains at most one positive point from each field. For a fixed 230, at most seven middle cocliques have two positive points (six positive pairs and at most one duplication). Whenever all seven are present in the shared family, two of the seven must be the endpoints of the unique Fano line, by the earlier k=2 inverse. If both fields have seven such shared cocliques, the two sets therefore overlap on those endpoints and cover at most twelve cocliques. Otherwise they cover at most thirteen. Neither case covers fourteen.

## Replay

Use the identical public 107-coordinate rank-42 atlas and regenerated 57-coordinate joint table from the [28-middle certificate](../2026-12-22-rank42-28-middle-cocliques/README.md). Run:

```
python verify.py PATH_TO_ORIGINAL_107_ATLAS.json.gz PATH_TO_JOINT_ATLAS.json
```

The verifier rederives all join and site rows from the published orbit functions, checks signs and all 107 or 164 coordinates over exact rationals, and recalculates the incidence thresholds. The only import outside the standard library is through that sibling directory's original station enumerator, which requires python-flint. No optimizer is used. The gzip SHA-256 is 0d3b0101723e0f6a371a1a44ab3df06f9b52abe5416ea906a9f4f84b7f65afc8.
