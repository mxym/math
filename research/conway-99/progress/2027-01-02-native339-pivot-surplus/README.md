# Dot-eleven hubs and one global cut for the original 339 frames

**Zhang, Yongxian.** Assume 7-rank 38, no ordinary 016 and no genuine 026, 121 or 230. F and N count unoriented genuine Fano and 018 axes in the graph, not just the original fields. Other counts below are original (seven-residue zero). The counting proof first assumes T=H=0: no genuine original 123 or original Hoffman indicator. At the tested endpoints this follows from the previous full four-absence prices as indicated below. No additional absence of 024 or of nonoriginal 123s is needed.

The resulting graph-wide lower bounds on N are
```
 F                  0   1   2   3   4   5   6   7   8
 N at least       707 705 702 699 697 695 693 690 688
```
This removes nine integer (F,N) cells beyond the two-pivot table. On L+226 (F≤1) the new threshold is **705**. It does not exclude L+226, and no particular six-mate isomorphism type is assumed absent.

### Genuine stock versus hubs

Use the [two-pivot theorem](../2027-01-02-native339-two-pivot-stock/README.md), including its normalization of six-mate frames. Write b=B₆ for the number of physical unordered full reciprocal pairs. In a full frame with partial blocks 01 and 23 there are six triangles with station fields Sᵢ. Write W=G−G′, where G has the even rim positives. The four high receipts are Zᵢ=Sᵢ−(−1)ⁱW (i=0,1,2,3). Its two hubs X=−G+2G′−1−S₁−S₃−S₅ and Y=2G−G′−1−S₀−S₂−S₄ are distinct negative-double original 339s, each corresponding bijectively to a genuine original 446 through its unique double. They vanish on the entire rim, while Zᵢ has +1 at the opposite rim root. Thus neither hub is any of the four charged receipts of its own frame. Using the triangle Gram from that theorem gives
```
X·Y=11;  (X·Zᵢ,Y·Zᵢ)=(11,4) for i=0,2; (4,11) for i=1,3.
```
The checker expands these products and the rim coordinates on all 2048 normalized labeled input boards. The rim sign, not a presumption that every charged Z is genuine, separates the fields.

Let gⱼ count genuine independent-positive original 339s with j missing positive pairs, g=g₁+g₂+g₃; q of the Q negative-double originals have their positive pair missing. Here a=g+q is the number of different high fields, i.e. fields with at least one missing pair. In a frame at most min(4,q,Q−2) of its four receipts are nongenuine. By the known [fixed-missing-pair capacities](../2027-01-02-native339-fixed-missing-pair/README.md),
```
b (4−min(4,q,Q−2)) ≤ 2g₁+8g₂+12g₃       (b>0).
```
When Q=2 the whole original six-mate path stock uses **only genuine** receipts. Apply the previously checked [local incidence bound](../2027-01-02-native339-no-three-leaf-prisms/README.md) with (g,g₁,g₂,g₃,0): all neighbors required by that path count are themselves *used* charged receipts, so the removal of the q nongenuine high sites does not remove an available endpoint of any of its counted pairs.

### The dot-eleven payment

Put h=max(0,2−(Q−q)); if b>0 every frame has at least h high hubs. Let L be the number of distinct unordered dot-eleven pairs among all high fields. The products above force L≥0,2,5 for h=0,1,2 respectively. Moreover
```
3 binom(L,2) ≥ hb;                 binom(L,5) ≥ b if h=2.
```
Indeed choose the path of two dot-eleven edges from each high hub to its same-parity receipts; the two opposite ends have product 18. Each such unordered pair of edges identifies its center and ends and occurs in at most three frames by the published [anticomplete triangle difference inverse](../2026-12-27-native042-at-most-three-representations/README.md) and whole-axis uniqueness, as applied to this path in the local incidence bound. In one frame its two hub contributions differ. When both hubs are high, the five dot-eleven edges used here comprise a double star on six vertices. Its four leaves are intrinsic to the edge *set*, even if it does not induce the entire physical dot-eleven graph. Their three dot-four edges form the published four-receipt path with globally unique middle; hence the five-edge subset cannot encode two frames. No assumption of disjoint hubs between frames is used.

In the [centered Gram estimate](../2027-01-02-native339-gram-interval/README.md) a dot-eleven pair contributes zero in place of the default upper allowance 14; it is not one of the older credited pairs of products 4,18,−3. With r=min(2,⌊(a−2)/2⌋), one therefore has for b>0
```
9b + ⌈2b/3⌉ + 4⌈b/r⌉ + 2[3∤a] + 2L ≤ a(a+1).
```

### Projection and the physical cut

