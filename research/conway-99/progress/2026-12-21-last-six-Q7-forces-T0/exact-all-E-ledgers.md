# All-E exact native 236 good-edge inventory

Zhang, Yongxian

Assume the terminal rank-38 six-type face and no native Hoffman field, \(H=0\). There is no assumption on negative triangles of 337. Use the definitions of \(T,E,S=S_g,n,Z,R_{\mathrm g},K,J_0,J_1,Q_0,P,F,D,M,G\) from the E=0 and one-sided notes. Thus \(R_{\mathrm g}\) means genuine 236 isolated positively marked physical edges with negative cap, equivalently the same marked edges of oriented true 028s. A cap is the unique triangle vertex on a physical edge. \(Z\) counts true 236s with their unique whole positive P3.

Four auxiliary counters below are actual nonnegative integer flags:

* \(a=S_1\) counts a zero shared by the isolated positive and one edge endpoint of a \(J_1\) field. The \(Q_0\) counterpart is \(s_Q=G-a\).
* \(b=F_Q\) counts a \(Q_0\) shared-zero path with one zero cap. Its other cap is negative.
* (c) counts an isolated negative edge of true123 whose positive cap lies on its (possible) unique positive edge. The whole positively capped negative-edge population is \(J_1\), so \(c\le J_1\).
* (l) counts true123 with a positive edge whose negative cap has a negative neighbor in the true123. There is at most one per field with a positive edge, so \(l\le E\).

All occurrences of \(D_U\) denote the sum of literal station vectors on the physical set \(U\); stations themselves have charge one.

## Positive-pair zero slots in true123

The true123 positive shore has six sites and at most one edge; its cap, when present, is negative because \(D_{xy}-h\) on a positive edge (xy) is native 123 and cannot have a negative double. The negative shore has (1+e) edges, where \(e=0,1\) is its positive edge count. Its edges are a matching. In fact a negative P3 center would see four positives and its leaves each three. Each leaf shares at most one positive with the center (the two vertices are adjacent), so would see both remaining positives. The two leaves would then share those two sites and their center, which is impossible. In particular a negative edge's endpoints each see three positives, and others see two.

The positive pairs therefore have (30-e) total common-neighbor slots, of which (21+4e) are at negative sites and none at positive sites. All (9-5e) zero slots are at distinct zeros, each adjacent to exactly two positives. Indeed a zero cannot see both adjacent positives because their cap is negative. If it sees three, choose three independent positive leaves and reflect their star. The charge-three norm-39 field has three positive leaves, so is true unit. If a leaf is on the old positive edge, its mate outside the star gives a negative double, a contradiction. Otherwise the new field is true \(J_0\) with the old center a zero adjacent to all three new positives, excluded by the established no-triple-zero theorem. These arguments also justify the distinction when the old unique positive edge is elsewhere.

A zero slot involving a positive-edge endpoint is read exactly as an (a)-flag. Write the old edge (y-x), its endpoint (x) adjacent to the shared zero (z), and the isolated positive (p) also adjacent to (z). The induced path (y,x,z,p) has (D^2=74) and \(D\cdot h=29\). Its reflection has charge three, norm 39, signs (+,0,+,+), hence is true \(J_1\). Its cap and the single marked zero recover the same path, now in the other order. In particular the physical cap on (p-z) cannot be zero in (h): it lies outside the four marks but sees two marks, while the reflected field is true. The identical argument at the two edges of a marked shared-zero path in \(J_1\), using its true123 inverse, shows both caps of this original shared-zero path are negative. No extra choice of an endpoint is lost.

For the remaining slots both positive endpoints (p,q) are isolated in the old true123 and the old zero (z) touches exactly (p,q). Reflect the induced path (p-z-q) to native raw236 of charge two, norm 36, with its three marked positives. Apart from the two physical edge caps and the other common neighbor of (p,q), no exterior site touching two marks exists. None of the unmarked positives of the old (h) sees the path; its marked positive leaves are isolated and (z) sees exactly two positives. Thus the only possible negative double comes from a zero among those three exterior sites; there cannot be two, by the raw236 shell restriction. No positive double is possible. When there is no such zero the result is true236, and its positive P3 uniquely reverses to two isolated positive leaves in a true123. Conversely, if either leaf of the reversed true123 had another positive neighbor, then that neighbor would be a negative double in the given true236. Thus this part counts exactly \(Z\).

If the other common neighbor of (p,q) is zero, the square station sum minus the old (h) gives a raw339 whose two marked positives are the two zero centers, and whose two old leaves are zeros. A negative double of a raw339 with two positive singles is adjacent to both singles, but those two common neighbors are now both zero. Therefore this is true \(J_0\), with an \(M\) pair. The square inverse has two isolated positive leaves; either of the two old zero centers could have marked the original slot. This counts exactly (2M).

If, instead, the unique zero causing the double is a cap (t) of, say, (p-z), reflect the four marks of the paw, with triangle (p,z,t) and pendant (q). The resulting charge-three norm-39 field has positive singles at (t,q), shared zero (z), and its cap (p) on (t-z) is zero. The new third positive, if present, was an old negative missing all four marks and is therefore isolated from the marked positives. The result is \(J_0\) or \(Q_0\), with a failed single shared-zero mark. There cannot be a second shared zero or second zero cap; the 028 reflected at (t-z-q) is the old \(h-d_p\), with exactly one negative double because (p) was isolated. In reverse, the paw is read from the path and its unique zero cap. Its true123 positive leaves (p,q) are isolated: exterior new positives from ordinary negative sites miss all marks, and a \(Q_0\) negative double touches both (t,q), so cannot yield an exterior positive. This counts precisely \(F+b\). We obtain the all-E identity
\[
Z+F+b+2M+a=9T-5E .
\]

