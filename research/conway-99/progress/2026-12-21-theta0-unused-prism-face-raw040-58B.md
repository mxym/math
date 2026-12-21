# Unused zero faces give \(58B\) raw \(040\)s in the triangle-free no-\(121\) branch

Zhang, Yongxian

Use the graph-wide or fixed marked extension scope of [the PNZ arrow theorem](2026-12-21-337-pnz-prism-arrow-matching.md): assume no true \(026\), no true \(121\), and that all true \(337\) negative shores are triangle-free. Count oriented raw neutral norm-40 fields. Let \(B\) count true \(337\)s and let \(\ell\) count [productive companion leaf flags](2026-12-21-337-productive-leaf/README.md). Then
\[
                         G040-156U121\ \ge\ 59B-\ell\ \ge\ 58B .
\]
Here \(U121=0\) by hypothesis; the notation identifies the previous bounded-coordinate census. No upper bound or exclusion is asserted.

## Disjoint flags on old zero triangles

Let \(Z,A,J\) count usable prisms over all \(b\) with respectively zero, one, or two PNZ faces, as in the [joint physical prism cap](2026-12-21-337-all-usable-prisms-overlap-cap17.md). Let \(I\) count forward companion lifts \(f_x\) carrying a positive-single triangle \(S\), among the ten lifts \(f_x=b-d_p-d_q-d_x\) with \(x\in K\). Each is counted at most once by triangle-freeness of the \(337\) negative shores, applied to its reverse. There is an injection from these \(I\) lifts to pairs \((b',S)\), where \(b'=-f_x+D1_S\) and \(S\) is an all-zero triangle of \(b'\). The station formula recovers \(f_x\) and the ten forward lifts are injective.

No such \(S\) can be a zero face of a usable prism on \(b'\). In the zero/zero type, \(b'-D1_S\) is unit, incompatible with the double of its opposite \(f_x\). In the ordinary PNZ type, its other face appears in \(b'-D1_S\) as \((+2,0,+1)\), making \(f_x\) a forward PNZ halo. The [halo census](2026-12-21-337-040-pnz-halo-inventory.md) gives disjointness of forward halos and forward companion lifts.

Nor can \(S\) be a productive-leaf zero triangle of \(b'\). In this case it is the triangle on the cross edge \(zw\) of the productive three-path \(h-z-w\), with far cap \(s\). For \(f=b'-D1_S\), the two old roots \(p,q\) are positive doubles and **neither has a positive-single neighbor**. Indeed such a neighbor would have to be another old zero in its own exclusive deck, touching \(S\). It misses the same-deck corner, the opposite-deck corner whose only other possible companion neighbor in the component is \(h\), and the far cap \(s\), which misses all other old \(K\)-sites by productive-leaf locality. Thus \(-f\) has two negative doubles neither with a negative-single neighbor. A forward common-negative companion lift has only one negative double, and a forward near-zero lift has a distinguished negative double with a negative-single neighbor. Neither can equal \(-f\).

The productive-leaf triangle itself touches both old roots and cannot be a zero face of any usable prism. Every face used by a prism is used only once, by the joint cap theorem. Since each true \(337\) has exactly 31 zero triangles and a productive leaf is unique if present, the disjoint marked resources just proved give
\[
                           2Z+A+I+\ell\le31B.
\]

## The two-sided census

The negative-single and positive-single triangle flag sets each have cardinality \(31B\) by the one-flag inverse and the old zero-triangle count. For their intersection, give each zero prism \(Q=T\sqcup S\) on \(b\) one of its two faces \(T\) as first face. The oriented image is \(f=b-D1_T\): \(T\) is all negative and \(S\) all positive in \(f\). Conversely from an oriented two-flag \(f\) recover its unique negative face \(T\) and positive face \(S\) (both unique by theta-freeness of the corresponding shifted fields), and put \(b=f+D1_T\). The triangle \(T\) becomes zero. On \(S\) an untouched vertex stays positive, while a contacted vertex becomes zero. Fewer than three contacts between the faces would leave three positives, an adjacent positive pair, or a PZZ triangle in \(b\), all impossible. Thus the contacts give a matching, \(S\) is also zero, and this is exactly the original ordered-face datum. The intersection cardinality is \(2Z\). Let \(n_2(b)\) count near-zero companion sites of degree two in \(K\), and let \(d(b)\) indicate an internal common negative on a companion four-path, with \(\sum d(b)=\ell\). The [two-sided companion budget](2026-12-21-empty-native339-theta0-040-both-signs.md) for the ten forward lifts and their negations loses at most \(2\ell+\sum_b n_2(b)\) to internal sign collisions. This step uses only the companion path and double profiles, not empty native \(339\). Their union loses at most \(2I\) to the two triangle flag sets: every forward lift has a negative double, and only the \(I\) forward positive triangles and their reverses can overlap.

The \(8B\) PNZ halos and their negatives lose at most \(2J\) to internal sign collisions, at most \(2\ell\) to the companion union, and at most \(2A\) to the triangle-flag sets, by the halo and arrow comparisons. All these vectors have magnitude at most two at each coordinate. In total
\[
\begin{aligned}
G040-156U121
&\ge 98B-2Z-2A-2I-2J-4\ell-\sum_b n_2(b)\\
&\ge 67B-A-I-2J-3\ell-\sum_b n_2(b)\\
&\ge 63B-I-2\ell-\sum_b n_2(b).
\end{aligned}
\]
The second line uses the unused-face inequality above. The third uses \(A+2J\le4B-\ell\).

Finally, on one source \(b\) let \(i\) be the number of isolates in \(K\), \(j\) the number of isolated cross edges, and \(r\) the number of internal sites of its path components. A forward companion positive triangle must come from an isolated mark and use a near cross edge with far-zero cap. That cap has to be raised from zero by adjacency to the isolated mark. A productive-leaf cap misses all other \(K\)-sites and thus cannot be so raised; the cross-cap theorem leaves only isolated cross edges. Each such edge can be charged at most once in the published ten-lift proof. Therefore the contribution \(I_b\le\min(i,j)\). Also \(n_2(b)+d(b)\le r\). The at-most-four-site path components, with at most one four-path, give \(r+\min(i,j)\le4\): the minimum numbers of sites occupied by paths with \(r=0,1,2,3,4\) internal sites are at least \(0,3,4,7,8\), respectively; every simultaneous isolate and isolated cross edge accounts for three further disjoint sites out of ten. It follows that \(I+\sum_b n_2(b)+\ell\le4B\). The claimed bound now follows from the last displayed census.

