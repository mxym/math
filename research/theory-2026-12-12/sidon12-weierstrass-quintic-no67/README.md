# A quintic Weierstrass family over F64 has no 67-point binary Sidon subset

Author: Zhang, Yongxian.

**Theorem.** For every polynomial f of degree exactly five over F64, every binary Sidon subset of
`{(x,y) in F64² : y²+xy=f(x)}` has at most 66 points. Binary Sidon means that the XOR of any four **distinct physical points** is nonzero. The full curve itself may contain as many as 89 points. This result does not exclude a 67-point Sidon set in general, does not give a matching 66-point example in this quintic family, and does not cover higher-degree curves or arbitrary plane quintics.

## Exact reduction to 24,576 coefficient groups

Write f(x)=a₅x⁵+a₄x⁴+a₃x³+a₂x²+a₁x+a₀, with a₅≠0. Choose a fixed μ of absolute trace 1. Set
$
 y'=y+cx²+dx+e,qquad c²=a₄,quad e=a₁,quad d²+d=a₂+\operatorname{Tr}(a₂)μ .
$
The last equation is soluble because the right side has trace zero. The change is a bijective affine map of the **binary** vector space F64² (squaring is F2-linear), not necessarily an F64-affine change of algebraic curves. Adding cx²+dx+e to y adds exactly
$
 c²x⁴+cx³+(d²+d)x²+ex+e²
$
to y²+xy. Thus the x⁴ and x coefficients vanish and the x² coefficient becomes 0 or μ. Next apply the linear scaling (x,y')=(λX,λY), λ≠0, and divide by λ². Its leading coefficient is a₅λ³, and the three multiplicative cube classes exhaust the normalized possibilities. Under this scaling the x² coefficient does not change. The x³ and constant coefficients are unrestricted. Therefore the enumeration of 3·64²·2=24,576 groups covers every input. All the transformations preserve four-point binary XOR.

The verifier uses F64=F2[t]/(t⁶+t+1) with the usual binary integers for coefficients. It independently constructs the three cube classes, with representatives 1,2,4, and the trace-one representative μ=32. For x=0 there is the unique square root of the constant. For x≠0, y/x solves Z²+Z=f(x)/x², hence exactly two y values exist precisely when the latter has trace zero. The program uses the trace criterion to get the raw size and reconstructs both physical roots using the literal field table. There are exactly 9,753 groups with raw size ≥67; the other 14,823 are immediate. Raw sizes ≥67 and counts:
```
67:2430 69:1896 71:1545 73:1352 75:882 77:618
79:496 81:249 83:132 85:90 87:45 89:18
```

## Exact exclusion of all 9,753 physical curves

A proposed Sidon subset of size ≥67 must delete at most n−67 points from the actual curve of size n. In either mode below, four-sets are real distinct coordinate pairs, not roots counted with multiplicity or projected labels.

* 9,711 cases have n−66 **pairwise disjoint** four-sets of XOR zero. The program builds every real four-set from equal pair sums, once in the sorted partition i<j<k<l with the pair (i,j) seen before (k,l); the equal sums in that partition are necessary and sufficient for total XOR zero. The greedy/recursion routines discard used physical indices. On each case they produce a packing of length n−66, so at least n−66 deletions are required. If the bounded packing routine did not actually find one, the verifier would stop at an assertion; the bound is not itself counted as evidence. This mode has n≤87.
* Exactly 42 cases use listed **positive integer** weights on distinct-point zero-XOR four-sets (24 cases at n=87 and all 18 at n=89). The verifier checks each edge's increasing physical indices, the XOR in the actual curve, positivity, the exact total W and the exact maximum vertex load C. Any blocking set D has W≤∑_{x∈D}load(x)≤C|D|, even when a weighted edge meets D multiple times. The exact listed weights satisfy W>(n−67)C in all 42 cases. The smallest positive integer slack is 225. Weights were obtained and rounded in preprocessing, but the proof depends solely on the displayed integer data and their rechecks. No solver is required by the verifier.

## Reproduce

Download and extract [quintic-repro.tar.gz](quintic-repro.tar.gz). Archive SHA-256: `6c9873f8eb25c27c6fb3af4da813885981434cab258e01665663119d591f620f`. The archive contains the fixed verifier, receipt, full proof and per-file hashes.

```sh
g++ -std=c++17 -O3 verify.cpp -o verify
./verify
```

Use a compiler with the standard GNU integer extension `__uint128_t`; do not compile with `-DNDEBUG`. The executable must reach `EXACT SEAL dual/pack/all 42/9711/9753` and exit zero. The term “pack” here denotes actual successful packings, not calls to the search. The source's `calls` counts some unsuccessful branches along these successful searches. No long external inputs are required.

The coordinate change above takes this particular family when deg f=4 to a polynomial of degree at most three; no general new quartic-curve statement is claimed. This is a separate construction exclusion from the published binary-sidon upper bound for the ambient space; it does not change the interval 66–76.
