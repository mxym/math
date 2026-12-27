# Positive-shore reconstruction for genuine 125 fields, including punctured shores

Zhang, Yongxian

In any SRG(99,14,1,2), a signed-unit charge-one field f with norm 25 has seven positive sites P and eighteen negative sites N. **P determines all of f. Even any five positives containing two edges determine all of f**. These conclusions hold at every rank, with no family absence. Six common positives containing one edge between distinct fields, if possible, force a genuine neutral 016 difference; both omitted positives are isolated. At rank 38 with no 018/no true 026, at most two fields contain a given such six-set. Four common positives containing two edges force a neutral difference of square at most 22; this is not an assertion of four-point uniqueness.

## Single field: exact positive-pair witness budget

The charge equation is Af=−4f−2·1. A positive of same-shore degree d sees 6+d negatives; a negative of same-shore degree d sees 2+d positives. Put a=e(P), then e(N)=a+3. The sum of binom(h,2) over all graph sites, for h the number of neighbors in P, is 42−a. On N this costs 30+4a+Σ_N binom(d_N,2). In particular a≤2, and sites outside N have budget ≤12−5a. The edges in P are a matching: a triangle of positives translated by f−D_T has norm 25+39−54=10, below its charge −2 minimum 22. An induced positive three-vertex path similarly gives norm 25+53−54=24, but both endpoints become −1; for a vector of sum +22 those two negatives already require norm ≥26. Here D_T=(3I−A)1_T.

## Two fields: a sharp inequality on common-sign sites

Let S=P∩P', t=|S|, e the number of its internal edges, m=|N∩N'|, r=|P∩N'|+|P'∩N|, and q=e(S,P outside S)+e(S,P' outside S). Then
```
m ≥ 13t−t²−36+5e+max(q,r),
||f−g||² ≤ 122−28t+2t²−10e.
```
Sum the incidences from S to N and N', with common negatives counted twice. The actual sum is 12t+4e+q. For any ordinary site in their union, its height h into S obeys h≤1+binom(h,2); at a double-counted site use 2h≤3+binom(h,2). Globally Σ binom(h,2)=t(t−1)−e. Therefore these bounds give at most 36+m+t(t−1)−e before slack. Every one of the r crossed sites is single-counted; its slack is at least 1−h. Their total h is at most q, so the total slack is ≥max(0,r−q). This proves both statements via f·g=t+m−r. In particular five common positives always put the difference at square ≤32 if e=0, ≤22 if e=1, ≤12 if e=2; at t=4,e=2 it is ≤22. No unmarked theta shell beyond the published low window is inferred.

## Full positive shore is unique

Suppose P=P', and j=|N outside N'|. Every one of the j new negatives sees at least two points of P, so j≤12−5a from the outside witness budget. The nonzero difference is a unit neutral field δ with shores A,B of size j, so j≥7 by the physical neutral minimum. Let e0 be its number of edges in either shore, K=N∩N', and b=e(A,K)=e(B,K); the equality follows sitewise from the neutral equation on K. On the exterior of the two δ shores write h=deg_A=deg_B. Summing the first and second moments gives
```
Σ h=10j−4e0,
Σ binom(h,2)=j(j−7)−9e0−Σ_(v in A,B) binom(d_same(v),2).
```
These identities do not assume short-shore matching. They follow by splitting the global pair-witness total j(j−1)−e0: a site on the opposite shore sees 4+d_same, and one on A sees d_same. The number of exterior blind sites is at most
`99−19j+j²−5e0−Σ_(h≥3)binom(h−1,2)`.
The seven common positives see A exactly 2j+2e0+b times from the original 125 negative equation. Hence the final sum is at least 2j+2e0+b−14. At least 18−j−b vertices of K are blind. Comparison yields
```
(j−10)²≥5+7e0.
```
This rules out j=8…12. At j=7 the exterior second moment is nonpositive unless e0=0, and hence zero; each common positive sees at most one site in A. That contradicts ≥14 incidences from seven positives. This proves uniqueness at all ranks, even when genuine 018s exist.

## Six- and five-point puncturing

For two distinct fields with t=6 and e≥1 the two-field inequality gives norm ≤16. A norm-14 or norm-16 integral neutral is a signed-unit field with independent shores (the physical Fano or 016), so r=0. If e≥2 there is already a contradiction. Otherwise write u,v for the omitted positives in P,P' respectively, A=(N' outside N)∪{u}, B=(N outside N')∪{v}, the two shores of δ of size k=7 or 8; K=N∩N', and b=e(A,K)=e(B,K). If k=7, each common positive is exterior to the Fano and sees ≤1 from A. But e(A,S)=2k−8+b=6+b: to verify, sum Ag=−4g−2 on A, using P'=S∪{v}, N'=K∪(A outside {u}), no internal A edges, and v sees four A. This forces b=0, hence K lies in the Fano blind set, which is independent (the [physical Fano sets](../2026-12-21-fano-endpoint-injections/no026-fano-small.md) satisfy W∪A and W∪B being cocliques at any rank; only this basic fact is used). The whole negative shore N'=K∪(A outside {u}) would then be independent, contrary to e(N')=a'+3. So k=8. Now r=0, m=11 and the inequality for m forces e=1 and q=0: the omitted positives really are isolated. Three different completions would yield three pairwise norm-16 differences, two of them forming an actual absolute angle eight. This is impossible in the fourth rank-38 branch by the published [016 angle bounds](https://github.com/mxym/math/commit/896dec9c2d4678501ccedda564ccb2cc8e802cb5). The pair conclusion is all rank; the stated multiplicity two uses this rank-38 exclusion.

