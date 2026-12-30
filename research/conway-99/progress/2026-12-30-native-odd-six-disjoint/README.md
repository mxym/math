# An odd native Hoffman dependency: a sharper upper bound on family size

Zhang, Yongxian

Let J distinct original-native Hoffman 22-sets be given at station rank 38, with binary indicator rank r. Suppose their binary kernel contains an odd word; let c be the least odd weight and s=r+1−c. Then c≥13, s≥0, and

    J ≤ c + h(s), 
    h(0)=0, h(1)=1, h(s)=max(2^(s−1), 2^(s−2)+2) for s≥2.

In particular, if r (or the centered real span) is at most 12,13,14,15,16,17, respectively, an odd dependency implies J≤13,14,16,17,21,29. These are necessary bounds, not claimed attainable by graph families. A family with only even dependencies is not subject to the odd-word bounds. The improvement comes from actual six-word disjointness, not a generic minimum-distance inequality.

Use the [shortest-odd projection](https://github.com/mxym/math/commit/7cab111b1a12cb49ef5d99ac7933045d5771f011): if a minimum odd word is supported on I, write an even kernel vector as (v,u) on I and its complement. Toggling the odd word yields |v|≤|u|. Thus projection of the even subcode is injective, its image has dimension J−r−1 and minimum distance at least three, and its parity-check matrix has s rows and h=J−c distinct nonzero columns S. The rank-free real-to-binary bound here uses integer centered columns 9χ_C−2 whose reductions mod two are the indicators. The quoted proof supplies c≥13 from the weight-nine and weight-eleven exclusions.

Each three-point projective line {x,y,x+y} in S gives a weight-three outside word u. Its inside part has at most three sites, so the nonzero total word must have exactly six sites. [Distinct real six-word dependencies have disjoint supports](https://github.com/mxym/math/commit/9eab715164f7baff1a729f716df867e69bc89f77); consequently two distinct lines contained in S cannot meet. If S contains no line and is nonempty, fix x in S: S is disjoint from S+x because neither zero nor a line occurs. Hence h≤2^(s−1). If a line lies in S, let P be its two-dimensional linear span. In any coset other than P, two columns would have nonzero difference in P and would produce a second line sharing that difference with the first. Thus each of the other 2^(s−2)−1 cosets contains at most one column; P contains three, giving h≤2^(s−2)+2. This stronger conditional bound applies whenever a lifted six-word uses three coordinates outside I. The cases s=0,1 are immediate.

Run `python3 -IBu verify.py`. The exact small finite space tests and the upper-envelope calculations require no external files.

