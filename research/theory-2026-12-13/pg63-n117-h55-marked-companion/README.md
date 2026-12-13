# A 55-member at size 117 forces a marked companion

Author: Zhang, Yongxian.

Let H be a hyperplane containing exactly 55 points of a 117-cap in PG(6,3). Width counts selected points. A solid means a projective three-space. A member is marked if it contains a solid with at least nine selected points.

**Local result.** Through every actual 19-point four-space of H, any designated companion of width at least 43 must be marked. A companion is one of the three other hyperplanes through that four-space. No hypothesis is made on either of the remaining two.

**Consequence.** At least one of the following holds for H, using its Hill completion to name the cuts:

* An intact Delta 20-cut has a marked companion of width ≥43.
* An intact Gamma 20-cut has a marked companion of width ≥44.
* A true 19-cut (either parent type) has a marked companion of width ≥43.

See ENERGY.md for this deduction. This does not exclude H itself. In particular the proof permits **unmarked width 43** on intact Gamma 20-cuts. Commit references are to mxym/math.

## 1. Physical input to the local result

By [Barát, Edel, Hill and Storme, §2.2, p. 12](https://combinatorialpress.com/article/jcmcc/Volume%20049/vol-049-paper%202.pdf#page=4), the 55 points of H are a Hill cap minus one point. Take an actual 19-cut K. The **specified** Hill parent meets its four-space in twenty points, because Hill sections have sizes 11 and 20. The missing point is in that twenty-set. We do not assume completion of arbitrary nineteen-sets.

Use the local 43-section lemma in 17b035f236983395efd6bd4d7e5c854f4063c21c. With the physical nineteen directions fixed, any companion of width ≥43 with solid bound eight has all its exterior labels in a signed translate of the parent's affine 36-set A. The lemma allows four-spaces of width twenty elsewhere in that companion. For clarity, the lemma tests all 24-subsets of exterior labels. Any two such subsets differing by one label share 23; different signed parents overlap in at most 20 (Delta) or 10 (Gamma), rechecked here. The exchange graph is connected, so one parent suffices for the entire bank. This is containment in a chosen chart, not the assertion that this companion extends to a Hill cap. No size-118 assumptions are imported.

The Hill points have six trits normalized to first nonzero trit one. Their supports are 123,124,245,345,135,146,156,236,256,346 or full support with an even number of ones. The two chart normals are 000001 and 000111. Normalize off-cut points to evaluation one and drop the first pivot coordinate of the normal, giving A. On the cut drop that coordinate and normalize projectively, giving a lexicographically ordered twenty-set D. The actual directions are D minus the first one p. Here p is 00111 (Delta) or 00101 (Gamma).

geometry.py checks the previously published maps.json. Four invertible transformations on all Hill points cover the 308 parent 20-cuts from three source cuts with normalized normal indices 0,2,8. For all 60 choices of source and missing direction the explicit five-dimensional matrices map the whole direction set and specified puncture to D and p, carrying the full 36-set to a signed translate of A. Indices 0,2 reduce to Delta and 8 to Gamma. Any remaining translation and sign are absorbed in the transverse lifts. In particular, a label parent u+σA on f₀ becomes A on f=σ(f₀+u) by multiplying representatives by σ. This preserves the same physical cut, where p is still absent.

## 2. Counts and projection

Write V=F₃⁵ and choose independent transverse generators e,f. Assume an unmarked companion of width ≥43 for a contradiction. The four label sets on e, f, e+f, e−f are respectively

    U=A,    A minus S,    C,    Z;       s=|S|≤12.

The target is |C|+|Z|=117−19−36−(36−s)=26+s, **not** 25+s as for an intact 20-cut with both full parents. Let Ω be both signs of all twenty directions and R the 38 signed actual directions. Put X=Z outside Ω and Y=C outside −A.

The projection center (0,e−f) is not selected: a shared label on the leading rays gives a secant through it. Project by (v,i,j)↦(v,i+j), using the full Hill cap of twenty directions and A as the reference. The selected points with images off this cap are exactly X and Y with their actual multiplicities. Each of the 56 reference fibers has capacity two. In particular the punctured direction may have **both** Z signs, but each other direction may have at most one, since it already has the cut point. Let L denote total deficit from two. Then

    |X|+|Y|=117−112+L=5+L.

Hence some point projects off the Hill cap. Each off-cap image lies on ten secants with disjoint endpoint pairs, checked in geometry.py. Each secant lifts to a plane, which holds at most four cap points. (A five-cap in a plane of order three would have no tangent at any selected point, incompatible with partitioning five into pairs through an exterior point.) Each plane includes the selected off-reference point, leaving at most three points on the two reference fibers. Thus L≥10 and **|X|+|Y|≥15**.

## 3. Compulsory deletions and finite tests

On any one ray, forbid differences in R, not in Ω. Also forbid zero sums of three distinct labels. Each selected Z label x forces into S all columns a of A with x+a∈A, and a selected C label y forces all columns a with y−a∈A. The sum and difference of their lifts also show that the pair (x,y) is forbidden if −x−y∈A, and otherwise forces x−y if that belongs to A. Let F denote the union of compulsory columns. Always F⊆S.

Within each single-ray test append labels in increasing order (the special order for Delta Y is given below). A later choice is removed if its column union with the prefix would exceed twelve, its difference from the new point is forbidden, or its zero-triple completion with that point is already selected. All tests are necessary. A suffix too short to reach the target can be skipped.

### Gamma

Use all 202 nonzero labels outside Ω for X and all 207 labels outside −A for Y. There are respectively 7,248 and 74,897 nodes. No six-set of X and no ten-set of Y reaches the leaf test; no capacity bounds are needed. This contradicts §2.

### Delta X

There are 5,226 nodes and 180 six-sets of X before the capacity check. All of them force exactly twelve columns, so S=F in each case. Test individual extensions with **every** remaining nonzero Z label (including indices earlier than chosen ones) and **all** C labels. Require all the rules at the start of §3 after adding that point. Count each true old Z direction with any surviving sign once, and both puncture signs separately when available. Count all surviving extra X and C labels and add the six already selected. This does not require that these extensions be mutually compatible.

The resulting upper bounds are 12,13,14,15,16 with respective multiplicities 80,56,24,8,12. None reaches 38. This proves |X|≤5 **in a completion to 117**, not that six-element local sets fail to exist.

### Delta Y: ordered prefixes

Now |Y|≥10. Label zero (on C) alone forces twenty deletions: indices 0–15 and 24–27. For example 0000011=0011001+0022010 in seven coordinates. It is the only Y label with more than twelve compulsory columns. Order the 206 other labels by decreasing number of compulsory columns, ties by increasing lexicographic trit index.

Use the **first ten** Y labels of a true solution in this same order. For a prefix T of length d, all its other Y labels must be in the remaining suffix P after the necessary tests. No Y labels skipped before the last selection can be present, and labels after the tenth may still be used in the bound. In contrast, no order restriction is used on any old label.

* Let m be the subset of column indices a for which the old C label −a is still possible after checking the same-ray difference and triple rules against T. The label −a forces deletion of a because −a−a=a and U=A. Thus at most h+s−b old C labels can occur, where b=|F| and h=|F∩m|. Indices in S outside F account for at most s−b; no independent choice of S per point is needed.
* Update **all forty** old Z signs against T using the mixed rules. A sign is discarded if forbidden outright or if the union of its compulsory columns with F exceeds twelve. Let o count surviving directions with at least one sign among the true nineteen, plus individually the surviving signs of the absent direction. The entire Z bank has size at most 5+o by the completed X test.
* If r more Y labels can be taken, the target requires d+r+h+s−b+5+o ≥26+s. Thus r must be at least max(10−d, 26+b−d−5−h−o). In particular the allowance s−b on old labels cancels with the increased total required. This bound first uses r≤|P|.
* There is a second upper bound on r. For each candidate in P with no unpaid compulsory column, allow one. Assign each other candidate to its first compulsory column outside F. Each true such candidate requires payment of its assigned column, and there are at most 12−b new columns available. Hence only the 12−b largest classes need be added, taking every label in each. This is only an upper bound; the remaining column requirements and mutual incompatibilities can only decrease the maximum.

The continuous replay visits 1,277,503 nodes. At 857,290 the simple count fails; at 285,622 the column-class bound fails. Of the 134,591 nodes entering the growth step, none yields a ten-set passing all tests. The deepest prefixes have nine labels. Combined with §2 this proves the local result.

## 4. Reproduction and provenance

Use Python 3.10+ with assertions enabled in a fresh extraction:

    sha256sum -c SHA256SUMS
    python3 -B -S verify.py

This uses no external data files. The local classification and earlier intact-cut implications remain mathematical inputs.

* geometry.py checks all physical flag maps, secants, parent overlaps and the arithmetic in ENERGY.md. physical.py replays Gamma and the completed Delta X test, checks single-label, mixed and same-ray conditions with actual seven-coordinate lines, and checks all 180 terminal X sets as genuine partial 85-caps. Because the columns are forced, it removes occupied points and all secant points to verify the individual extension lists directly. Each chart also has a genuine 81-point control with both signs of the absent direction.
* The original delta19.py completed X but its subsequent Y setup had a false assertion that every individual label forces at most twelve columns. The file delta19.log is its **stdout** through the completed X test; the process exited 1 at that later assertion. The verifier runs only the completed X portion. deltaY.py removed the single over-budget Y label but stopped at its node limit, exit 3. This attempted Y search does **not** enter the proof. Its stop point is retained as a regression check.
* prefix.py, resume.py and final.py are the original strengthened Y search segments. The first two reached diagnostic limits (exit 3), not conclusions. Roots 0–81 completed first; root 82 was restarted, repeating 97 nodes. The next segment finished through root 168 and stopped at a node of root 169. The final segment reconstructed the five ancestors and checked the entire pending state (prefix, candidate list, old C mask, forty old Z masks, F) before continuing that root and finishing through root 196, exit 0. The remaining nine positions are too late to start a ten-set.
* The proof can rely directly on continuous.py. It uses the same local necessary tests, with one **uninterrupted** search from the empty prefix and no ranges skipped. It also compares the node-stream digests at all 197 roots and both interrupted states to the original logs. Digest inputs are bytes for prefix length and label indices per entered node. The combined command compares the continuous replay with its separate log; there is no need to run the diagnostic scripts as standalone commands.

Reproduction archive: `n117g19.tar.gz`, SHA-256 `2130a4e05251f7c971e9b27382ae71eb172b4a5d7a3c1bce9e1e4dcd05fce8ab`.