If five prescribed positives span two edges, two distinct completions cannot have t=5,e≥2 since then the difference has square ≤12. The case t=6,e≥2 was just excluded and t=7 is the full-shore theorem. This proves the five-point assertion without any angle hypothesis.

## The four-point matched core of every saturated positive shore

If a=2, let S be its four matched endpoints. They send exactly 28 edges into N; the full number of pair witnesses to S is 12−2=10. The 18 negatives require at least 28−18=10 of these. Thus all inequalities h≤1+binom(h,2) on N are equalities. Every negative sees one or two roots; all sites seeing two roots are negative, and nobody sees three roots. Exactly ten sites X see two, all forced negatives. For each s in S there are five of X neighbors (one for its matched edge, two each for its other two root pairs), one matched root neighbor and eight private neighbors seeing only s. Each of the four disjoint private groups supplies exactly two further negatives. The three other positives lie in the remaining 53 sites missing S; these three-sets are disjoint between different completions by the five-point theorem. This gives at most 17 completions per admissible four-point key, not one.

For a simple global count of potential keys, attach to each matched edge its unique graph triangle. The two triangles are distinct and disjoint (the cap of either edge cannot see an opposite root since no site sees three); only their two caps may be connected across the triangles. Conversely, a disjoint triangle pair with no cross edge offers nine choices of two edges, and a pair with a single cross edge offers at most one; not every choice need extend. Relative to one triangle there are 212 disjoint triangles; cross edges form a matching of size m≤3. Their first and second factorial counts are Σm=216 and Σbinom(m,2)=36: each of the 36 distinct outside neighbors lies in six disjoint triangles; the three groups of twelve private neighbors of the triangle vertices have a perfect matching between each two groups, since a private neighbor and the other root have exactly one additional common neighbor. Each cross-group edge is in one disjoint triangle. Thus if n_j counts triangles of cross size j, 9n_0+n_1=432−6n_3. The total number of admissible four-point keys is at most 231·432/2=49,896. This is a count of potential keys, **not** the 125 population and not yet below its known necessary stock. Fields with only one or no positive edges are not in that last count.

The companion exact check verifies the integer slack, all-rank j cases, the consequences at small pins, and the arithmetic of the potential-key count. No complete rank-38 exclusion is claimed.