# Excluding the zero-affine function on the empty-defect positive rank-six chart

Let S be a binary Sidon set of size 76 in dimension twelve with affine hyperplane width at most 45 and nonzero sum g. Suppose the second weight bit on g⊥ has polar rank ten and vanishes at the nonzero radical element a. Assume the split by a has sizes 36+40 and the 40-list on X=ker(a)/⟨g⟩ has second-moment rank two. Use the [positive chart and its parity function L](https://github.com/mxym/math/blob/46f7eb2c50f0007057efe773e271195080c002cf/research/theory-2026-12-13/sidon12-size76-40-positive-high-parity/README.md) with

    λ = 1/8,      Z empty.

**Conclusion.** L cannot be identically zero. In particular the number of positions in K* with an odd number of marked magnitude-twelve extensions is 16, 20 or 36. We do not exclude any of these remaining possibilities, any nonempty Z, or the entire projected rank-two case.

## 1. Reduction to one position

Suppose L is zero. By the [occupancy result](https://github.com/mxym/math/blob/ffd93177f65da3fcae5755227fe54bcf472d77d5/research/theory-2026-12-13/sidon12-size76-40-positive-repeat-cut-identities/README.md), use X=Y⊕W and Y=K⊕B, with K a six-space and W,B two-spaces. Each of the four cells labeled by B has zero sum and size divisible by four. At most three pairs of indices on the 40-side project together in Y. Every nonzero Y direction occurs in at most eight unordered index pairs, and the parity of the histogram on Y is the indicator of K.

The profiles [12,12,8,8](https://github.com/mxym/math/blob/d96b812f278f9d9feeac5a1e02f2e348c494460b/research/theory-2026-12-13/sidon12-size76-40-positive-zero-L-no-12-12-8-8/README.md) and [12,12,12,4](https://github.com/mxym/math/blob/cf30a92cfff41e9134189af25d26824a433e5a73/research/theory-2026-12-13/sidon12-size76-40-zero-affine-four-cell-excluded/README.md) were excluded separately. For 16,8,8,8 the [sixteen-cell proof](https://github.com/mxym/math/blob/37390410a0ff91a0efa582113741e316e566aff4/research/theory-2026-12-13/sidon12-size76-40-zero-affine-sixteen-even/README.md) forces the signed parity weight of the large cell to be zero, and the [two-axis proof](https://github.com/mxym/math/blob/a78d295940330d92db6137efc5387ce49ae3ca3a/research/theory-2026-12-13/sidon12-size76-40-two-punctured-axes/README.md) then gives weights 16,16,32 for the three eight-cells. In the same six-space for all four lists, the large cell is

    P = (U∖{0}) ∪ (V∖{0}) plus two copies of p,       K=U⊕V, dim U=dim V=3.

By [the off-axis proof](https://github.com/mxym/math/blob/16ff314b6e10ca00ed598eeaccf5851f10740333/research/theory-2026-12-13/sidon12-size76-40-double-point-off-both-axes/README.md) we may assume p is off both axes. Choose common bit coordinates with U low and V high, normalizing p=9. We label P by zero and the smaller cells by 1,2,3. The change of axes transports every other cell and mark; the tests below need only the projections in Y. No independence of the four W assignments is assumed.

## 2. Necessary tests and input lists

For a projected list I in K write

    F_I(t)=∑_{y∈I}(−1)^(t·y),     M_I=∑_{y∈I}yyᵗ,     A_I=im M_I.

All lists retain multiplicities. These are the trivial W-sheet transforms. As in §1 of the sixteen-cell proof, each full nonprincipal extension is 0 or ±8. The four cell transforms are divisible by four. At nonzero t their squared sum is at most 64, so an eight forces the others zero, and their magnitude-four masks XOR to zero (their total is divisible by eight). For an eight-cell, writing D for the direction space of its affine span, its frequencies of magnitude eight are exactly H=D⊥, including zero.

The two weight-16 cells have rank-two M_I and their planes A_I meet nontrivially: their signed parity one-sets are disjoint affine cosets of the respective annihilators. As proved in §2 of the sixteen-cell proof for weight 16 and §4 of the two-axis proof for weight 32, the following projected lists up to translation suffice:

* G: D has dimension four, A is a plane in D, k any nonzero element of A. Choose s completing k in A, and x,y projecting to a basis of D/A. Use {0,k} + {0,x,y,x+y+s}. This is the cylinder; every such projected shape for fixed D,A,k is a translate. This last assertion uses the transversal count in the sixteen-cell proof, not separate linear changes for different cells.
* B3/B4: D has dimension three/four respectively, A a plane in D, k nonzero in A for B3 or in D∖A for B4. Use all four points of A plus two copies each of x and x+k, taking x outside ⟨A,k⟩ in D. This includes all possible x up to translation by A and exchanging the two doubles. A B list uses two projected coincidences.
* F: a whole three-space D, only for weight 32.

Since P uses one coincidence, at most one B list can occur. Thus one of the weight-16 cells is G. Permute the three nonzero labels by a linear automorphism of B so cell 1 is such a G, cell 2 is the other weight-16 cell and cell 3 has weight 32.

## 3. Common-coordinate coverage

The script `single.py` generates every subspace H of dimension two or three in K*, by extending with every outside vector. It keeps those H whose nonzero frequencies are zeros for P, sets D=H⊥, and runs through all choices above in those actual coordinates. It removes lists with a nonzero transform at a magnitude-eight nonprincipal frequency of P, then lists whose within-cell pairs together with P would exceed eight at some nonzero K direction. These tests are translation invariant.

| shape | after H | spectra | capacity |
|---|---:|---:|---:|
| G | 8,190 | 1,530 | 1,518 |
| B3 | 504 | 144 | 144 |
| B4 | 32,760 | 504 | 504 |
| F | 24 | 24 | 24 |

For the **first G only**, take the 24 invertible maps fixing the first basis vector on each three-space (choose a second vector outside its line and a third outside their plane). Combining the two maps with or without interchange gives 1,152 actual linear maps fixing the P list. These carry the first G to eleven representatives modulo translation. The file firstmaps.txt gives one row for every first G: representative index, target index, images of six basis vectors in order from bit 0 to bit 5, and one translation sending the image of the representative to the target list. All these records are checked on literal lists. The lookup uses the least sorted translate containing zero, obtained by translating by each list entry. The coverage does not rely on the action being the full symmetry group.

Any map used to put cell 1 in the representative family is applied to **all** coordinates in K. The translated first list and the other two transformed lists admit translations r₁,r₂,r₃ to/from their stored representatives. A shear from B into K killing r₁,r₂ on the first two independent labels leaves P fixed and puts u=r₁+r₂+r₃ on cell 3. Thus testing all 64 u suffices for every triple. The true physical lists in Y are then

    (P,0),   (X₁,1),   (X₂,2),   (X₃+u,3).

## 4. Three-way test

The script `join.py` uses all eleven first representatives against all second lists other than F, requiring the two polar planes to meet and respecting the nonzero magnitude-eight conflicts. It retrieves every possible third list by the exact XOR of the three known magnitude-four masks. It checks magnitude-eight conflicts, the B budget and the sum of all four within-list pair counts at each nonzero direction of K.

For lists A,D let c(A,D) be the binary parity mask of sums of all choices of one index from A and one from D. Since the pairs involved have different labels, every unordered pair in one such pairing is counted exactly once. The parity requirement off K at each of the three nonzero label differences gives, for {i,j,k}={1,2,3},

    translate_u c(P,Xᵢ) = c(Xⱼ,Xₖ).

The same u must work in all three equations. The code constructs every matching shift for each mask by direct translations and intersects the three shift sets; even.txt records every nonempty result as the three zero-based indices into rows.txt and a shift mask in hexadecimal, bit u selecting the corresponding shift.

Finally, where all four F values have magnitude four, their sign product at the actual shift must be negative. If it is positive there is a label character aligning the first two eight-cell signs with P, and then the third aligns as well, since label 3 is the sum of labels 1 and 2. The full transform is therefore ±16 at a nonprincipal frequency, impossible. Translation changes the unshifted product by (−1)^(t·u). Each failed displacement is recorded in denied.txt by the same three row indices, u, a full Y frequency (low six bits for t and high two for the aligning character), and the actual full Walsh value.

| stage | count |
|---|---:|
| first two cells | 5,038 |
| triples before joint capacity | 36,574 |
| after joint capacity | 33,982 |
| triples with some simultaneous even shift | 248 |
| actual simultaneous shifts | 3,968 |
| after four-sign test | 0 |

The 248 triples split as 240 G/G/G, four G/G/B3 and four G/B3/G. The standalone `literal.py` checks all first-cell maps, then takes each of the 248 triples through all 64 shifts. It counts all 780 unordered index pairs on the forty-point Y list directly, recovers the entire even shift mask and verifies each indicated Walsh conflict by direct summation over the forty entries (1,800 values −16 and 2,168 values +16). It imports neither search module. No further condition on W is used. This contradiction completes the exclusion of L identically zero under the stated hypotheses.

## 5. Reproduction

Copy the three Python files, README.md and SHA256SUMS to a fresh directory. Run with Python 3.10 or newer, assertions enabled:

```
set -e
for s in single join literal; do
    python3 -BS "$s.py" >"$s.log"
    echo $? >"$s.exit"
done
sha256sum --check SHA256SUMS
```

Compare the logs, exits and five generated text files against the manifest, including README.md when checking the entire package. The terminal verification alone uses literal.py, rows.txt, reps.txt, firstmaps.txt, even.txt and denied.txt.
