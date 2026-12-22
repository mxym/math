# Fixed Fano-private signed patterns bound the whole 13-rectangle price
Scope and notation as in fe72c1f2 and 4ceebe23: rank38 final seven-palette, each decomposition edge assigned once, and only the product-13 edges are counted here. No nonexistence claim. Let v be one fixed actual Fano line, oriented once, and C its 14 sites. The 28 splits in fb7fe829 give canonical sources f,g with f−g=v, six common positives, seven common negatives. On C the midpoint p=(f+g)/2 has 2p=L with +1 on Xr,Yr (four out of each shore), −1 on the other three per shore, and exactly seven Fano edges across Xr,Yr. The opposite orientation gives −L. The 28 split pairs and 56 oriented sign patterns are modeled in the exact verifier below in the standard cyclic Fano-complement coordinatization.

In a fixed real 13-rectangle the two parallel 13-sources have midpoints p,p' with signs chosen by their common +2 root t; hence w=p+p'. They cannot lie in the same physical split: in that case canonical within-bin f_i·f_j=a∈{9,10,12}, f_i·v=f_j·v=7, ||v||²=14, whence canonical midpoint product a−7/2. As both midpoint norms squared are 33/2, a sum or difference of norm squared 28 requires |a−7/2|=5/2, impossible. The 1512 unordered oriented cross-bin pairs collapse at restriction w|C=(L_i+L_j)/2 to 1386 distinct NONzero patterns, 1260 singly and 126 doubly represented. Each bin contains at most eight actual sources. For every choice of a physical source in the first bin and fixed w, signs, v and the second midpoint p'=w−p are fixed; p' and ±v/2 recover the other two fields and the rectangle. Thus every (physical v, unoriented w) has at most 2·8=16 actual 13-rectangles: fix either sign of w before invoking the dictionary; negating all fields doesn't create another rectangle. This covers central single, adjacent double and nonadjacent double, including native/dependent residues.

**Physical 123 tariff.** With y an actual charge-one unit 123 and y·v=0, charge a single 9 to its unique y, and an adjacent double 14 to each of its two distinct y. Denote the resulting weighted load at (v,y) by T. Let k=2 if [v] and [y+1/9] are independent, else k=8, including native y (4ceebe23); every physical split has at most k ticket-eligible sources. Every source can be spent at most once at this fixed y by the signed-site ticket reconstruction (78088236). The following bounds are ON T, not multiplied by the number of sites:
 
| y restricted to C | no positive edge | one positive edge |
|---|---:|---:|
| identically zero | 54k | 74k |
| nonzero | 45k | 55k |

Only y with y·v=0 is eligible. In particular an unconditional upper over Fano lines is d(432U+160E), d=G014/2; if [y] independent the indicated contributions may be reduced to 1/4. This does not price nonadjacent doubles.

For the enumeration let Z be the 15 Fano-blind sites; H the 70 height-one sites (each has one X and one Y parent in C). A1_C=4·1_C+2·1_H and A²=12I−A+2J give A1_Z=3·1_H. Thus Z is independent and each H sees three Z. Set c=sum_X y=sum_Y y. Summing Ay=−4y−2 over C and using sum y=−11 gives sum_Z y=3+6c. For sign counts pZ,nZ,pH,nH one has nZ=pZ−3−6c, pH=6−pC−pZ, nH=17−nC−nZ. Every Z negative sees ≥2 positives (all in H), each Z positive sees ≥6 negatives (also in H); count incidences to get 2nZ≤3pH and 6pZ≤3nH. Each Z negative must see some positive pair in H, with pair codegree≤2, so nZ≤pH(pH−1). Globally if the positive shore has e≤1 edge the negative shore has e+1 by Ay; enforce only these total caps on the restriction.

For a ticket the common site t is necessarily outside C, since both parallel 020 pairs have common sign there. If blind then t positive on both signed sources forces both signs canonical (only canonical common positives can be blind), and w|C=−y|C. If height one, its X,Y parents see negative half values on both signed midpoints: a canonical common positive sees parents Xn,Yn and a reversed common negative previously saw parents Xr,Yr. Therefore w|C is −1 at each parent, y=0 there, and w|C=−y|C−1_x−1_z because w=d_t−y. This gives all labels (one combined blind label, or the ordered pair of parents) accounted by the verifier. Multiple physical roots realizing the same label need not be different: charge only by per-bin slots, not per physical choice of root. At most pH bright labels and possibly the blind label occur. At most two such labels can charge 14, none if the only positive edge is already in C. Padding lists of labels or allowing both extremes always gives an upper. If two roots occupy one label its weight can simply be 14.

