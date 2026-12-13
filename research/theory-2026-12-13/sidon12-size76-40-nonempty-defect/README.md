# A nonempty defect set in the rank-ten, radical-preserving 36+40 split

**Scope.** Let S be a Sidon set of 76 points in binary twelve-space with at most 45 points on any affine hyperplane and point sum g≠0. On g⊥ put q(v)=#{x∈S:v(x)=1}/2 mod 2. Assume q has polar rank ten, q(a)=0 at its unique nonzero radical vector a, and the sections by a have sizes 36 and 40. Translate each section into ker(a) and project to X=ker(a)/⟨g⟩, retaining multiplicities. Assume the **40-list** has binary second-moment matrix ∑xxᵗ of rank two. Under precisely these assumptions, **Z is nonempty**. In particular the case λ=1/8, Z empty is impossible, with no extra hypothesis on the affine parity function or on the type of a partition.

## 1. The chart and the scalar deficit

Use [the section-rank theorem, §§1–2](https://github.com/mxym/math/blob/3dda7ecbdc9639507fc3509affe1b80912d5db46/research/theory-2026-12-12/sidon12-size76-rank-ten-hyperplane-incidence/rank-preliminaries.md) and [the signed-coset identity](https://github.com/mxym/math/blob/12a08fab6d27a80bb5115769cb6e668f47673b3c/research/theory-2026-12-13/sidon12-size76-q0-40-signed-coset/SIGNED.md). Write U,V for the unnormalized Walsh transforms of the 36- and 40-lists on X. The sign (−1)^(V/4) has mean 1/2. Its negative locus consists of the 256 frequencies restricting to a fixed nontrivial character ξ on the two-dimensional image W of the 40-list matrix. Use X=Y⊕W with dim Y=8. On this affine locus put

    s(z)=(−1)^(U(z,ξ)/4),     λ=(1/256)∑_{z∈Y*} s(z),
    Z={z∈Y*: U(z,ξ)=0 and |V(z,ξ)|=4}.

Let W={0,u,v,w=u+v}, with ξ(u)=ξ(v)=−1. For x∈X let m(x),ℓ(x) count unordered pairs of distinct indices of sum x in the 36- and 40-lists respectively. Put Bₓ=2m(x)+ℓ(x). The **scalar** D is a nonnegative integer deficit in these four X-direction counts, not a dimension or a count of distinct lifted points:

    D=(4−B_u)+(4−B_v)+B_0+B_w,           D+|Z|/4=24λ.

Here m(x)+ℓ(x)≤2 since x has only two lifts to ker(a); for x=0 only the nonzero lift g is available. The displayed equality is equation (2) of the signed-coset identity above. That note restricts λ to 0, 1/16, 1/8 and gives |Z|=6 at λ=1/16. The [zero-mean exclusion](https://github.com/mxym/math/blob/72314e7fc37877bf44043e888a672ae40d0af7cf/research/theory-2026-12-13/sidon12-size76-40-zero-signed-mean-excluded/README.md) removes λ=0. It remains to rule out λ=1/8 with Z empty.

## 2. Exhaustion at λ=1/8, Z empty

Now s has polar rank six and is constant on the cosets of its two-dimensional radical R in Y*. Let K=R⊥≤Y. Choose Y=K⊕B with dim B=2; this label space is unrelated to the direction counts Bₓ. By the [occupancy and cell lemma, §§1–2](https://github.com/mxym/math/blob/ffd93177f65da3fcae5755227fe54bcf472d77d5/research/theory-2026-12-13/sidon12-size76-40-positive-repeat-cut-identities/README.md), each of the four 40-list cells labeled by B has zero sum in X and size divisible by four. Their unordered sizes are (12,12,8,8), (16,8,8,8) or (12,12,12,4). These are lists, not necessarily sets on Y.

For t∈K* put p(t)=1 if s is positive there, and 0 otherwise. Of the four full values V(t,e,ξ), e∈B*, let k(t) count those of magnitude twelve. Let vᵢ(t) be the ξ-weighted Walsh sum on cell i at t and gᵢ=vᵢ/4 mod 2. The [common parity theorem](https://github.com/mxym/math/blob/46f7eb2c50f0007057efe773e271195080c002cf/research/theory-2026-12-13/sidon12-size76-40-positive-high-parity/README.md) supplies a single affine binary function L on K* with

    k mod 2=pL,                 ∑ᵢ gᵢ=1+2pL  (integer sum).

The exhaustive cases are the two constant functions and the class of nonconstant affine functions.

* [L identically zero](https://github.com/mxym/math/blob/3dfd3a8fd5bdedda6f1cb98c792856fd5941aaf5/research/theory-2026-12-13/sidon12-size76-40-positive-zero-affine-excluded/README.md): the four gᵢ one-sets partition K*. The cited proof collects the two profiles containing twelves and excludes the last sixteen-cell configuration. It does not assume that all marked cells are bounded by eight: the local eight-list bound follows from length, and a marked parity-zero entry is divisible by eight and has magnitude at most twelve.
* [L identically one](https://github.com/mxym/math/blob/439091f0e39dec87f5ff8bc831d27db9673be92f/research/theory-2026-12-13/sidon12-size76-40-constant-one-excluded/README.md): the four gᵢ+p (modulo two) one-sets partition K*. Here k is zero at p=0 and odd at p=1, so k≤3. The signed square sum ∑ᵢ(vᵢ/4)²=1+2k is at most seven. The cited proof covers the four-cell and sixteen-cell exclusions and closes the double-twelve profile.
* **L nonconstant**: on L=0 use the one-sets of gᵢ, and on L=1 those of gᵢ+p (sum modulo two), keeping the same labels. Each partition is on a five-dimensional affine space. The [corrected two-partition classification, §§2–3](https://github.com/mxym/math/blob/64d05b80fd276285ecf5663cb0d4a30b25342bf0/research/theory-2026-12-13/sidon12-size76-40-nonconstant-two-partitions/README.md) gives the following exhaustive alternatives by the number of empty parts in each half:

| Empty parts per half | Frequency partition | Exclusion |
|---:|---|---|
| 0 | Four parts of size eight in each half | [Type I](https://github.com/mxym/math/blob/d04085cbdf21dc741e34d74bb515a80025cf8260/research/theory-2026-12-13/sidon12-size76-40-type-I-excluded/README.md) |
| 1 | Nonempty parts of sizes 8,12,12 in each half | [Type II](https://github.com/mxym/math/blob/0d848d219a5302e98f4fdfeeefab649a66f4298f/research/theory-2026-12-13/sidon12-type-II-excluded/README.md) |
| 2 | Two complementary rank-four parts in each half | [Type III](https://github.com/mxym/math/blob/9c13707a4a4b703e84ea241bdbad81aecf7be53b/research/theory-2026-12-13/sidon12-size76-40-type-III-excluded/README.md) |

These part sizes concern frequencies, not the physical cell sizes. The three exclusions cover both possible weights 16 and 20 of pL. Read the earlier fixed versions with the [marked-magnitude correction and dependency check](https://github.com/mxym/math/blob/64d05b80fd276285ecf5663cb0d4a30b25342bf0/research/theory-2026-12-13/sidon12-marked-magnitude-erratum/README.md): a single marked cell can locally have magnitude twelve at k=4, only on L=0 and p=1. The extra square term is 128 times the indicator of k=4. It preserves the XOR constraint on marked eight-peaks. No such twelve occurs on L=1, in a cell of size at most eight, or in a cell whose first-half parity vanishes identically. The ordinary spectra are unaffected.

This exhausts L and proves the claim.

## 3. What remains open here

Only under the hypotheses at the start of this note, the signed-coset restrictions now leave the following necessary cases. The rank in the table is that of the polar form of the exponent of s on the eight-dimensional chart, not the rank-two matrix on X or the rank-ten form on g⊥.

| λ | Polar rank on the chart | Size of Z | D |
|---:|---:|---:|---:|
| 1/16 | 8 | 6 | 0 |
| 1/8 | 6 | 4 | 2 |
| 1/8 | 6 | 8 | 1 |
| 1/8 | 6 | 12 | 0 |

These four rows are not asserted to be realizable. The proof for empty Z does not apply to them. This synthesis uses the cited results without new computation; it neither excludes rank two in general nor changes the overall bounds 66–76.
