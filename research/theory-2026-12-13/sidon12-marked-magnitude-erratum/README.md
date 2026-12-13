# Correction: a single marked cell may carry magnitude twelve in the local test

This corrects the local inference in [the nonconstant two-partition proof, §1](https://github.com/mxym/math/blob/b12894a26d1865d08642d50b3069dd43a650f4c3/research/theory-2026-12-13/sidon12-size76-40-nonconstant-two-partitions/README.md#1-the-partitions-and-the-high-positions) and its use in two other notes. Use that proof's hypotheses and notation. These are the four **marked cell** transforms vᵢ on K*, not the unmarked transforms or the four full marked extensions V. In particular we are in the λ=1/8, empty-Z chart with L nonconstant.

## 1. Replacement for the magnitude paragraph and signed inversion

In §1, replace the paragraph beginning “Here is a common location constraint” through the end of §1 by the following.

At a fixed t write k for the number of magnitude-twelve extensions. By [the parity theorem](https://github.com/mxym/math/blob/46f7eb2c50f0007057efe773e271195080c002cf/research/theory-2026-12-13/sidon12-size76-40-positive-high-parity/README.md),

    ∑ᵢ (vᵢ/4)² = 1+2k,       ∑ᵢ gᵢ = 1+2pL

as integers, with k=0 when p=0. The integer squares alone do not exclude a single magnitude twelve. Such a magnitude forces k=4, all other cells zero, and the unique nonzero cell odd. Thus p=1 and L=0, and Aᵢ=1 at its position. Conversely for k=4 all four full extensions are ±12. Their sign pattern is a label character up to overall sign or has an odd number of negatives. In the latter case the four inverse values have magnitude six, impossible since each vᵢ is divisible by four. In the former case there is exactly one nonzero vᵢ of magnitude twelve. This is a local possibility, not an assertion that such a list exists.

Let J₁₂={t:k(t)=4}. Away from J₁₂ the cell magnitudes are in {0,4,8}. The sets Hᵢ={t:|vᵢ(t)|=8} are disjoint: two eights would already contribute eight to the squared sum in units of four, forcing k=4, just treated. Their union H lies in the positive set. A cell of magnitude eight has gᵢ=0, so Hᵢ is outside Aᵢ on S₀ and inside Dᵢ on S₁. We still have

    |pL| = 16+4(c+Q(T) mod 2),          XOR H = z.

The first formula follows by character expansion. For the second, the corrected identity is

    ∑ᵢ vᵢ² = 16∑ᵢ gᵢ + 64·1_H + 128·1_{J₁₂}.

Indeed 12²−4²=128. Inverting on K gives, for signed within-cell counts ℓ⁻,

    40δ₀+2ℓ⁻ = 16δ₀ + (1/2)widehat{pL} + widehat{1_H} + 2 widehat{1_{J₁₂}}.

The [occupancy lemma](https://github.com/mxym/math/blob/ffd93177f65da3fcae5755227fe54bcf472d77d5/research/theory-2026-12-13/sidon12-size76-40-positive-repeat-cut-identities/README.md) gives odd ℓ⁻ everywhere, including at zero. Writing ε=(−1)^c gives

    widehat{pL}(x)=16(δ₀(x)−εδ_T(x))+2((−1)^Q(x)−ε(−1)^Q(x+T)).

Consequently widehat{1_H}(x) is congruent modulo four to

    2(1+c+Q(T)+⟨x,z⟩−|J₁₂|),

since all Walsh coefficients of an indicator have the parity of its size. Subtraction from the value at zero cancels the new term, and gives XOR H=z. In particular H has even intersection with each half since z annihilates T and |H| is even.

## 2. Two dependent textual changes

* In [the Type II frame proof](https://github.com/mxym/math/blob/8c4c4800e5f3d776bd02c0e25cca2390b8419b8c/research/theory-2026-12-13/sidon12-type-II-two-plane-reduction/README.md), replace the sentence “The marked magnitudes are 0,4,8, and marked peaks of magnitude eight occur only at p=1.” at the end of the introduction by: **On S₁, and also everywhere for any cell of size at most eight, marked magnitudes belong to {0,4,8}. Marked peaks of magnitude eight occur only at p=1. A single marked magnitude twelve can occur in the local test only on S₀ at p=1.**
* In [the Type III low 4+12 note, §4](https://github.com/mxym/math/blob/bc9b06e7d1055dd6118d7eea09df003934b38d16/research/theory-2026-12-13/sidon12-size76-40-type-III-low-four-twelve/README.md), replace the last paragraph beginning “For completeness” by: **Let h and j count the positions of marked magnitudes eight and twelve, respectively, across the two high cells. The combined marked parity weight is 32+2·20=72 since on S₀ the first-half parts are complementary. The combined sum of squares is 64·(24−2)=1408 by signed Parseval, since the unique high coincidence has negative product. It is also 16·72+64h+128j. Dividing by 16 gives 72+4h+8j=4·24−8, hence h+2j=4. These positions are all on S₀.** This replaces the unneeded assertion h=4. The accompanying controls.py uses only the two low cells and alternative low representatives; it has no input or filter for h on the two high cells. Its bound eight on the low twelve is justified below, and both nontrivial positive sheets have their own bound eight.

## 3. Dependency check

The partition proof in §§2–4 uses the binary parities and the paired partitions, not absence of J₁₂. A low cell with Aᵢ identically zero cannot carry marked magnitude twelve **anywhere**: on S₀ such a magnitude would require Aᵢ=1, and on S₁ it is forbidden in every cell. This verifies the hypothesis used in [the low-cell classification](https://github.com/mxym/math/blob/282ef274e204aeedcb1465f6ddd5efc827a3d2d4/research/theory-2026-12-13/sidon12-size76-40-empty-half-local-models/README.md), including the nonzero syndrome at size twelve.

* [Type I](https://github.com/mxym/math/blob/d04085cbdf21dc741e34d74bb515a80025cf8260/research/theory-2026-12-13/sidon12-size76-40-type-I-excluded/README.md): the marked sign and peak tests use eight-lists, bounded by their size. The large unknown lists in both size layouts use ordinary spectra and moment constraints. Disjointness of marked eight-peaks was proved in §1 above.
* [Type II](https://github.com/mxym/math/blob/0d848d219a5302e98f4fdfeeefab649a66f4298f/research/theory-2026-12-13/sidon12-type-II-excluded/README.md): the c=1 shared peak in the frame proof §2 is an **ordinary** eight-list peak. The c=1,a=0 half-space sum in §3 uses only S₁, then l=0. The c=0 complementary signed planes of §4 use only S₁, then l=1. Thus both remain valid, including [the resulting four-cell projection](https://github.com/mxym/math/blob/19c435bb5ccce4a029e8f6891731fd3725ae047f/research/theory-2026-12-13/sidon12-type-II-four-cell-projection/README.md). Other marked amplitude tests are on eight-lists. The remaining ordinary peak and cross-histogram tests do not restrict marked amplitudes on S₀.
* [Type III](https://github.com/mxym/math/blob/9c13707a4a4b703e84ea241bdbad81aecf7be53b/research/theory-2026-12-13/sidon12-size76-40-type-III-excluded/README.md): the signed half-space sum in the low 4+12 note §4 concerns S₁ only. The [high sizes proof](https://github.com/mxym/math/blob/120112887f7e5b0a1195f6669e586acf78e8c6f4/research/theory-2026-12-13/sidon12-size76-40-type-III-high-eights-forced/README.md) uses the negative product of the unique high coincidence, not the ancillary count h. Its contradiction is on a nontrivial positive sheet. The two-low-eight arguments use ordinary transforms of the high cells; the low 8+12 argument uses moments and uniformity. In the [high pair geometry](https://github.com/mxym/math/blob/1634bc0d75a73ca1289c17ab3b4adfd128b69ae2/research/theory-2026-12-13/sidon12-size76-40-type-III-high-pair-geometry/README.md) the two high cells now have size eight, and the low twelve model is valid by Aᵢ=0. The final sixteen-list test is on the ordinary sheet.

Thus none of the three exclusions needs a blanket bound of eight on the marked cell magnitudes. This correction changes no enumerated domain or terminal count and does not extend any upper bound.
