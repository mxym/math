# The constant-one chart cannot have a sixteen-cell

Keep the [constant-one hypotheses](https://github.com/mxym/math/blob/ba85260baf9fbd4bd3a06c7afe0cc5c08ce9acc5/research/theory-2026-12-13/sidon12-size76-40-constant-one-partition/README.md): a binary Sidon set of size 76 in dimension twelve, width at most 45, nonzero sum g, second-weight-bit polar rank ten, q(a)=0 at the nonzero radical element, split 36+40, projected 40-side rank two, λ=1/8, Z empty and L identically one.

**Conclusion.** The profile 16,8,8,8 is impossible. With the earlier exclusion of 12,12,12,4 this leaves 12,12,8,8 under these hypotheses. We do not exclude that profile or any nonconstant L.

## 1. Five necessary positions

We work on the projected list in Y=K⊕B₀, with dim K=6 and dimension-two cell label space B₀. Use the [fourteen-position normalization](https://github.com/mxym/math/blob/169bd02b7e4f00eb0717e6f9e4c0699b196033ea/research/theory-2026-12-13/sidon12-size76-40-constant-one-fourteen-positions/README.md). The functions and bit conventions in proof.py are copied unchanged from that proof. For clarity J swaps adjacent bits, B(x,y)=⟨Jx,y⟩, Q(x)=x₀x₁+x₂x₃+x₄x₅. A selector in low d bits of the frequency space gives a normal plane E of physical vectors x on which all its endpoints t agree. The selected negatives N are the nonzero vectors of E with Q(x)+⟨t,x⟩=1, and r=12−2|N|. For all cells here r is 6 or 10. Each E is nondegenerate under B; its orthogonal complement A is the image of the cell second moment

    M = J + xyᵗ + yxᵗ,    E=⟨x,y⟩.

We use the five rows in the table below, with P denoting the sixteen-cell. The last column refers to the four selectors in the order listed; d=2 for row 0, otherwise 3.

| ID | selectors | r | position of P (one-based) |
|---:|---|---|---:|
| 0 | 0,1,2,3 | 10,10,10,6 | 4 |
| 1 | 04,15,27,36 | 10,10,10,6 | 4 |
| 2 | 04,15,27,36 | 10,10,10,6 | 3 |
| 3 | 04,16,27,35 | 10,10,10,6 | 4 |
| 4 | 04,16,27,35 | 10,10,10,6 | 3 |

All subsequent tests use ordinary sums and Walsh transforms on K, with the actual index multiplicities. For each cell X write F_X(t)=∑_{x∈X}(−1)^⟨t,x⟩. These are the transforms on the trivial W-sheet. For t≠0 the four full 40-list extensions have values 0,±8 by the signed-coset hypotheses. Therefore the four F_X(t) have squared sum at most 64, and their sum is divisible by eight. Each F_X is divisible by four by the individual zero sums. In particular any eight forces all other cells zero there. An eight-cell has magnitude eight at exactly the nonzero frequencies Jn with n∈N, apart from the principal frequency, by §4 of the constant-one partition result.

Recall the [singleton shape result](https://github.com/mxym/math/blob/6f5d2fd8076945ce9ccc7f060a5104c27e3f5aef/research/theory-2026-12-13/sidon12-size76-40-constant-one-singleton-shapes/README.md). On projection to Y there are precisely three doubletons. When r_P=6, all three are in P and its ten singletons meet some coset of A_P in at least six points. When r_P=10, P has twelve singletons and two doubletons; the last doubleton is in the small cell with r=6.

**Parallel row 0.** The common normal plane E has three distinct singleton negative sets from the three eight-cells (their selectors differ), exhausting its nonzero vectors. Thus F_P vanishes on all three nonzero members of J E, the annihilator of A_P. By four-character inversion P has exactly four entries in each A_P coset, contradicting the preceding lower bound six. This is independent of all relative translations.

## 2. Actual projected dictionaries

For rows 1–4 fix the one common K above. We enumerate the three smaller cells using §4 of the fourteen-position proof. When r=10 these cells are injective, with ten representatives each: all unordered orthogonal splittings of A into nondegenerate planes L,T give L ∪ (n+T) for N={n}. The small cell with r=6 has a six-point cap in A plus a doubleton in A outside that cap, with ten choices. The implementation uses the six-point minority set of Q on A, checking its second moment directly on every basis vector. Its translation class is unique for this moment. The code first constructs the larger dictionary of the fourteen-position proof and retains exactly these multiplicities. It checks all nonprincipal magnitude-eight positions and removes triples with a clash at such a position (another cell nonzero).

Let C denote the singleton set of P. For each position we generate its necessary shapes up to translation. Its moment equals M_P and its sum is zero since the doubles cancel over the binary field. In this paragraph write A=A_P, E=E_P and use K=A⊕E.

* **r_P=6, ten in one coset.** The complement in that coset is a six-cap of matrix M_P because the full four-space has moment zero. There is one translation class. The code checks all six-point subsets of A with zero sum, grouped by matrix, finding 28 matrices and exactly one translation class for each.
* **r_P=6, six and four.** Translate the six-cap to the fixed representative in A with moment M_P plus the moment of the other plane. The latter's direction L is isotropic in A; all fifteen such planes are used. The plane can occupy any nonzero label of E and its offset in A is chosen modulo L. This gives 15·3·4=180 more representatives.
* **r_P=10, three planes.** The odd coset of the pair histogram of C in §4 of the singleton shape proof is n+A, with N={n}. Indeed it is the support of the sign transform of the parity function g_P. On the radical J E the derivative at Jx is 1+Q(x)+a_P(x) for nonzero x in E, by the partition proof. This equals B(x,n) since it is zero at n and one at the two other nonzero points. Consequently every vector in the sign transform support lies in n+A, giving equality by its size. Thus the unique two planes with complementary directions L,T must occupy cosets differing by n. Enumerate unordered complementary pairs and translate to put L in label zero and T in label n. Their offsets can be made zero simultaneously by one translation in A since L+T=A. The third direction meets each in a line, so is spanned by x∈L∖{0}, y∈T∖{0}. Retain the required total moment. The last plane may have either remaining label and any of four offsets modulo its direction. This gives 720 representatives.

These counts are for a necessary dictionary. Individual representatives are not claimed to admit the required signed lifts. The code checks the matrices, sums and distinct translation classes.

## 3. The one relative shift and the off-label parity equations

Label P by 0 and the three small cells by 1,2,3 in their order after P is removed from its row. Relabeling four labels is affine. For arbitrary translations of the four chosen cell representatives, a common translation plus a shear B₀→K can undo those of the three small cells, since their labels are affinely independent. The remaining position of P is a single shift u∈K. Write the **unshifted** list of P as C with two further copies of each member of an unknown set D of b distinct points disjoint from C, where b=3 or 2 respectively. In the actual list all of P, including its doubles, is translated by u.

For lists A₁,A₂ in K let c(A₁,A₂) denote the parity histogram of sums of pairs of indices, one in each list. Off label difference zero all pair counts are even, by the [occupancy lemma](https://github.com/mxym/math/blob/ffd93177f65da3fcae5755227fe54bcf472d77d5/research/theory-2026-12-13/sidon12-size76-40-positive-repeat-cut-identities/README.md). Contributions from doubles in P cancel in this parity test. For the small lists X₁,X₂,X₃ the equations are

    translate_u c(C,Xᵢ)=c(Xⱼ,Xₖ),       {i,j,k}={1,2,3}.

Every one of the 64 shifts is tested for the three simultaneous equations; no additional orbit reduction is used.

## 4. The double positions and the phase test

Write s for the XOR of D in the unshifted coordinates. For every t we have

    F_P(t)/4 mod 2 = (F_C(t)+2b)/4 + ⟨t,s⟩ mod 2,
    F_P(t)/4 mod 2 = ∑ᵢ F_{Xᵢ}(t)/4 mod 2.

The first follows by expanding twice each character contribution, the second by the eight-divisibility of the total. Translation multiplies F_P by a sign and does not affect these parities. Thus the six unit frequencies determine s uniquely. The Python code also checks that all 64 parity equations give that linear function. No locations are inferred from a count alone.

* For b=3 the only possible D are s plus the three nonzero members of a plane R. Indeed translating the three entries by s gives three distinct vectors summing to zero, none zero. Test all 651 planes with the disjointness requirement. With χ_t(x)=(−1)^⟨t,x⟩ the unshifted transform is

      F_C(t) + χ_t(s)(8·1_{t annihilates R}−2).

* For b=2, s must be nonzero and D={x,x+s}, with x the smaller member. Test the 32 pairs and exclude intersections with C. The formula is

      F_C(t) + 2χ_t(x)(1+χ_t(s)).

The magnitude limit on F_P at each nonzero t is eight if the three small coefficients vanish and four otherwise. In particular this bound is still necessary when one small coefficient has magnitude eight. In the latter case the parity equation already forces zero. The Python screen marks all D meeting these requirements by bit masks, indexed either by lexicographically sorted triples of nonzero plane elements or by x. If all three small coefficients have magnitude four, F_P must also have magnitude four. Their four signs in the actual coordinates, i.e. after multiplying F_P by χ_t(u), must have negative product: otherwise a label character aligns the first two small signs to P and automatically aligns the third, giving a forbidden magnitude sixteen.

## 5. Two checks

The first script tables.py uses common.py and proof.py, and writes three tables per index: stages gives the three consecutive eight-lists, shapes gives C, and even gives the two zero-based row numbers and a bit mask with bit u for each allowed shift. The script screen.py performs the double-location and sign tests above; partial lists the two indices, s, the shift mask and the surviving D mask before phase. All open files end empty.

The separate C++ program reads stages and shapes as its inputs and compares its own complete parity equations to even, including the absent rows. It derives s from the six unit frequencies, then loops over **literal** increasing pairs or increasing triples with the prescribed sum, disjoint from C. It forms P itself and sums the characters of its sixteen entries, demanding the four-cell squared sum at most 64 and the sum divisible by eight at every nonzero t. Each remaining position is expanded into the actual forty-entry list on Y, with labels in the two high bits. The code scans the 255 nonprincipal characters directly until the first violation. Each literal record contains the two input indices, u, the conflicting frequency, its Walsh value and all forty entries.

| ID | small triples | C shapes | even rows | shifts | literal D before magnitudes | after magnitudes (rows with D) | actual shifts after magnitudes | after signs |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 600 | 181 | 8064 | 36864 | 3101184 | 0 | 0 | 0 |
| 2 | 216 | 720 | 13824 | 55296 | 274944 | 0 | 0 | 0 |
| 3 | 216 | 181 | 1464 | 3552 | 581616 | 24 | 96 | 0 |
| 4 | 216 | 720 | 3456 | 9216 | 73728 | 0 | 0 | 0 |

The D count is per accepted (small triple,C) row before expanding its shift mask. Each of the 24 amplitude survivors has exactly one D. The 96 full frequency conflicts are 18 values −16 and 78 values +16. Together with row 0 this proves the conclusion.

## 6. Reproduction

Use Python 3.10 or newer with assertions on, and C++17 with the GNU parity and population-count builtins. In a fresh directory containing README.md, SHA256SUMS, all four .py files and literal.cpp run:

```
set -e
for s in tables screen; do
    python3 -BS "$s.py" >"$s.log"
    echo $? >"$s.exit"
done
g++ -std=c++17 -O2 literal.cpp -o literal
./literal >literal.log
echo $? >literal.exit
sha256sum --check SHA256SUMS
```

The archive retains all raw row tables and terminal records. These are finite necessary-condition checks for the stated branch; the final contradiction needs no further lifting from Y.
