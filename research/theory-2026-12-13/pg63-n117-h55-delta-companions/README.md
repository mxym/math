# Intact Delta pencils through 55 at size 117

Author: Zhang, Yongxian.

Let a cap of size 117 in PG(6,3) have a 55-point hyperplane H. Take a true 20-point four-space K of Delta type in H. Suppose every other member of its pencil with width at least 43 has all solids of width at most eight. Then every companion has width at most 42. Here width counts selected points, and a solid has projective dimension three. Nothing here excludes marked members, Gamma pencils or cuts of size 19.

This is the one-missing-row version of the local result at mxym/math 872bed1dfa2063144496b8064a36f6eca3051700. We give the changes needed for each step.

## Geometry and common bounds

The [local Hill classification, Barát, Edel, Hill and Storme §2.2](https://combinatorialpress.com/article/jcmcc/Volume%20049/vol-049-paper%202.pdf#page=4) puts H in a Hill 56-cap with one point missing. The parent cut is a 20-cut since the parent section sizes are 11 and 20; the missing point is **outside** the cut. Use the fixed chart transfers of 214d7cec3210e05c0e0932c12b3f656564011760 or 4294abf3e812cdc4b22f3ba5e1676cc9e00a47da, with the normalized Hill set, normal 000001, twenty directions, forty signed vectors Ω and affine 36-set A reconstructed in six55.py. If the asserted conclusion fails, the designated large companion has its whole exterior bank in a signed translate of that same A by the local intact Delta entry of commoncut at add49445486c2b428dcb3683525174fd72d747e7. After absorbing the transverse signs and shifts, the two leading banks on e,f have labels U=A minus one row and A minus S, s=|S|≤13.

Put b=1+s≤14. Three members of width ≥43 would lose at most 1+13+13=27 from their three signed parents. This contradicts the local Delta first-cover computation of signed119 cited in 872bed1d (individual bounds thirteen and total at most 32; smallest first-cover size thirty). Thus the remaining label sets C,Z on e+f,e−f satisfy

    |C|,|Z|≤22,      |C|+|Z|=117−20−72+b=25+b,      |C|,|Z|≥3+b.

Set X=Z outside Ω and Y=C outside −A. The projection center (0,e−f) is still external because the two leading banks must overlap.

## The two earlier ranges

For |X|≥7 the precise argument in 872bed1d applies: the ordered difference boards have rows and columns as endpoints. Matching size m satisfies m≤b≤19, |Z|≥3+b, and each deletion side has size ≤13. The earlier transpose, extra-label and endpoint tests need no complete bank. The unique Delta call to the final cover test is rejected by the replacement in c94f2d71dd0e4b50194f9213b4312c035bc2cb29 with both sides allowed thirteen.

For |X|≤5 the projected affine deficits now read λ_i=[row i missing]+[i∈S]−[−A_i∈C] and the direction deficits remain δ_j=1−|Z∩{±k_j}|. They are nonnegative, since each projection fiber through the external center has at most two cap points. Writing λ,δ for their respective sums still gives

    |X|+|Y|=5+λ+δ,     |Y|=|C|−b+λ≥3+λ.

Consequently |Y|≥λ+δ. The projected secant inequalities are unchanged. The affine matching m is hit by the row and column deletions (m≤b≤19), and m≤2λ; the full matching M≤2(λ+δ). Hence the necessary inequalities of the fixed Y search at 439091f0e39dec87f5ff8bc831d27db9673be92f still hold, just as in 872bed1d: max(3+ceil(m/2),ceil(M/2))≤|Y|≤23 and M≤46. This excludes the whole range.

## Six extras

The 160 affine maps checked on all 243 vectors in verify.py preserve A and have linear parts preserving Ω. A map with linear part L and translation d acts on ambient homogeneous coordinates by (v,u,w) ↦ (Lv+(u+w)d,u,w), simultaneously taking the two parents to themselves. The six entries per map are trit indices for the images at zero and the units in increasing trit weight. The images of rows 0 and 16 exhaust respectively 20 and 16 different rows without overlap. For each representative use every one of the 202 possible external nonzero labels for X.

Given six labels, force a column a deleted if x+a belongs to U for any of them: the leading difference gives x. Write F for all forced columns. Test |F|≤13 and the ordinary true-axis difference and zero-triple bans inside X. For each still possible six-set, count the old axes with some sign z satisfying z−x outside Ω for **all six** x. This number η bounds |Z∩Ω| since at most one sign per axis can be taken. But

    |Z∩Ω|=|Z|−6≥3+b−6=s−2≥|F|−2.

The direct increasing enumeration removes a future candidate only for pair or triple violations, overflow of the union of mandatory columns or lack of enough remaining labels. No group reduction is used within each representative. For both rows η is strictly below |F|−2 **on every resulting set**:

| Missing row | Nodes | Six-sets | Forced size : largest η |
|---|---:|---:|---|
| 0 | 47,987 | 8,883 | 11:3, 12:8, 13:10 |
| 16 | 44,182 | 7,020 | 11:4, 12:8, 13:9 |

The scripts retain two optional later stages, but zero six-sets reached them (both TIERS counts vanish), so neither is needed as an exclusion. The first six-set in each run is used for an 84-point control: K, the 35-label bank U, 23 non-forced columns and the six extras, checked by all secants. Neither is a global witness.

## Reproduction

Run in a fresh extraction with Python 3.10+ and assertions enabled:

    sha256sum -c SHA256SUMS
    python3 -B -S verify.py

This checks all maps, recomputes the single-label forced columns and old-sign conflicts using actual lines in seven coordinates, and reruns both finite tests, comparing full logs. The SETS hashes cover the sorted label indices at the leaves before the old-sign rejection. There are no external data files; the classification and earlier cross-range arguments above remain mathematical inputs.

Reproduction archive: `d55exact6.tar.gz`, SHA-256 `3c7b80a9554a983c0e49b12e9c3422fdce2d05643af6b47a85f01bc13077651a`.
