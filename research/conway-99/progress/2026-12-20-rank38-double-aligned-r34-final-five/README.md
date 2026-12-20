# The remaining five nonsquare rank-34 endpoints in the connected double-alignment catalogue

Zhang, Yongxian.

Assume that a strongly regular graph with parameters (99,14,1,2) has Seidel-equivalent Gram rank 38 over F7. The following five fully specified triangle-neighbourhood shells cannot occur. Together with [30_21](../2026-12-20-rank38-double-aligned-endpoint-30-21/README.md) and [26_28](../2026-12-20-rank38-double-aligned-endpoint-26-28/README.md), these cover **all seven** endpoints of the connected, 1,116-endpoint double-alignment catalogue whose old principal rank is 34 and whose regular determinant is nonsquare. The numerical subscripts are rooted catalogue keys, not graph counts. No global symmetry is imposed. This result is not an exclusion of the rank-38 graph.

Label three old root vertices, then three wings P,Q,R of size twelve. In each wing i is mated to i xor 1. The transverse links are P_i–Q_i, Q_i–R_i and R_i–P_pi(i), in zero-based indices. This defines every old edge. The eight ray identifiers for each shell refer to the eight explicitly listed homogeneous directions in its input JSON, not common coordinates on the five different shells.

| endpoint | final permutation pi | exact negative round ray | exact physical price ray | ordered cap pairs exhausted on other rays |
|---|---|---|---|---:|
| 2_0 | 2, 3, 4, 5, 6, 8, 0, 9, 10, 11, 1, 7 | 0 | none | 84,384 |
| 23_7 | 2, 4, 1, 5, 7, 8, 9, 10, 6, 11, 0, 3 | 6 | 0 | 136,536 |
| 25_10 | 3, 5, 0, 7, 1, 9, 2, 10, 4, 11, 6, 8 | 2 | none | 186,952 |
| 30_10 | 2, 4, 1, 6, 3, 9, 0, 10, 7, 11, 5, 8 | 2 | 7 | 172,052 |
| 38_7 | 2, 4, 5, 7, 6, 8, 9, 10, 1, 11, 0, 3 | 2 | 7 | 204,404 |

Each row excludes the whole specified 39-point shell. Across the five proofs the combinatorial star test is needed on 32 rays and excludes 784,328 ordered physical cap pairs. The tables have not been divided by symmetries of the shell. The number of pairs is not a runtime or a number of whole graphs.

### The two steps

Write G=3I−A+4J modulo seven. Its regular determinant is square under the stated rank-38 assumption. For each given shell this checker recovers a regular 34-dimensional old block of nonsquare determinant, and a two-dimensional space H of root-neutral harmonic vectors on the 36 wing sites. After the three root-column relations are removed, kernel directions on the 39 old labels are represented by H (subtracting the roots is possible because the three-by-three root coefficient matrix of (3I−A)e_r has nonzero determinant modulo seven). Their true images lie in the totally isotropic radical of the old span in the complementary nonsquare four-space. It has Witt index one, so at least one of the eight rays h in H gives a true relation: every actual far word w has sum of h over w equal to zero. At least one ray in each input fails the scalar round budget; hence H does not vanish identically. Under a proposed lost ray h every k independent of it has a nonzero true isotropic image. There is no assertion that an integer vector divided by seven belongs to a particular lattice.

* **Scalar checks.** Let D=C C^t be the physical 36-by-36 far-contact pair budget, computed from the SRG square identity. Each far vertex touches two sites on each shore; each nonmate pair on the same shore labels exactly one far vertex, so no six-site word can occur twice. For the integer round certificates, the prescribed shift makes (sum_{i in w}K_i−b)/7 an integer on every candidate word. Its binomial coefficient of order two is nonnegative even for a negative integer input. Summing it using D gives the strictly negative required total printed by check.py. In three rays the physical incidence-and-pair price in the JSON is used instead: the cost of all target counts exceeds the sum of the positive prices of *all* candidate words, even taking every candidate at most once. The three exact comparisons are 23_7 ray 0: 7966 > 1368; 30_10 ray 7: 7996 > 3380; 38_7 ray 7: 8011 > 4839. No LP or floating-point solver is called.
* **Remaining rays.** Work in the nonsquare four-space with norm 2ab+c²+d², sending the nonzero known isotropic image of k to (0,1,0,0). Hence each word has known coordinate a and known squared norm from the old regular projection. For details of the 784 mark-preserving coordinate maps, all 16,975 ordered two-vector orbit representatives, exact pair equations, outward-rounded real PSD filters, and complete ten-neighbour-star search, see [the companion model and its positive controls](../2026-12-20-rank38-double-aligned-endpoint-26-28/README.md). This is exactly the same algorithm and code, with one change in mathematical inputs: k is ray 1 if h is ray 0 and ray 0 otherwise. We did not assume that any of the 60 physical far vertices lies in any global automorphism orbit. The search chooses one fixed old site with two old transverse neighbours not adjacent to each other. The two corresponding far caps must exist and be different. The other eight far neighbours must induce four disjoint matching edges and satisfy the exact near-site contact budgets for the fixed center. Failing this necessary star excludes the shell under that ray.

### Reproduction

From this directory, Python 3.9+, NumPy, Node 18+. The scalar and accepted run receipts need only the Python standard library:

```sh
for f in input-*.json; do python3 check.py "$f" && python3 receipt.py "$f" || exit 1; done
```

For a full deterministic replay from source, use the **unmodified** generate.py and star.js in the linked 26_28 companion directory. Each input stores its per-first-cap rows as base64-wrapped zlib JSON, not just aggregate counts. receipt.py compares all row identifiers, cap candidate multiplicities and five final gate counts. The last two gates (complete star or timeout) must both be zero. For example, on a Unix shell:

```sh
set -e -o pipefail
engine=../2026-12-20-rank38-double-aligned-endpoint-26-28
for f in input-*.json; do
  for ir in $(python3 -c 'import json,sys; print(*[i for i,row in enumerate(json.load(open(sys.argv[1]))["fibers"]) if row["proof"][0]=="STAR"])' "$f"); do
    echo RAY "$ir"
    OPENBLAS_NUM_THREADS=1 python3 "$engine/generate.py" "$f" "$ir" | node --expose-gc "$engine/star.js"
  done > "$f.replay.txt"
  python3 receipt.py "$f" "$f.replay.txt"
done
```