Fix an **unordered** pair of actual negative-double hubs and then order it once as X,Y. Among frames using it, the charged fields fall into two disjoint sets determined by their actual products (11,4) or (4,11) with this fixed pair; reversing a frame's normalization simply exchanges the sides. Use ONLY those fields actually charged on at least one such frame; let their respective sizes be l,r and let m be the number of these frames. Each frame uses two distinct fields on each side. All three of its dot-four path edges cross the cut. These path edges have global single use by the [whole-axis determination](../2027-01-02-native339-one-per-axis/README.md) for full frames (stronger than the separate *partial good–good* stock shared with five-mate frames). Each of its leaf pairs has dot **minus three**, not four, crosses the same cut, and can be used at most u=min(2,l−1,r−1) times. Indeed the two intermediates lie on opposite sides of the cut and, at a fixed leaf pair, cannot repeat by single use of the incident dot-four edges; the global two-prism bound is independent of the cut. Each frame uses one internal dot-eighteen pair on each side, and each is used at most three times. Thus
```
3m+⌈m/u⌉≤lr;   ⌈m/3⌉≤binom(l,2),binom(r,2).
```
This is not the five-mate e+e₂ budget, nor a claim that every edge crossing this cut is used. In particular Q=2 fixes the pair *for the entire graph*, both hubs are nongenuine and cannot be charged, l+r≤g, and 3b+⌈b/2⌉≤⌊g²/4⌋.

For the t=l+r distinct physical fields *in this union* form the sum S of their centered versions Z+1/3; it includes both endpoints of every marked charge counted for these m frames. The centered hubs are orthogonal of squared norm 28. The scalar products of S with them are −7r and −7l. Its squared norm is at least 7(l²+r²)/4; also it has the earlier arithmetic lower bound 28 if 3∤t. The usual Gram upper bound on S uses ≥3m distinct dot-four, ≥2⌈m/3⌉ distinct dot-eighteen (the two sides are disjoint), and ≥⌈m/u⌉ distinct dot-minus-three pairs. Dividing by 14 and rounding gives
```
9m + 2⌈m/3⌉ + 4⌈m/u⌉ + max(2[3∤t],⌈(l²+r²)/8⌉) ≤ t(t+1).
```
For Q>2 the cut need not work globally. Instead one fixed unordered hub pair owns at least ⌈b/binom(Q,2)⌉ frames after assigning each frame one actual pair (the stated construction supplies it). Apply this bound for that many frames and their charged fields only, t≤a−h since at least h of the fixed hubs are high and neither can be charged on that subfamily. For Q=2 this recovers the genuine-only specialization.

### Five matches and parity

The [446 cap-deficit](../2027-01-02-native446-cap-deficit/README.md) gives c′=2g₁+3g₂+3g₃+2Q mandatory individual edge losses, all on shifts of fields outside the complete-genuine reciprocal pairs (including all 446 precursors). The number I−g of complete genuine fields is even by fixed-point-free reciprocity. Each failed one of the six tip matches on a complete pair accounts for a loss at its own shifted field, distinct across sites and across complete parents: the four other sites on that six-positive matching already fix two edges; if the exceptional zero neighbors are not adjacent, the third edge is absent. These losses are disjoint from c′. Complete pairs with 0 to 4 matches consume at least two such losses and five-mate pairs consume one. Thus
```
0≤2b≤I−g,      B₅+2b≥I−g−(d−c′).
```
If Q≤1, b=0 and the [five-mate four-prism exception](../2027-01-02-native339-five-matched-fork/two-pivots.md) is also impossible. The [shared partial-block upper bound](../2027-01-02-native339-five-matched-fork/partial-stock.md) gives B₅≤e+e₂. For a set of v high fields its dot-four graph has at most min(binom(v,2),⌊(v(v+1)−2[3∤v])/3⌋,⌊3v²/8⌋) edges by the centered Gram and the absence of a five-clique. For e,e₂ take v=a,g₂+g₃ respectively. These comparisons use a common bank, not two independent claims on the same six-mate incidence.

One further exact parity is d≡K+I (mod 2). Mark an unordered original-236 positive-single edge uv in the raw field Y. For D=3I−Adj, S=dᵤ+dᵥ has norm 36 and S·Y=22; S−Y is original neutral cost 28 and is +1 at both u,v. Every such neutral field is unit here: translating a double gives original charge of absolute value one and cost at most 23; cost 23 must be a literal station up to sign since T=H=0 (a triple gives smaller-than-minimum cost). The starting neutral field would then be a difference of two station columns of norm 0,42 or 56, not 28. Conversely a marked positive edge in any original oriented genuine 028 field V gives back S−V of norm 36, with both endpoints positive singles. For each axis, summing Adj V=−4V over each 14-point shore shows the two shores have the same edge count: both give cross edges=56+twice their respective internal edges. Thus the total R=693a486 of marked raw 236 edges is even; use d=3K+9I+6Q−R. This parity does not say R counts only genuine 236s.

### Exact verification

Run `python3 -IB roles.py` and `python3 -IB census.py`. If upstream directories are renamed, pass the five paths to census.py in the order two-pivot-stock, 702-stock-exclusion, 446-cap-deficit, no-three-leaf-prisms, gram-interval. The optional last argument is F=0,...,8 written as a plain integer for parallel checks. No solver or saved projection bins are used. The integer census checks the earlier six 221 prices as already certified, intersects the preceding integral bins with the physical requirements here, and stops at the first retained necessary parameter tuple (not a graph) or the independently proved T-positive lower bound. One original Hoffman set is over budget at every excluded endpoint.