For a fixed allowed choice of labels give each unordered bin pair the maximum weight (9 or 14) allowed by any such label, and each bin the maximum weight of its incident pairs. Every actual rectangle uses two distinct split slots, one at each end, and each bin has at most k slots; hence 2T≤k times the sum of bin maxima. Also the same unordered bin pair supports at most k rectangles at this y, regardless of number of labels, so 2T≤2k times the sum of edge maxima. The exact maxima of these two simultaneous bounds, taken over all enumerated physical supersets, divided by k are shown in the table. No optimizer nor floating arithmetic is involved.

**Nonadjacent double.** For an unoriented q perpendicular to v the shifting q=w−d_t+d_s requires a different Fano, and t,s are opposite q-sign sites, nonneighbors, both outside C. Fix orientation q once (opposite orientation maps (w,t,s) to (−w,s,t)). Each q line has 21 such nonedges total and hence ≤21 possible w; already 16 per (v,w). Sharpen: distinct orthogonal Fanos have intersection four, one of each signed cell (2026-12-20-norm14-all-intersect-orthogonal-ten.md). Two q-positives and two q-negatives lie in C. Deleting them from q's 21 opposite nonedges removes at least 4·3−4=8 distinct pairs. Thus ≤13 nonedges remain, and the total P_D,13 ≤ 208 d(d−1) (zero if d≤1). This still counts distinct *ordered roles* for the two Fano lines. It is an upper, not a guaranteed supply.

```python
from itertools import combinations
from collections import Counter,defaultdict
X=range(7); A=[{j for j in X if (j-i)%7 not in (0,1,3)} for i in X]
patterns=[]
for X0 in combinations(X,4):
 for Y0 in combinations(X,4):
  if sum(len(A[i]&set(Y0)) for i in X0)!=7:continue
  z=tuple(1 if i in X0 else -1 for i in X)+tuple(1 if j in Y0 else -1 for j in X)
  patterns += [z,tuple(-a for a in z)]
D=defaultdict(list)
for i,j in combinations(range(56),2):
 if i//2!=j//2:D[tuple((a+b)//2 for a,b in zip(patterns[i],patterns[j]))].append((i,j))
assert len(patterns)==56 and not (0,)*14 in D
assert Counter(map(len,D.values()))=={1:1260,2:126}
E=defaultdict(lambda:defaultdict(set))
for s,pairs in D.items():
 yn=tuple(-a for a in s)
 for i,j in pairs:
  pair=i//2,j//2
  if i%2==j%2==0:E[yn]['blind'].add(pair)
  for x in X:
   for z in X:
    if s[x]==s[7+z]==-1:
     tmp=list(yn);tmp[x]=tmp[7+z]=0; E[tuple(tmp)][x,z].add(pair)
assert len(E)==3746
M=Counter()
for y,loc in E.items():
 pc,nc=y.count(1),y.count(-1); c=sum(y[:7])
 if c!=sum(y[7:]) or pc>6 or nc>17:continue
 ep=sum(y[x]==y[7+z]==1 for x in X for z in A[x])
 en=sum(y[x]==y[7+z]==-1 for x in X for z in A[x])
 for pB in range(7-pc):
  nB=pB-3-6*c;pH=6-pc-pB;nH=17-nc-nB
  if not 0<=nB<=15-pB or nH<0:continue
  if nB and pH<2 or pB and nH<6:continue
  if 2*nB>3*pH or 6*pB>3*nH or nB>pH*(pH-1):continue
  bl=('blind',) if pB and 'blind'in loc else ()
  L=[k for k in loc if k!='blind']
  for e in range(2):
   if ep>e or en>e+1:continue
   for chosen in combinations(L,min(pH,len(L))):
    used=bl+chosen
    for adj in ([()] if e==ep else combinations(used,min(2,len(used)))):
     vertex={};edges={}
     for key in used:
      v=14 if key in adj else 9
      for i,j in loc[key]:
       vertex[i]=max(vertex.get(i,0),v);vertex[j]=max(vertex.get(j,0),v)
       edges[i,j]=max(edges.get((i,j),0),v)
     M[e,not any(y)]=max(M[e,not any(y)],min(sum(vertex.values()),2*sum(edges.values())))
assert dict(M)=={(0,False):90,(1,False):110,(0,True):108,(1,True):148}
print('PASS',len(D),Counter(map(len,D.values())),len(E),dict(M))
```
Independent complete standard-library replay matched 1,386 restrictions (1,260 single and 126 double), 3,746 ticket restrictions and all four doubled tariff maxima 90,110,108,148.
