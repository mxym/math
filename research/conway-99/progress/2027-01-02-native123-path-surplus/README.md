# A positive three-vertex path in a raw 236 spends three surplus 137 marks

Zhang, Yongxian.

**Physical rigidity, at every rank and on every spectrum.** Suppose the positive singles of a raw charge-two cost-36 field Y contain a three-vertex path. Then that path supplies **the only two positive-single edges of Y**. In particular, it cannot coexist even with an isolated positive edge, on a one-negative-double field as well as on a genuine one.

**Rank-38 original application.** All stocks in the next two statements are original (zero seven-residue), not multiplied over the extensions. Put W=9T−5E, with T the genuine original 123 count and E the total number of positive edges on those fields. Then the original 236 isolate budget and original 137 surplus satisfy
```
L >= 4W,                  Delta >= ceil(3W/2).
If T=1: E=0, W=9,        Delta >= 27 and L >= 36.
```
There is no original-Hoffman absence assumption for these stock inequalities. For rank 38 with no ordinary 016 or genuine 026,121,230, these and a sharper use of an already known 042 representation bound yield the following actual graph-wide lower bounds on the unoriented genuine 018 count N:
```
F (unoriented Fano axes)  0    1    2    3    4    5    6    7    8
N, no extra assumption  704  701  699  697  695  692  690  687  685
N if T>0                709  707  704  702  700  697  695  693  690
```
Thus on L+226, where F≤1, N≥701 and T=0 throughout N≤706; with F=0 specifically, N≥704 and T=0 throughout N≤708. These are lower bounds, not realizability or whole-branch exclusion.

## The two edges are the whole edge set

Let D=3I−Adj, with station vector d_x=De_x. Use the [all-rank 236 positive-path correspondence](../2027-01-01-236-137-halfedge-ledger/README.md): positive-single components of any raw Y are singletons, isolated edges and three-vertex paths. On a marked path J=(a,b,c) the actual field S=D1_J−Y is a genuine 123, positive at a,c and zero at b. It has six positives and a matching on its seventeen negatives. At each matched negative u the field equation Adj S=−4S−2 gives exactly three positive neighbors. For a matching edge uv there is at most one shared positive neighbor by lambda=1. Its ends therefore meet at least five of the six positives of S. They cannot both miss a and c.

Outside J, Y(x)=−deg_J(x)−S(x), so Y(x)=1 precisely when S(x)=−1 and x misses J. No additional positive-single edge is possible: its ends would be a matching edge uv of the indicated forbidden kind. The path cannot have a positive extension by the component theorem; equivalently every external positive misses J outright. This proves the physical assertion, without native assumptions. The same proof does not exclude paths altogether.

## Distinct surplus marks come from all the paths of one 123

Use the [original 236 disjoint census](../2027-01-01-native236-odd-stock/README.md) and [original 137 debit](../2027-01-01-native137-mass/README.md). In rank 38 a raw original 236 without positive doubles is either genuine with seven positive singles (K fields) or has exactly one negative double and six positive singles (M fields). The positive-double class supplies exactly 66T−2E positive singles, 4E positive-single edges and no positive paths. Let R be the unordered positive-single edge count on all original raw 236s, A the positive-single site count and L=A−2R−48T−K. Define
```
h = 3(K+M)−(R−4E),        L=2h+18T−10E=2h+2W.
```
This follows from A=7K+6M+66T−2E. Every one of these K+M fields has at most three positive edges: without a path it is a matching on six or seven, with one it has precisely two by the preceding paragraph. Thus each path gives a separate field, contributes one to h, and h≥W. This proves L≥4W. Every genuine 236 has an isolated positive, independently of its palette.

On every genuine source set aside a single isolated positive for the standard K predebit. A path leaves four isolated positives in a genuine source and three in a one-negative-double source. For each of the W paths select **three** of its remaining isolated positives t. The actual field X=Y−d_t has charge one, cost 37 and a negative double at t. It has no positive double or triple, because t is isolated, the pivot was positive and all its neighbors increase by one. Its negative double(s) consist of t and possibly the pre-existing negative double if it misses t. Thus each X has at most two possible marked inverse pivots. These fields cannot be in the positive-double, negative-triple, or signed-unit positive-triangle predebits of the 137 census. A K-predebit has exactly one negative double, hence its unique marked inverse would identify the very same field and reserved site; our selection avoids those. All 3W marks are therefore in the surplus Delta, giving Delta≥ceil(3W/2).

In fact all marks arising from a **fixed S** are distinct without the factor of two. Suppose two marks give the same X at pivots t,u. If t=u then Y is fixed and has only one path. Otherwise S=D1_J−X−d_t=D1_K−X−d_u gives
```
D(1_J+e_u−1_K−e_t)=0.
```
The pivots are negative in S, since for their own path they were exterior isolated positives. Neither pivot lies in either path (a path uses S signs +,0,+). The displayed vector has value +1 at u, so its neighbor sum there must be three. Its only possible positive neighbors are the at most three sites of J outside K. Consequently u must meet *all* of J. But u and the middle of J would then be adjacent with two different common neighbors, violating lambda=1. This proves injectivity for fixed S, including when the alleged paths coincide. In particular Delta also exceeds or equals three times the number of paths lifted from any one S. A unique genuine original 123 has no positive edge by the [fixed-edge involution](../2026-12-22-123-ordinary-edge-stock/README.md) (it preserves the original class and has no fixed point). Hence its nine paths give 27 **distinct** surplus fields.

## The two lower-bound rows

In the [44-term original joint inequality](../2027-01-01-original-native-joint/README.md) the simultaneous costs include 188137T+1764172H+4753Delta+294L; all other omitted stocks are nonnegative. At T=1 the retained cost is at least 327052. Apply also the two [signed U planes](../2027-01-02-native339-gram-interval/README.md), now retaining Delta≥27 before rounding; H must already vanish throughout the tested low range. A second original 123, or one original Hoffman set, exceeds the available budget by itself. These checks give the second row. 

For T=H=0 there is a further small improvement in the same Gram proof. Each fixed distance-two pair is billed to a fixed oriented difference R=D1_A−D1_C from two anticomplete triangles. The [three-representation theorem](../2026-12-27-native042-at-most-three-representations/README.md) allows at most three ordered representations of this very field, not four. Each determines its whole axis, paid at most once. Thus with B frames at least ceil(2B/3) distinct dot-18 pairs are needed. We keep the old leaf-pair bound, without assuming their common tips independent. Replacing the old p term in the former exact Gram test gives
```
9B+ceil(2B/3)+4ceil(B/floor((a−2)/2))+2[3 does not divide a] <= a(a+1)
```
for B>0. The checker takes the minimum with the previous Turan, connectedness and pointed-price bounds; it removes one additional T=H=0 cell at F=4,N=694. For every F the T>0 or H>0 lower shelf now lies above the resulting T=H=0 bound, proving the first unconditional row.

**Reproduction.** Run `python3 -IB verify.py` next to the previous gram-interval release, or supply its pinned `census.py` path explicitly. The verifier exhausts the ordered two-mate endpoint cases, checks the branch accounting and reevaluates each earlier surviving integral row at the updated Gram and U bounds. It uses only the standard library and no solver. The upstream original 221 supporting-plane certificates remain unchanged.

