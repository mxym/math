# The same two physical axes support at most one long 230 rectangle at total half-distance at least 28

Zhang, Yongxian

Take four distinct genuine charge-two, norm-30 signed-unit fields on a parallelogram, with transverse physical axes ±δ,±ε and at least two sites positive in all four fields. Put s=(δ²+ε²)/2. The two axes are perpendicular: opposite endpoints have the same squared norm 30, so both the common center and the two axes are pairwise orthogonal. Consequently s is the half squared distance of opposite corners. Rectangles are sets of four fields, without axis orientations or a named common site. The following are **whole-graph** assertions.

* For s≥28 there is at most one rectangle on the given unordered pair of axes, at every rank and for all palettes. This includes the nonedge s=28 row, which produces a true 226, without assuming that 226 is clean. The s=29 row in fact is empty by the known charge-two norm-24 gap (the uniqueness theorem does not use this gap).
* For s=27 there are at most two. If both exist, one rectangle is translated to the other by a physical Fano vector. For s=26 the same conclusions hold if ordinary 016 is absent. Without that absence every nonzero translation at s=26 is a physical Fano or ordinary 016.
* For s=25 any nonzero translation is a signed-unit physical 014, 016 or 018. In particular if one of the fixed axes is Fano and 016 is absent, the only nonzero translations are true 018 perpendicular to this Fano (no two distinct physical Fano lines are perpendicular). This last assertion applies to the fixed norm-36/norm-14 pair; it does not assert at most two rectangles in that row.

If s≥25 the four fields have **exactly two** common positive sites. In particular the first two caps also count incidences with the marked common pair, without a factor from choosing the pair in a larger shared set. No projection from a single axis to this joint stock is assumed injective.

## Translation balance on actual sites

For one rectangle let L be the sum of opposite corners, independent of the chosen diagonal. The four corners are (L±δ±ε)/2. This is a set, so the signs/order chosen for the two fixed axes do not matter. Put K={x: |δ_x|+|ε_x|=1}. At any site the four unit entries have range |δ_x|+|ε_x|≤2. At a range-two site the minimum is −1 and maximum +1, so L=0. At a range-one site the opposite sum L is either +1 or −1. On a range-zero site all four are equal. Thus, if P and R are the common positive and common negative sites and E is the subset of K with L=+1, then
```
     L/2 = 1_P − 1_R + 1_E − 1_K/2.
```
Here P,R,E are disjoint. Write c=|P|≥2, l=|R|, x=|E|, k=|K|. A 230 has total coordinate sum −22. Opposite corners have squared norm 30, half distance s, giving ||L||²=120−2s and sum L=−44. Therefore
```
  4(c+l)+k=120−2s,       2c−2l+2x−k=−44.
```
In particular c+l is the same for every rectangle on these axes, as is 2c+x.

For another rectangle on the same axes put W=(L−L')/2. This is exactly the difference of corners bearing the same chosen signs, so it is an integral, neutral −4 field, perpendicular to both axes. Translating by W maps one quartet onto the other; W=0 means the same quartet. The total **positive coordinate mass** of W is at most c+l'+x by the indicator decomposition; the negative mass equals the positive one. Eliminating l' and x using the preceding two identities gives the sharp accounting bound
```
     mass_+(W) ≤ 38−s−c−c' ≤ 34−s .
```
For s≥28 this is at most six, which forces W=0 by the elementary small-mass lemma below. The argument works globally and never fixes the positive root pair before comparing the two rectangles.

For s≥25 three common positive sites cannot occur. For any two opposite fields Y,Z put T equal to three common positives. The charge-one field Y+Z−D_T has squared norm (120−2s)+(81−14e(T))−132=69−2s−14e(T)<21, impossible. Similarly two common positives joined by an edge give s≤23 by the [positive-edge cost](../2026-12-29-230-fixed-positive-edge-short-load/README.md). This proves the asserted incidence normalization.

## The next three rows

**Small-mass lemma (all ranks).** A nonzero neutral integral −4 field W with equal positive and negative masses m≤10 is signed-unit, with m≥7. Indeed 4|W(i)|≤m by the neighbor equation at i. Hence entries have magnitude at most two. If two positive double sites occur, their negative neighbors must have mass at least eight apiece. Their common neighbors are at most two sites, of mass at most two each. Their union has negative mass at least 8+8−4=12>m. The same reasoning applies with signs reversed, so there are at most two double sites in total. Therefore ||W||²≤2m+4≤24. Translating a hypothetical double toward zero by its station gives a field of charge ±1 with norm at most 24+23−28=19, below the minimum 21. This proves purity without any assumption about 016 or graph rank. For a nonzero signed-unit field, each signed site sees at least four opposite sites. Counting pairs of positive neighbors through negative sites gives 6m≤2 binom(m,2) by the codegree bound. Thus m≥7. The usual [norm-14 classification](../2026-12-20-norm14-support-and-zero-set.md) identifies the m=7 field as Fano.

At s=27 the nonzero translation therefore has m=7. Three distinct rectangles would give nonzero differences f,g,f−g all of squared norm 14, hence f·g=7. The [physical Fano contact theorem](../2026-12-24-no-orthogonal-fano/README.md) forbids this for distinct lines; two opposite orientations of the same line would give difference 2f.

At s=26 every translation has m≤8 and is pure, so the nonzero possibilities are Fano or ordinary 016. If 016 is absent, apply the same three-rectangle argument. At s=25 the bound m≤9 also allows 018. A nonzero translation cannot be parallel to either of the two original axes (it is perpendicular to both), so if one fixed axis is Fano the Fano case is excluded by the cited December 24 result. At s=24 translations are still pure and may additionally be 020; in this last row we do NOT claim that a quartet cannot have more than the two required common positives.

These are actual-axis joint stock bounds only, not a whole support exclusion. Run `python3 -IB verify.py` for exact mass, site and partition checks.
