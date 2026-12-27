# Six equal isolated-root receipts on four common positives: the actual nonunit inventory

Zhang, Yongxian

Work with actual signed-unit 125 fields, and count unordered physical pairs with four common positive sites S and six common isolated-negative stars R. This is the nonunit-difference part of the [four-positive covariance](https://github.com/mxym/math/commit/e81359a47ed901d24cf44be9a24b28c2e612a4d1). Let s=||F||²<=38 for F=Y−V; A,B are the three private positives, K are the other common negatives and m=|K|. Write e for edges of A--B; x,y for its degree-two vertices in A,B (so o=x+y is the number of double sites of F). For any short pair with nonunit difference, the following classification holds at every rank.

* Either e=3,x=y=1,s=26; this is treated separately.
* Or e=4,x=y=2, the graph A--B is a complete 2-by-2 square on the four doubles plus two isolates, and s=34 or 36.
* The s=36 class requires a **genuine 230**, so it vanishes in either no-230 support. The s=34 class requires genuine 228s. If U is the number of actual positive-charge 228 fields, the **entire squared-34 inventory in this bin is at most 6U physical pairs** (zero when 228 is absent). No restriction on 018 or 026 is used in this classification of *nonunit* differences.

### Initial exact boxes and the physical square

For completeness, any positive double of a neutral integer F shifts by a station d_i=(3I−G)1_i to a charge-one field of norm s−5, so s>=26 (the charge-one minimum is 21). The x positive doubles are mutually nonadjacent: they belong to the independent A. After shifting all of them, D_X−F has charge x and norm s+2x²−7x, with x positive entries remaining at those sites. The coordinate sum −11x therefore gives s>=20x−2x², likewise for y. Thus x,y<=2. By the covariance, 4m>=12+7e−10(x+y), while s=30+2(x+y)−2m. Enumerating the elementary 3-by-3 degree-at-most-two incidence matrices, up to swapping directions the only nonunit possibilities are
```
(e,x,y)=(3,1,1) : s=26
        (4,2,2) : s=32,34,36,38
        (5,2,2) : s=32,34.
```
Each double, being positive in one field and negative in the other, has exactly two positive neighbors in that other field (two A--B edges, no S neighbor). Thus it is **isolated** among that field's negatives. In particular K sees no doubled vertex. When x=y=2 every K site must see the sole remaining ordinary private positive p of A and q of B by triple saturation. Thus m<=2 by the SRG common-neighbor bound, and every K is a (1,1) site. The stronger covariance 3m>=12+7e−40 excludes e=5, and m=(38−s)/2 excludes s=32. The remaining e=4 bipartite board must be exactly the square above.

### Internal edges and translation

Write X for the two positive double sites and Z for the two negative doubles. Give each signed shore the weights |F(v)|. The weighted unordered internal edge counts on the two shores agree (sum GF=−4F against each shore; their squared weights agree); call this integer P. The doubles have no same-shore edge: each is an isolated negative of the other source and both private triples are independent. Thus P counts unweighted edges among singles. For j=s/2−4, the [two-source charge transfer, formula (3)](https://github.com/mxym/math/commit/a622a43e0f88dbecc677c733e1e539627d2ab51c) gives a charge j−8 field of norm 128−29j+2j²−14P, which is at least 11(j−8). At s=34,36,38 this gives respectively P<=2,3,4. If s=38, K is empty. The ordinary p needs six Y-negative neighbors, misses B and has no positive neighbors. By the neutral row it sees 4+deg_same(p) in weighted opposite shore, and this is exactly its Y-negative degree since it misses B and K. Hence deg_same(p)=2. All at least three negative edges of V now lie on the positive F shore with p removed, forcing P>=5. This is impossible.

For s=34,36 consider H=D_X−F. It has charge 2 and norm s−6. The two X sites are positive singles of H. Each X has as weighted opposite neighbors precisely the two members of Z (total weight four) and four more distinct J-singles: the neutral row totals eight and the X sites have no same-shore neighbors. These four additional points for each X are disjoint, since the two X sites already have their two allowed common neighbors in Z. Consequently among the j−4 J-singles, exactly j−12 are also H-positive (both sites of Z are H-zero). None is omitted from this count. For s=34 we now have 2+1=3 positives, and for s=36 we have 2+2=4. Their defect 2 per positive exhausts H²−22, so *all* sites of H are 0 or ±1, with no other positives. Thus H is a genuine 228 or 230, not just an integer field in the corresponding shell. The opposite choice H'=D_Z+F gives a second such field. Their positive sets are disjoint: the extra H-positive singles are on J but not Z, and the extra H'-positive singles are on I but not X. This proves the 36 exclusion in no-230, and that 34 is impossible when 228 is absent.

### A uniform physical inverse for 34

Now s=34. The unique H-positive outside X is q (it misses X), and likewise H' singles out p. Indeed F alone determines X,Z, and the two simple sites p,q are precisely those unique unused singles. The sets K={k1,k2} are the two common neighbors of the nonadjacent p,q, so also fixed by F. They are nonadjacent to each other, as otherwise their two already shared neighbors p,q violate lambda=1. Each K site has equal weighted height h into either F shore by GF=−4F, and misses the doubles. Its Y-negative degree is h−1 (all the opposite singleton neighbors except q; neither K-K nor K-R edges). Its Y-positive degree is 1+deg_S, so deg_S=h. Moreover p has no same-shore neighbor: its required six actual negative neighbors are four weighted opposite neighbors plus K. In either field all internal F-shore edges therefore contribute negative edges. Accounting for all 3+e(S) negative edges gives
```
h(k1)+h(k2)=5+e(S)−P.
```
The S neighborhoods of k1,k2 are disjoint because they already share p,q. Their heights sum at most four. Thus P=1 or 2. If P=1, the heights sum four and every S site sees exactly one K.

For clarity, the number w of blind sites and the exterior integer heights satisfy
```
w + sum_{h>=3} binom(h−1,2) <= 17−5P .
```
Here the positive shore indicator is weighted by absolute values, with mass j=13, squared weight j+4 and 2j−4 support sites on the two shores together. Summing G²=12I−G+2J and subtracting the internal contributions gives exterior height sum 10j−4P and square sum 2j²−4(j+4)−18P−sum d_i². The d_i are same-shore degrees, ordinary because of double isolation, and sum d_i²>=4P. Summing (h−1)(h−2)/2 gives j²−19j+95−5P or less, as claimed. At a blind point, all 14 neighbors are exterior of total height 2j=26. Therefore deg_W<=floor((28+17−5P−w−26)/2).

K and all colors on F are fixed. For P=2 we have w<=7. Between two possible completions, four S positives can change and at most one of the six R negatives can change. Even allowing opposite crosses, the squared distance is at most 2(4+1)+2·2=14. If a double appears it would require distance at least 26, impossible; without a double it is at most 10. Thus each such axis has at most one pair.

If P=1 then w<=12 and deg_W<=4 since w>=6. A blind S positive would require six or more negative neighbors, but could see only its one K and at most four R, impossible. Hence S never uses W. All pairs of distinct completions have signed-unit difference and squared distance 2(t+b), where t<=4 counts changed positives and b counts changed members of the six-element R set. They must have b>=4: otherwise distance is at most 14, and equality would trade four positives, forbidden for a genuine 014 by the [unrestricted Fano two-source proof](https://github.com/mxym/math/commit/5f7b2739de2be6fb02cd50c6b195b894c07077da). In particular distinct completions have different 6-subsets R in W with pairwise intersections at most two. If n such subsets exist, and d(v) counts their incidences, then
```
36n²/12 <= sum d(v)² <= 6n+2n(n−1),
```
so n<=4. This is a bound on actual pairs, not only formal cuts.

Finally an unoriented physical F in the 34 class uses the two different genuine 228s H,H'. Given H and a choice of two of its three positives, the reconstruction F=D_X−H is unique (up to the one chosen sign for comparison). Therefore the number of unoriented axes is at most 3U/2. With at most four pairs on each, the claimed total is at most 6U. This ledger is not automatically disjoint from previous 228 invoices.

Run `python3 -IB six-four-cross-square.py` for the 512 incidence graphs and exact integer bounds.
