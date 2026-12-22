# Minimal 020 has eight possible induced cores

Research progress, 2026-12-22. Zhang, Yongxian.

In the absence of genuine 228, a true020 with exactly fifteen internal alternating squares has one of exactly eight abstract bipartite cores, up to exchanging the shores. These are abstract 20-vertex patterns, not constructions of a Conway graph or a statement that all eight extend into one. The earlier conditional square cap45 and overall line count5848 force at least thirteen such minimal lines if there are no high-angle squares; a proof that none of these cores admits a full extension would eliminate that low-angle branch. No such extension impossibility is claimed here.

# Classification of minimum-square true020 cores (no228)

On a genuine 020 with no 228 the twenty nonzero sites form a bipartite 4-regular graph with ten on each independent shore. Its 10×10 incidence matrix M therefore has entries 0,1 and row/column sum four. Let b be the number of pairs in the first shore with no common neighbor in the other shore. Every pair has at most two; the total of all 45 codegrees is 10*6=60, so there are 15+b double pairs. Each double pair yields a distinct C4. By symmetry this holds on the other shore with the same b.

Suppose b=0. Every pair meets in one or two. The graph D on the first shore joins the doubles, and is cubic because at each of its ten sites the total common-neighbor count with the other 9 is 4*3=12. Therefore MM^T=3I+J+D. A column of M, a four-set S of first-shore sites, has exactly three of its six pairs in D: it meets three other columns twice and six once, and the three repeated pairs are distinct. Thus the ten columns form a decomposition of all pairs weighted 1+D into ten four-subsets of D, each with exactly three internal D edges, and distinct columns must meet in one or two sites. The converse follows since decomposing all weights gives each point total 12 pair occurrences, hence four incident blocks, and the column conditions yield exactly the prescribed b=0 graph. No graph extension is asserted.

The standard-library script uses only explicit ten-site finite calculations. First generate cubic graphs by completing their successive smallest vertices; after i's edges have been put in, future vertices are an independent unfinished set at that stage, so relabeling them to permute identical vectors into the processed vertices loses no candidate. Fix the first three neighbors by symmetry. Final canonical keys are exact individualization/refinement with minimum over all possible splittings, keeping the processed shore fixed where indicated. This gives 21 cubic D up to renaming. Require determinant(3I+J+D) to be a whole square (including zero). Then cover a most-constrained unfilled pair; branching on the first newly selected column hitting the pair avoids repeated orderings, and the second occurrence of a double remains to be covered. Remove overfull pairs and all disallowed column intersections. The nonempty indices are 3,11,12,18,19 and the respective numbers of nonisomorphic ordered-shore outputs are 1,4,1,1,1. This gives eight in all; a final uncolored bipartite canonicalization also gives eight, so exchanging the two shores does not merge distinct cases. The final list contains complete adjacency masks for 20 physical vertices. Further necessary ambient-extension tests should not be mistaken for exclusion of these eight.


## Standard-library independent reproduction

