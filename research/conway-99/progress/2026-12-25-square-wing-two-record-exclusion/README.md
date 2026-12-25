# All-rank uniqueness of a true 226 four-wing record on a fixed square

Zhang, Yongxian

At any rank and without any marking exclusions, there is at most **one** true 226 with its two positive sites at a prescribed diagonal P of an induced square T and its opposite diagonal R at zero. Equivalently, the unconditional physical stock u_T is zero or one. The paired opposite-diagonal record D_T−U still exists whenever U does; we do not count it as a second record for the prescribed diagonal. In particular

    D_square ≤ Σ_T w_T u_T ≤ min(198 G444, Σ_{T:u_T=1} w_T)
                           ≤ min(198 G444, 7 G333, 2 G230).

This is not the assertion that no single record, candidate flag or square exchange can exist. With the opposite diagonal orientations identified, there are no pairs of distinct physical records on T at any distance.

## Short proof

Suppose U_1,U_2 are distinct records on P. Use the [physical wing description](https://github.com/mxym/math/commit/ecb02a5063386dcb2a0f5c91c2bc8723d9281003): each selects four sites in each of four ten-point wings (complement the negative sites on P wings; take the negative sites on R wings). Their half-distance r is at least eleven by the [all-rank 020 wing exclusion](https://github.com/mxym/math/commit/d3dcda9acabc3ebe340c5a8163dcfeb01525d1f3).

The integral neutral field V=U_1+U_2−D_P−D_R, where D_X=(3I−A)1_X, has values σ at the roots, zero on the four caps and all 51 far sites, and σ(a_w−1) on each wing. Here σ=+1 on the P side and −1 on the R side; a_w∈{0,1,2} counts the two selections. In particular V is genuinely signed-unit. The numbers of sites with a_w=2,1,0 are respectively 16−r, 2r, and 24−r. Thus V has norm 44−2r. It is nonzero on T and the neutral minimum 14 yields r≤15.

A twice-selected wing point has V sign equal to its root. It has at most five wing neighbors and one root; as AV=−4V, it needs exactly one same-sign and five opposite-sign support neighbors. Its two adjacent-wing neighbors are thus both present and twice-selected (only this sign is opposite in those wings). The edges between the twice-selected sites of each pair of adjacent wings form a perfect matching. All four wings therefore have the same number of such sites. The total 16−r is in [1,5] and divisible by four. Thus it equals four, one per wing, and r=12. There are three unselected sites in each wing, since eight selections are made there with one overlap.

We have reached exactly the impossible actual 020 core from [the signed-cube theorem](../2026-12-25-square-wing-three-record-exclusion/). To match the proof explicitly, its matched sites T' now are the twice-selected sites (same sign as their own root), and its auxiliaries are the three unselected sites per wing (opposite sign); the other six sites are zero. The eigenfield is the sign reverse of the convention in that theorem. Its geometric classification uses just this support, eigen-relation and the root codegrees, not the provenance from three records. Specifically a T' site sees its own root, the two adjacent T' sites, and three auxiliaries on its own side. Each auxiliary sees its T root and one T' vertex. It cannot have same-sign degree ≥1: that would occupy all five wings with signed neighbors, but only one of three same-side slots can be T', leaving two auxiliaries of its own sign. The auxiliaries therefore form three-matchings between consecutive wings, one neighbor in each adjacent wing per site. All 1296 complete signed supports of this shape were excluded by direct codegrees (1264) and strict integer prices over all 79 exterior vertices (32). This contradiction establishes the claim.

Run `python3 -B verify.py` for the short local counts; the linked self-contained core verifier regenerates the complete signed-cube exclusion.
