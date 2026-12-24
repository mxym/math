# A physical parity ledger for same-residue 026 chords

Zhang, Yongxian

Work at rank 38, with **neutral** integral fields and the corrected native residue over \(\mathbf F_7\) of [the existing bin construction](https://github.com/mxym/math/commit/b914a299). A field is native if its residue is zero. Neutral squared norms are even, the nonzero ordinary minimum is at least 14, and a nonzero native neutral field has square at least 28. Its square is a multiple of 14, and two native fields have product divisible by 7. The last minimum uses the native zero \(C_{014}=0\) as in that bin construction; the ordinary geometric 34-class bound below needs none of the native assertions.

Count unoriented neutral axes: write \(D_h(p)\) for native axes of square \(h\) with *physical* parity word \(p\) (their 99 integer coordinates reduced mod 2), \(G_k(p)\) for ordinary axes with parity \(p\), and \(D_h=\sum_pD_h(p)\). These are actual whole-graph inventories, not all charged centered fields or an average native chart. A line of raw norm 26 can have doubled coordinates; a true 026 has entries \(0,\pm1\). Restrict to raw or true lines in the same antipodal residue bin. Orient each line once to the chosen nonzero residue of its bin and define \(s=26-x\cdot y\). In particular \(\{s=35\}\) contributes at *projective* half-distance 17, not 35.

## Exact support-separated formula

One unordered pair gives an unordered-sign choice of native difference \(a=x-y\) and ordinary sum \(c=x+y\), with \(\|a\|^2=2s,\ \|c\|^2=104-2s\). They have the same parity \(p\). Since a nonzero difference is native and a nonzero sum ordinary, \(s\in\{14,21,28,35,42\}\) as previously established. Conversely take **any** two axes at these complementary squares with the same physical parity, with the first native. Both \((c+a)/2,(c-a)/2\) are actual integral neutral fields. The residue of each is \(c/2\), of squared residue \(104/4=26\equiv5\pmod7\). A neutral square with that residue is \(12\bmod14\), so is at least 26: the preceding candidate 12 is below the actual ordinary minimum. Their squares sum to 52, hence are both 26. Thus \(a\perp c\) **automatically**. The choices of orientations only interchange or globally negate the two outputs. Neither projective line repeats because neither input is zero. This proves
\[
 E^{\rm raw,same}_s=\sum_p D_{2s}(p)G_{104-2s}(p).
\]
The exact true count is the same Cartesian-product count with precisely the additional condition \(|a_i|+|c_i|\le2\) at every physical site. Equivalently, all odd coordinates are unit in both axes, all even coordinates are \(0,\pm2\), and there is no shared double. This condition must *not* be omitted when interpreting a raw equality as a true count.

More generally the same half-sum argument gives \(h+k\ge104\) whenever a native axis of square \(h\) and ordinary axis of square \(k\equiv6\bmod14\) have the same physical parity. Thus any single parity word can contribute at **only one** signed radius \(s\) throughout all bins; otherwise the smaller difference and smaller sum from different radii violate this inequality. In an active word the native square and the ordinary square (among neutral ordinary squares congruent to 6 modulo 14) each attain their respective minimum for that parity. Also raw norm-26 projective lines have distinct physical parity words (two distinct such lines of the same parity would yield two nonzero integral halves with squared norms summing to 26, less than 28). For each actual difference word \(p\), all its same-bin pairs form a matching, since at a fixed input the other support word is determined by XOR with \(p\). More exactly if \(\mathcal B_v\) denotes the set of parity words of raw norm-26 lines in bin \(v\), then
\[
 2\sum_s D_{2s}(p)G_{104-2s}(p)=\sum_v|\mathcal B_v\cap(\mathcal B_v+p)|\qquad(p\ne0).
\]
There are no zero-signature chords since a nonzero even native axis divided by two would still be native and all five difference squares are below 112.

## Complete native parity collisions through square 84

For two different native axes \(a,b\) of the same parity, set \(h=(a+b)/2,\ k=(a-b)/2\). Both halves are nonzero, integral and native (2 is invertible on the finite residue). They are independent of the original sign choices as an unordered pair of unoriented lines, with inverse \(h+k,h-k\). Distinct lines do not give collinear exceptional representations in this square range: proportional integral native lines with both squared lengths below 112 are equal up to sign (the primitive integral vector on the line could be nonnative, but over this range two distinct integral multiples with a common zero residue would still be multiples of one primitive **native** generator). In particular both halves of a nontrivial pair are distinct lines. The complete inventory is below. Each row is a **bijection** between the parity collision on the left and the actual indicated half-axis pair on the right, not a bound multiplied by the bin count. The two columns follow from
\[
 \|h\|^2+\|k\|^2=(\|a\|^2+\|b\|^2)/2,\quad
 |h\cdot k|=|\|a\|^2-\|b\|^2|/4.
\]

| Native input squares | Native half squares | Absolute half product |
| --- | --- | --- |
| 56,56 | 28,28 | 0 |
| 70,70 | 28,42 | 0 |
| 84,84 | 28,56 or 42,42 | 0 |
| 28,84 | 28,28 | 14 |
| 42,70 | 28,28 | 7 |
| 56,84 | 28,42 | 7 |

All other multi-axis cases using 28,42,56,70,84 are impossible. In particular a signature has at most one axis in the **combined** 28 and 42 inventories. All 56-axes of one signature are mutually orthogonal, and if there are \(m\) then their pairwise half-sums and half-differences supply \(m(m-1)\) distinct actual native 028 lines, by linear independence. Any active signature on these axes has an odd site, where every 56-axis has entry of magnitude at least one. Bessel's inequality for the rank-44 real \(-4\) projector, whose diagonal is \(4/9\), gives \(m/56\le4/9\), hence \(m\le24\). If the signature also supplies an actual complementary 48-line, that line is orthogonal to all 56-axes, so \(m/56+1/48\le4/9\) and \(m\le23\). For a single signature of \(m\) native 70-axes, distinct ones have absolute product 14. Any four are linearly independent by strict diagonal dominance. Thus the \(\binom m2\) shorter halves of square 28 are **individually distinct within this signature** (a repeat would relate at most four axes), as are the longer halves of square 42. There is no assumption that a single shorter half cannot occur for another signature.

## At most three ordinary 34-lines of one signature, without true 018

This part is rank-free. For distinct ordinary 34-axes \(c_i,c_j\) of the same physical parity the halves are actual nonzero neutral fields of total square 34. The possible two squares are 14+20 or 16+18. The absence of true 018 excludes the latter, since every neutral field at square 18 is signed-unit (a doubled station shifted by the appropriate station mark would give absolute charge one at cost at most 13, below the charge-one floor 21). Likewise the actual 14 and 20 fields here are unit: a doubled station in either would give charge one at most 15. Thus \(c_i\cdot c_j=6\epsilon_{ij}\) with \(\epsilon_{ij}=\pm1\), and \(f_{ij}=(c_i-\epsilon_{ij}c_j)/2\) is a genuine Fano.

If four axes occur, their real Gram is strictly diagonally dominant, hence they are independent. The two Fanos \(f_{12},f_{34}\) are therefore not the same unoriented line. Their product is \(6/4\) times a sum of four signed units, so its absolute value is 0, 3 or 6. This contradicts the [real Fano angle theorem](https://github.com/mxym/math/commit/0cf4967f4a3d44bd4e749cb6d6ade0d9d06f6394): only 1, 2, 4 are allowed. This proves \(G_{34}(p)\le3\). If Fano or true 020 is absent it is at most one.

In a triple, orient the 34-axes so that \(c_1\cdot c_2=c_1\cdot c_3=-6\). Then \(f_{12}\cdot f_{13}=(34-6-6+c_2\cdot c_3)/4\) cannot equal 7, so the remaining product is \(-6\) as well. Its three Fano sums \((c_i+c_j)/2\) form a positively oriented angle-four triangle. Conversely such a triple of actual Fanos \(f,g,j\) gives the three actual 34-fields \(f+g-j,\ f-g+j,\ -f+g+j\), all with the same parity and pairwise product \(-6\). The nondegenerate three-dimensional Gram shows these are distinct, and they recover the three input lines. The oriented positive choice is unique up to common negation. Consequently the number of three-deep ordinary 34-signatures is *exactly* the number of actual Fano triples which can be oriented to three products \(+4\). Every pair of ordinary 34-axes in one signature corresponds bijectively to a real orthogonal pair (014,020). In particular, if \(P_i\) counts signatures of depth \(i\), \(P_2+3P_3=\#(014\perp020)\) in this no-018 domain.

## Global supply at the two long signed radii

Write \(A_t(h,k)\) for the count of unordered pairs of distinct actual native axes of the indicated squares, with absolute product \(t\). Let \(s\) retain its **signed same-bin** meaning. Without true 018, over the entire rank-38 graph,
\[
 E^{\rm true,same}_{35}\le E^{\rm raw,same}_{35}
 \le 3\,[D_{70}-A_7(28,28)].
\]
If there are no true Fanos or no true 020s the multiplier three is replaced by one. Indeed the only possible complement is a 34-axis. Every 70-axis sharing its signature with any smaller native 42-axis is excluded at this radius by \(42+34<104\); since such a 42 is unique in its signature, the number of excluded 70 directions is *exactly* \(A_7(28,28)\) by the collision table. The factor three is per remaining actual 70 direction in the whole graph, not per each of 8,428 bins.

Without any missing-family assumption, an ordinary 20-signature has at most one 20-line (ordinary minimum 14). Active 84-signatures cannot have native 28 or 56. These exclusions are disjoint because native 28 and 56 cannot share a signature. There are exactly \(A_{14}(28,28)\) disallowed 84-axes in the first case. The 84/56 cross count is \(A_7(28,42)\), with each disallowed 84-axis counted at most 24 times by the Bessel bound. Therefore
\[
 E^{\rm true,same}_{42}\le E^{\rm raw,same}_{42}
 \le D_{84}-A_{14}(28,28)-\left\lceil A_7(28,42)/24\right\rceil .
\]
In addition, the complete product formula shows that the signed 14 and 21 pairs each inject globally into their respective actual sum axes of square 76 and 62, since their native differences are unique in the binary signature.

These are bounds on actual **same-bin** supplies, not on different-bin projective pairs of the same absolute distance. They do not by themselves contradict the previously derived total close-pair demand or exclude rank 38. The native 70 and 84 inventories are not taken from a raw ordinary theta shell.

Reproduce: `python3 -I verify.py`. Independent exact cold replay: all five radii, six native parity collision categories, G34 cap/triple and coordinate inverse checks PASS.
