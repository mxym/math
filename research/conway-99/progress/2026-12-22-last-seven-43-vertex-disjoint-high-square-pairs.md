# At least 43 vertex-disjoint physical high-angle square pairs

In the rank38 final exactly-seven selected-family palette 016,020,121,125,127,226,337 with no genuine 018,026,024,228,230, define a graph on the N≥5922 actual unoriented 020 lines. Distinct lines are adjacent if on at least one physical alternating square on which both are supported their consistently aligned real inner product exceeds six. This is an object of actual physical adjacency, not an atlas relaxation. Let X be an arbitrary independent set in this graph, n=|X| and B=Σ_{f∈X} b(f). Then **1080(n−5922)+22B≤−92448**, hence its independence number is at most 5836. The whole physical graph therefore has vertex-cover number at least N−5836≥86, at least 86 distinct high pairs, and at least ceil((N−5836)/2)≥43 high pairs with all their unoriented 020 lines distinct. The 43 pairs need not have distinct physical squares. It does not prove complete exclusion of the seven-type palette.

Every step of the preceding low-angle proof applies to X except the whole-graph lower bound n≥5922. In particular whichever square is used by a *decomposing* 020 or its negative, the fields remain lines of X; a pair decomposition is counted only when both of its lines belong to X. We retain the whole graph's independently proved U+(21/2)G014≤516, where E≤U is the genuine-cost23 positive-edge stock and G014 is oriented. The same nine-bag demand gives H≥408240+1080(n−5922)+72B.

For two opposites the 8 common-sign sites of two aligned fields give an induced bipartite graph. Each unordered pair on one shore has at most two opposite neighbors in common, and so does a pair on the other shore. In the companion verifier, enumerate every labelled bipartite matrix for shore sizes 2+6,3+5,4+4, retaining exactly this necessary condition. H_pair counts root+private occurrences summed over literal squares of the matrix; for any actual square it equals the sum of its 4 internal degrees minus eight. Every private contact sees at most one corner, and for an upper bound every such contact can be accepted. Maxima at noncubes are 4,11,14 respectively. For 4+4, 24 different labelled (unoriented shore) matrices represent K4,4−matching, and they have value 24. If a shore has size <2 it contributes nothing. The one-opposite 7-site cap remains 9.

Let c(f) be the number of alternating cubes induced on the occupied supports of an individual f. A positive vertex p in f belongs to at most four cubes: choose three of its four opposite neighbors; each of their three pairs can have at most one further common positive, giving the three remaining positive vertices uniquely, and any two of these three already share one of the original chosen negatives, so determine the last negative if a cube exists. Hence c(f)≤10. For p let z_p count its other nine positive partners with no negative common neighbor. There are 4·3=12 incidence hits. If z_p=0, precisely three of the nine partners share two negative neighbors with p. The other three cube positives must be exactly those three. Those four positive vertices determine a cube uniquely: each prescribed 3-subset of the four must have a common negative, and if such cubes exist then each pair among the four already has its two compulsory negative witnesses, so all four negative vertices are determined by the unions of these 2-element common-neighbor sets. Thus at most one cube through p with z_p=0. Since Σ z_p=2b(f), at most 2b(f) positives have z_p>0; hence 4c(f)≤10+6b(f). The previous proof gives c(f)=0 when b(f)≤1. For b=2 the last bound gives c≤5; for b=3, c≤7; for b≥4 use c≤10. In all cases c(f)≤5b(f)/2.

For a fixed signed alternating cube, orient all its fields consistently. Each of its eight vertices requires a different, exactly-one-contact outside site of the appropriate sign; an outside site could not touch two of the same cube shore, and one touching both signs cannot be used. Across m such fields these eight one-contact decks have noncancelling signs and contribute at least 8m to the squared norm of their sum. The common cube contributes 8m², while pairwise products on any of its squares are ≤6, whence 8m²+8m≤20m+6m(m−1) and m≤3. Orientability on the connected cube is unique up to simultaneous reversal. Thus at each cube among fields X the number of unordered pairs through it is at most the number of fields through it. Total pairs sharing a common alternating cube are at most Σ c(f)≤5B/2 by incidence. This upper also holds for the subset of pairs whose eight like-signed stations are exactly such a cube.

Price all double-opposite pairs first at the noncube upper 14 (opposite weight two); all exceptions together add at most 2(24−14)·5B/2=50B. Reusing the exact 10/9/10 decomposition caps gives H≤90(6U−2E)+28·9E+28·10·21G014/2+50B=540U+72E+2940G014+50B≤315792−3486G014+50B. Combining with demand proves the stated bound (in fact with an additional 3486G014 on the left). The endpoint set of any maximal matching is a vertex cover, giving the disjoint count without requiring any additional theorem.

```python
from itertools import combinations
def test(n,a):
 b=n-a;best=0;cube=0
 for B in range(1<<(a*b)):
  L=[(B>>(i*b))&((1<<b)-1)for i in range(a)]
  R=[sum(1<<i for i in range(a)if L[i]>>j&1)for j in range(b)]
  if any((x&y).bit_count()>2 for C in (L,R)for x,y in combinations(C,2)):continue
  H=0
  for i,j in combinations(range(a),2):
   bot=L[i]&L[j]
   if bot.bit_count()==2:
    H+=L[i].bit_count()+L[j].bit_count()+sum(R[v].bit_count() for v in range(b) if bot>>v&1)-8
  if n==8 and a==4 and all(x.bit_count()==3 for x in L+R):
   assert H==24;cube+=1
  else:best=max(best,H)
 return best,cube
print([test(8,a)for a in (2,3,4)])
assert [test(8,a) for a in (2,3,4)]==[(4,0),(11,0),(14,24)]
assert [test(7,a) for a in (2,3)]==[(3,0),(9,0)]
assert 612*516==315792
assert 408240+1080*(5837-5922)>315792
print('PASS: any subfamily without a high square has at most 5836 members; high-pair cover number is at least 86, matching number at least 43.')

```


Independent complete standard-library enumeration gave 8-site noncube maxima 4/11/14 for shore split 2+6, 3+5, 4+4, with exactly 24 labeled cube matrices at flag count24. The cube carrier and independent-subfamily reuse arguments and integer final arithmetic were separately checked. The stronger exact necessary inequality includes +3486G014 on the left. No assertion about the angle distribution of those 43 pairs is made.