```python
from itertools import combinations,permutations
from collections import Counter,defaultdict
V=range(10)
pc=int.bit_count
def canon(gg,colors=None,cert=False):
 n=len(gg); V=range(n)
 def go(P):
  while True:
   PP=[]
   for cl in P:
    B=defaultdict(list)
    for i in cl:B[tuple(pc(gg[i]&sum(1<<v for v in C))for C in P)].append(i)
    PP.extend(B[k]for k in sorted(B))
   if len(P)==len(PP):break
   P=PP
  if len(P)==n:
   order=[c[0]for c in P];return tuple(sum(1<<j for j,v in enumerate(order)if gg[i]>>v&1)for i in order)
  k=min((len(c),i)for i,c in enumerate(P) if len(c)>1)[1];c=P[k]
  return min(go(P[:k]+[[v],[x for x in c if x!=v]]+P[k+1:])for v in c)
 return go([list(V)]if colors is None else colors)
def cubics():
 gg=[0]*10;seen=[set()for i in range(11)];out=set()
 def go(i):
  if i==10:out.add(canon(gg));return
  slots=[j for j in range(i+1,10) if pc(gg[j])<3]
  for Ns in combinations(slots,3-pc(gg[i])):
   for j in Ns:gg[i]|=1<<j;gg[j]|=1<<i
   if i==0:good=Ns==(1,2,3)
   elif i in (1,2,3,4,5,6): 
    # Orbits under relabelings fixing every processed vertex pointwise: just the ordered col pattern of remaining incidence, not a full unlabeled cubic canonicalization.
    lab=tuple(gg[l]&((1<<(i+1))-1)for l in range(i+1))+tuple(sorted(gg[l]&((1<<(i+1))-1)for l in range(i+1,10)))
    good=lab not in seen[i];seen[i].add(lab)
   else:good=True
   if good:go(i+1)
   for j in Ns:gg[i]^=1<<j;gg[j]^=1<<i
 # last canonical only after fixing initial choices, use coarse D^3 rooted WL hash grouping? raw loops few.
 go(0);return sorted(out)
def cores(D):
 E=[(i,j) for i in V for j in V if i<j];inds={e:i for i,e in enumerate(E)};weights=[1+((D[i]>>j)&1) for i,j in E]
 lists=[];bits=[];bs=[];Inc=[[]for _ in E]
 for X in combinations(V,4):
  B=sum(1<<i for i in X);ss=[inds[x]for x in combinations(X,2)]
  if sum(weights[j]-1 for j in ss)!=3:continue
  k=len(bs);bs.append(B);bits.append(sum(1<<j for j in ss));lists.append(ss)
  for j in ss:Inc[j].append(k)
 onc=sum(1<<j for j in range(45)if weights[j]==1);tw=((1<<45)-1)^onc
 options=[sum(1<<j for j in v)for v in Inc]
 CM=[sum(1<<j for j,H in enumerate(bs)if 1<=pc(H&B)<=2) for B in bs]
 def gen(avail,single,double,sel):
  if not(single|double):yield tuple(sorted(bs[j]for j in sel));return
  rr=single|double;best=None;sc=1000
  while rr:
   y=rr&-rr;rr-=y;i=y.bit_length()-1;opts=avail&options[i];q=pc(opts)-(1 if y&double else 0)
   if q<=0:return
   if q<sc:best=opts;sc=q
  opts=best
  while opts:
   y=opts&-opts;opts-=y;avail^=y;k=y.bit_length()-1;touch=bits[k];old=single&touch
   if touch&~(single|double):continue
   aa=avail&CM[k]
   while old:
    v=old&-old;old-=v;aa&=~options[v.bit_length()-1]
   yield from gen(aa,(single&~touch)|(double&touch),double&~touch,sel+[k])
 yield from gen((1<<len(bs))-1,onc,tw,[])
def det(M):
 import fractions
 A=[list(map(fractions.Fraction,r))for r in M];d=1
 for j in range(len(A)):
  if not A[j][j]:
   kk=next((i for i in range(j+1,len(A))if A[i][j]),None)
   if kk is None:return 0
   A[kk],A[j]=A[j],A[kk];d*=-1
  t=A[j][j];d*=t
  for i in range(j+1,len(A)):
   w=A[i][j]/t
   for k in range(j+1,len(A)):A[i][k]-=w*A[j][k]
 return int(d)
def allcores():
 import math
 res=[]
 for i,D in enumerate(cubics()):
  dd=det([[1+3*(i==j)+((D[i]>>j)&1) for j in V]for i in V]);out=set(cores(D)) if math.isqrt(dd)**2==dd else set()
  can=set()
  for sol in out:
   gg=[(sum(1<<j for j,z in enumerate(sol)if z>>k&1)<<10)for k in V]+list(sol);c=canon(gg,[list(V),list(range(10,20))])
   can.add(c)
  res+=list(can);print('core',i,dd,len(out),len(can),flush=True)
 return res

if __name__=='__main__':
 cs=allcores(); assert len(cs)==8 and len(set(map(canon,cs)))==8
 print('PASS exactly eight minimum-square cores, even on interchanging signed shores')
 for c in sorted(cs):print(' '.join(map(str,c)))

```

## Replayed output

```text
core 0 27648 0 0
core 1 0 0 0
core 2 17600 0 0
core 3 23104 2 1
core 4 24576 0 0
core 5 24192 0 0
core 6 8064 0 0
core 7 18304 0 0
core 8 20480 0 0
core 9 14080 0 0
core 10 13376 0 0
core 11 16384 46 4
core 12 10816 2 1
core 13 12288 0 0
core 14 16896 0 0
core 15 10752 0 0
core 16 18432 0 0
core 17 10560 0 0
core 18 7744 2 1
core 19 0 2 1
core 20 0 0 0
PASS exactly eight minimum-square cores, even on interchanging signed shores
983040 376832 696320 792576 169984 94208 574464 275456 150528 76800 960 792 184 676 354 86 547 277 139 77
983040 442368 630784 792576 169984 94208 574464 273408 144384 84992 960 664 312 420 610 86 549 275 139 77
983040 442368 630784 792576 169984 94208 574464 275456 84992 142336 960 792 184 676 354 86 293 531 139 77
983040 704512 368640 792576 159744 88064 103424 166912 287744 535552 960 680 120 788 306 198 101 147 269 523
983040 704512 368640 792576 159744 92160 166912 103424 281600 537600 960 360 664 564 306 198 165 83 269 523
983040 704512 368640 792576 159744 92160 166912 103424 283648 535552 960 616 408 564 306 198 165 83 269 523
983040 704512 827392 348160 92160 169984 107520 144384 281600 531456 960 816 680 212 282 102 89 163 269 519
983040 835584 667648 592896 305152 283648 153600 173056 104448 91136 680 344 356 660 610 402 777 197 51 15
```

An independent simple bit-mask validation of every reported adjacency list confirms 20 vertices of degree four, symmetric adjacency, and 30 single/15 double codegrees on each shore. The enumeration and its eight representatives were reproduced in full.