## Exact genuine 236 zero-cap edges

Reflect a genuine 236 isolated positive edge and its zero cap across their triangle. The inverse is a native true123, as its cap is (+1), not a station; any exterior positive in the inverse misses the marked triangle, so this cap is an isolated positive. Conversely, choose an old true123 isolated positive (p) and any edge in the matching on its old zero neighbors. The old (+00) triangle gives a genuine 236 isolated positive edge with a zero cap unless a zero neighbor on it is shared with another old positive, which creates a negative double.

There cannot be two such shared zeros on the same link edge around (p). Their other positive neighbors are distinct by the unique cap of the link edge. The five-set consisting of the triangle and its two positive pendants gives, upon reflection, charge four and norm at most 46, with two positive singles at the pendants. Without an extra edge the norm is 46 and the two positive pendants violate the charge-four defect of two. If the pendants are adjacent the norm decreases by 14, already below the absolute charge-four floor (and the pendant values then decrease to zero). The only invalid +00 triangles are therefore the \(F\) and (b) paw fixtures already read above. A slot involving a nonisolated other positive would be an (a)-flag and its cap on (p-z) cannot be zero, by the four-path argument.

The link matching at an isolated positive of true123 has six negative and eight zero sites, so its zero-zero edges are one plus its negative-negative edges. There are (6T-2E) isolated positives. Negative edges with positive cap are in bijection with \(J_1\): add their two literal stations, giving the marked positive edge of a true \(J_1\) (a negative cap would give a negative triple, impossible; zero cap gives (Q_{\rm adj})). Conversely subtract the station pair from the unique \(J_1\) positive edge. The cap remains positive in the inverse; all additions/subtractions are uniquely read from the marked edge and its cap. The isolated-positive caps count \(J_1-c\). Thus, with \(C_0\) the actual true236 isolated zero-cap stock,
\[
C_0=6T-2E+J_1-c-F-b,qquad
2R_{\mathrm g}=7S-n-3Z-2C_0 .
\]
The second identity counts just the genuine positive isolated edges; each true positive P3 removes its three vertices from that count.

## The complete native (++−1) 236 stock

Among genuine 236s the marked stock \(K\) is exactly \(R_{\mathrm g}+2Z\). Both caps of a positive P3 are negative: (D_{\rm path}-g) is native true123 (it has positive singles at the two leaves); a zero cap in (g) would become a forbidden negative double. A positive cap would give a forbidden positive triangle. The true isolated-edge transport with negative cap is the earlier \(D_{xy}-g\) involution between genuine236 and true028.

The nonunit raw236 inventory is split by whether there is a positive double; a possible negative double on a field already assigned to the positive-double class does not add a second count. The literal adjacent-pair station sums do not contribute, since they have no positive singles. A positive double in another raw236 reads the pivot (r) of \(h+d_r\), with (h) a true123 and (h(r)=-1). Its positive singles come entirely from the old positive shore, so have no marked edge if (h) has no positive edge. Otherwise both old positive endpoints survive exactly when they miss (r), and the old negative cap remains (-1) exactly when it too misses (r). Of the seventeen old negative sites four miss both endpoints (their old negative-neighbor sets have sizes seven, with just the cap in common). A negative neighbor of the cap misses both endpoints, by the unique cap of its edge to either endpoint. The old negative matching gives at most one such negative neighbor. These flags contribute exactly (4E-l), with pivot, old field, and positive edge uniquely read.

All other nonunit marked raw236s have exactly one negative double, no positive double. Add its station at (p) and get a raw339 with (+1) at (p); \(H=0\) removes the positive-double families, and a literal triangle station sum has no isolated positive single. The pivot must be an isolated old positive, since any old positive neighbor would give a positive double in the raw236. Conversely such pivots on \(J_0,J_1,Q_0\) give exactly this single-negative-double class by subtracting their station. A raw positive edge either pairs two new positives in the old pivot link (cap \(p=-2\), not counted), or joins a new positive at a shared zero to an old positive, or was already an old positive edge.

* For \(J_0\), shared-zero flags contribute (2P+F+4M): use the two isolated-positive pivots at the path ends, and keep precisely the marks with negative cap. Productive and double-shared-zero pairs have both caps negative, failed pairs have exactly one.
* For \(Q_0\), they contribute (2s_Q-b). The other common neighbor is its negative double, which misses the shared zero by the cap quota. If both caps were zero, the path's raw028 reflection would have two negative doubles, forbidden; thus exactly one of the two marked edges is lost per failed flag.
* For \(J_1\), only the isolate can pivot and its shared-zero (a)-flag contributes one marked negative-capped edge (the four-path inverse above keeps the cap negative). The old unique positive edge of \(J_1\) survives in the marked \(K\) exactly when its negative cap misses the isolate: in the reversed true123 that cap and isolate are old positives, so their adjacency is exactly the old positive edge. This counts \(J_1-c\).

Every such unit or nonunit marked contribution is read by its pivot, edge, and cap, and the double-sign classes are disjoint by definition. Hence
\[
K=R_{\mathrm g}+2Z+2P+F+4M+2G-a-b+J_1-c+4E-l .
\]
Solving the identities for the three necessary stocks gives
\[
\begin{aligned}
Z &=9T-5E-2M-F-a-b,\\
R_{\mathrm g}&=K-18T+6E-J_1-2(P+G)+F+3(a+b)+c+l,\\
n&=7S+4(P+G)-3T+7E+6M+3F-b-3a-2K-2l .
\end{aligned}
\]
These are not a claim about any distribution of 337. For the Q7 terminal replay it suffices to retain the substitutions, (a,c,l) upper/lower rows that occur, and the published 137 and usable-mark stock prices. It does not use the optional exact \(R_u\) correction or enumerate any paired 123 exterior layouts.
