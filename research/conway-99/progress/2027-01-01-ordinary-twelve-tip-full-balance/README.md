# A full-edge balance at every twelve-tip, five-pair ordinary star

Zhang, Yongxian

In a hypothetical station-rank-38 SRG(99,14,1,2), orient all m ordinary 016 lines through a station positively there. Suppose their union of negative tips consists of twelve neighbors, including five complete mate pairs. Let s be the number of distinct full pairs. Then

    220s ≥ 218m+2480; in particular s ≥ m+12.

The integer conclusion uses the [23-line cap](../2027-01-01-ordinary-star-full-edge-23/README.md) (in fact m<30 suffices). In particular a 21-line star here needs at least 33 full pairs, independent of the collision cost, of external empty points, or of palette. This is not an exclusion of all 21-line stars.

## From a field to a block

Use the ordinary-star four-tip representation in the cited full-edge theorem: each real line gives a four-set of tips, containing five full pairs and one private pair. No triple recurs; no private pair is used in any other block. All pairs used are nonmate. The graph H on the twelve tips consists of the full pairs. There are 61 nonmate pairs, of which s are full, m private, and 61−s−m unused gaps. Each load n is the number of blocks on its full edge.

At a tip let e indicate whether its mate is active. Let a be its block count, b its number of private occurrences (also its number of distinct private neighbors), c its degree in H, g its gaps, and h_n the counts of its H-neighbors by load. Then

    c+b+g=11−e,    Σ h_n=c,    3a=b+Σ n h_n,    b≤a.

The opposite corners of the blocks on any full edge of load n are 2n distinct tips, none of them either endpoint's mate. Hence n≤5, and a 5-edge must join the two unmatched tips, with at most one such neighbor at a tip. A tip in use has c≥2. The unordered pairs within triples opposite the tip are all different. Of the resulting 3a pairs, exactly 3a−2b have both endpoints among the c full neighbors. As at most six mate groups are available after dropping the anchor's group, any t eligible tips have at most L(t)=binom(t,2)−max(0,t−6) nonmate pairs. Hence 3a≤L(c+b), 3a−2b≤L(c).

On a full edge write x for the number of its n blocks in which the anchored tip is an endpoint of the private edge. At least 2n−x of the 2n opposite corners belong to the c−1 other full neighbors; thus x≥max(0,2n+1−c). If the partner's mate is present among the c full neighbors it is unavailable and the last lower bound increases to max(0,2n+2−c). At least 2 max(0,c−6) partners have their mate present. The verifier assigns these flags as cheaply as possible, subject to x≤n at each partner. All lower costs must together fit within 2b: every private occurrence uses precisely two full edges at that tip. The 1,837 tip columns retain all these possibilities; no bound on m, on the total number of gaps, or on far-site flows was imposed.

## Double-ended edge accounting

Group tips by t=(e,c,a=b). For an H-edge joining classes t,u, let x,y count its blocks in which the first, respectively second, endpoint is private. The full edge cannot itself be private, so x+y≤n. Put r=n−x−y. A class with a=b has its endpoint private in **every** one of those n blocks. Edge columns retain every n≤floor((10−e_t−e_u)/2) which occurs on both classes' tip columns and every x,y satisfying the lower bounds above, x+y≤n. Omitting actual partner-mate restrictions at this stage enlarges the domain.

At a tip of class t, the h_n sockets are consumed by full edges of the respective loads. Each private occurrence accounts for two units of the x bank. In a block in which the tip is nonprivate there is exactly one other nonprivate tip; the full edge between them contributes exactly one unit r to this tip. Consequently its r bank is a−b, not 2(a−b) or 3(a−b). At both ends of every edge, the columns subtract one load-n socket, x or y from the private bank, and r from the nonprivate bank. This cancels all those rows exactly, including when t=u.

## Check the integer price

The standard-library script below checks every scalar product with the integer prices in weights.txt. A tip costs at least −8 and an H-edge at least −2, so the actual total is ≥−96−2s. The only uncancelled weights are: 1000 for each tip, −128 per e, −109 per gap incidence, 335 per block incidence, −888 per private incidence, and +2 if the two unmatched tips form a full edge. Their respective totals are 12,10,2(61−s−m),4m,2m and at most one. The actual total is therefore at most −2576+218(s−m), giving the displayed inequality. The verifier needs neither an optimization package nor a cached graph.

    python3 -IB verify.py
