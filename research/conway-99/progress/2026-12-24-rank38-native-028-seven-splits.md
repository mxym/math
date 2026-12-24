# Seven real splits for every signed-unit native 028

Zhang, Yongxian. Suppose the mod-seven rank is 38 and the raw 016 and 026 shells are absent. There are at most **seven** unordered decompositions of a fixed sign of a genuine signed-unit native norm-28 axis into two genuine 018s. Consequently one such axis supplies at most **21** real mixed boxes. This applies with 337 present or absent, and without assuming either native or nonnative mixed boxes absent.

The [two-shore Gram bound](https://github.com/mxym/math/commit/150c92077b5db48e651da848fe30e12aa650c247) already excludes eight whenever a shore contains a wedge. It remains to rule out eight when each of the 14-site shores consists of \(e\) disjoint edges and \(14-2e\) singletons, \(0\le e\le5\).

## Degree, energy and parity of the genuine columns

Use the [ownership words](https://github.com/mxym/math/commit/e0e74ea64ba9b02890d3a09455cf58e1a56cd83f). If there are eight splits, each of their balanced rows is a sign word on the 28 stations. Choose one endpoint from each matching edge; the word at the other endpoint is its negative simultaneously in every row. For a cross-shore pair of components take the unscaled dot product \(w\) of their two chosen length-eight station words. Write \(a,b\in\{1,2\}\) for the component sizes, \(M\) for their real binary boundary adjacency, \(\eta_1=(1),\eta_2=(1,-1)\) and \(s=\eta_a^TM\eta_b\). A size-one or size-two site has opposite-shore degree 4 or 5, respectively, at each vertex. The two endpoints of a matched edge have at most one common opposite-shore neighbor. Every internal pair of stations of the whole cell respects the exact common-neighbor cap \(2-A_{ij}\). Keep **empty cells**. If \(j,k\) are the parities of the numbers of minus signs in the chosen two station columns, then \(w=-8+2(j\mathbin{\mathrm{xor}}k),-4+2(j\mathbin{\mathrm{xor}}k),\ldots,8\) (upper endpoint included only when attained). Reversing an edge never changes its column parity.

Write \(P,Q\) for the unscaled eight-by-eight **row** Grams on the two shores. Then \(P_{ii}=Q_{ii}=14\), and the off-diagonals of \(G=P+Q\) belong to \(\{0,\pm4\}\) by disjoint private supports. Hence
\[
 C=\sum ab\,w^2=\operatorname{tr}(PQ)=\frac14\big(\operatorname{tr}(G^2)-\|P-Q\|_F^2\big)\le1792 .
\]
Let \(\sigma_i\) be the signed imbalance among the four private stations in split \(i\). The two ownership shore sums in that row are \(-\sigma_i,\sigma_i\) in a consistent orientation. Thus \(\sum (\sum\eta_a)(\sum\eta_b)w=-\sum_i\sigma_i^2\). Among opposite-shore stations, the 2-components cancel in any complete station sum, and the sum of the dots against all opposite singleton stations of a chosen column has magnitude at most \(\sum_i|\sigma_i|\); sum this bound over any of the four size/parity classes on either shore. All component pair counts are the actual products of their two class sizes. The parity of the total number of odd singleton columns on the two shores agrees, since each ownership row has exactly fourteen minus signs and both endpoints of a matching edge have the same column parity.

The support-energy identity of the ownership lemma gives
\[
 \sum_{\text{cells}} s w=(24-2e)8+4L,\qquad L=\sum_{i=1}^8\ell_i .
\]
Here \(\ell_i\) counts actual private edges. By the two exact zero-height moments and the native-14 test of the quoted lemma, \(L\ge18,20,23,25,28,30\) at \(e=0,\ldots,5\); the checker independently enumerates the private four-site candidates and leftover integer moments. Thus the six necessary lower bounds on this same sum are \(264,256,252,244,240,232\).

## The dense five-edge shore

At \(e=5\), every private four-site bipartite graph has at most four edges; all eight together lose at most two from the theoretical 32. Hence each has at least two edges, so \(\sigma_i\in\{0,\pm2\}\). Every \(\lvert\sigma_i\rvert=2\) costs at least one missing edge. Put \(b_*=|\{i:|\sigma_i|=2\}|\le2\). The odd singleton count on each shore is congruent to \(b_*\pmod2\), since the number of minus signs per shore in a row is \(7\pm\sigma_i/2\), and all matching edges each have one minus. For \(b_*>0\) sharpen the energy to \(C\le1792-8b_*(8-b_*)\). Indeed for a pair of rows of opposite private parity, \(P_{ij}\equiv0\bmod4\) by the parity of the number of disagreements on 14 sites. If \(G_{ij}=0\), the contribution to the first trace bound loses eight. If \(G_{ij}=\pm4\), then \(P_{ij}-Q_{ij}\equiv4\bmod8\) so the second trace term loses at least eight. The distinct cut pairs are disjoint charges.

If \(b_*=0\), each row on either shore has seven positives, one on each matching edge and two of four singleton stations. Independently represent a row up to sign by an edge-sign vector \(u\in\{\pm1\}^5,\ u_1=1\), and a signed choice \(t\) of one of three four-sign balanced Hadamard contrasts \((++--),(+-+-),(+--+)\). There are 96 possibilities. Half the row dot product is \(u_i\cdot u_j+2\langle t_i,t_j\rangle\), where \(t=\pm e_k\) records the signed contrast. If all pair products on this shore have magnitude two then no row repeats even projectively and the eight choices form a clique of the magnitude-one half-product graph. In every such clique, all nine **representative station columns** (the four singletons and five chosen edge endpoints) have the same parity. This is a complete 96-vertex elementary enumeration: by permuting the four singletons and independently exchanging ends of the five edges, followed by normalizing row signs, the first row may be fixed. Edge-end swaps do not change column parities; row sign changes complement all column parities together. The checker generates all 300 cliques through the fixed first row and tests the conclusion.

Therefore every nonconstant-parity shore has some row pair with dot magnitude at least six instead of two; products are \(2\bmod4\) in this balanced case. Using \(2C=\operatorname{tr}(G^2)-\operatorname{tr}(P^2)-\operatorname{tr}(Q^2)\), each such shore costs at least \(6^2-2^2=32\) from the ceiling 1792. This permits charging both shores even if their exceptional row pairs coincide.

## Short integer certificate and full supply

For \(e<5\) use the generic two-shore bounds above. At \(e=5\) also use the stated \(b_*\) energy, shore sum \(-4b_*\), and per-column absolute partial sum bound \(2b_*\). Enumerate counts of odd singleton and odd edge components on both shores, identifying shore interchange and simultaneous parity complementation (swapping the signs of one ownership row). There are \(36,98,154,182,174\) cases for \(e=0,\ldots,4\), and \(90,42,90\) in the three \(e=5\) cases. For each true cell count there is a nonnegative variable, with the exact size/parity totals, true degree totals and restrictions above. The five supplied sparse integer multipliers have nonnegative products on **all 378 columns**, with nonnegative prices for the upper-bound rows; for each of the 866 distinct inventories at least one multiplier evaluates strictly below zero. No optimizer, numeric tolerance or external data is needed to replay the script. Thus no eight actual decompositions exist.

Let \(J=C_{123}-99\), \(E=693\,\mathrm{atom770}\). The true unoriented native 028 inventories with zero, one and two doubles are \(C_{028}/2-6J+E,\ 6J-2E,\ E\). On the nonunit groups we retain the known 28/36 box caps. The complete native supply satisfies
\[
 T_0\le \tfrac{21}{2}C_{028}+42J+E.
\]
This improves the existing uniform-eight-decomposition price by seven times the number of true unit native axes. It is not a full exclusion of rank 38.


## Exact standard-library certificate

```python
from itertools import combinations,product
from collections import Counter
from fractions import Fraction as F
from itertools import combinations_with_replacement
from collections import Counter
n=8
qbits=list(product(range(1,3),range(2)))
def prepare():
 cols=[];eq={};up={}
 for (a,j),(b,k) in product(qbits,repeat=2):
  eq['c',a,j,b,k]=0
  for side,w,cl in [(0,a,j),(1,b,k)]:
   eq['d',side,w,cl]=0
   if w==2:up['p',side,cl]=0
  for z in range(1<<(a*b)):
   M=[[z>>(i*b+j)&1 for j in range(b)]for i in range(a)]
   G=[[0]*(a+b)for i in range(a+b)]
   for i in range(a-1):G[i][i+1]=G[i+1][i]=1
   for i in range(b-1):G[a+i][a+i+1]=G[a+i+1][a+i]=1
   for i in range(a):
    for t in range(b):G[i][a+t]=G[a+t][i]=M[i][t]
   if any(sum(x*y for x,y in zip(G[i],G[t]))>2-G[i][t]for i,t in combinations(range(a+b),2)):continue
   si=sum((-1)**(i+t)*M[i][t]for i in range(a)for t in range(b))
   for w in range(-8+2*(j^k),9,4):
    d={('c',a,j,b,k):1,'cost':a*b*w*w,'sum':(a%2)*(b%2)*w,'obj':si*w,'w':w}
    for side,K,cl in [(0,M,j),(1,list(zip(*M)),k)]:
     d['d',side,len(K),cl]=sum(map(sum,K))
     if len(K)==2:d['p',side,cl]=sum(p*q for p,q in zip(*K))
    cols.append(d)
 for side,(a,j) in product(range(2),qbits):
  for sign in [-1,1]:
   kk=('bal',side,a,j,sign);up[kk]=0
   for d in cols:
    cc=next(k for k in d if isinstance(k,tuple)and k[0]=='c');u,lc,v,rc=cc[1:]
    if (side==0 and (u,lc)==(a,j) and v==1) or (side==1 and (v,rc)==(a,j) and u==1):
     d[kk]=sign*d['w']
 up['cost']=1792;up['sum']=0
 up['negobj']=0
 for d in cols:d['negobj']=-d['obj']
 return cols,eq,up
cols,eq,up=prepare()
NE=len(eq);keys=list(eq)+list(up)
A=[[d.get(k,0) for k in keys] for d in cols]
def cases(e,h):
 N=14-2*e; arr=list(product(range(N+1),range(e+1)));mu=[]
 for z in combinations_with_replacement(arr,2):
  z2=tuple(sorted((N-a,e-b)for a,b in z))
  if z2<z:continue
  if (z[0][0]-z[1][0])%2 or (h is not None and any((v[0]-h)%2 for v in z)):continue # product of all 28 word parities positive since 14 minuses for each of eight rows
  ct=[{(1,0):N-a,(1,1):a,(2,0):e-b,(2,1):b} for a,b in z]
  for (a,j),(b,k) in product(qbits,repeat=2):
   eq['c',a,j,b,k]=ct[0][a,j]*ct[1][b,k]
   for side,w,cl in [(0,a,j),(1,b,k)]:
    eq['d',side,w,cl]=ct[side][w,cl]*w*(4+(w==2))
    if w==2:up['p',side,cl]=ct[side][w,cl]
  up['cost']=1792 if h is None else 1792-8*h*(8-h) if h else 1792-32*sum(v not in ((0,0),(4,5))for v in z);up['sum']=0 if h is None else -4*h
  for side,(a,j) in product(range(2),qbits):
   for sign in [-1,1]:up['bal',side,a,j,sign]=ct[side][a,j]*(32 if h is None else 2*h)
  up['negobj']=-[264,256,252,244,240,232][e]
  yield [*eq.values(),*up.values()]
def exact(r,b):return sum(i*j for i,j in zip(r,b))
def verify_price(r):
 assert len(r)==len(keys) and min(r[NE:])>=0 and all(exact(r,row)>=0 for row in A)

from itertools import product
from collections import Counter
X=[(s,k,sg)for p in product((-1,1),repeat=4)for s in [(1,)+p]for k in range(3)for sg in(-1,1)]
def dot(x,y):
 E,k,s=x;F,l,t=y
 return sum(a*b for a,b in zip(E,F))+2*s*t*(k==l)
N=[sum(1<<j for j,y in enumerate(X)if abs(dot(x,y))==1)for x in X]

H=[[1,1,-1,-1],[1,-1,1,-1],[1,-1,-1,1]]
mask=[sum(1<<i for i,u in enumerate([v*sg for v in H[k]]+list(s))if u<0)for s,k,sg in X]
HC=Counter();examples={}
def rec(k,P,m):
 if k==8:
  z=(int(m&15).bit_count(),(m>>4).bit_count());z=min(z,(4-z[0],5-z[1]));HC[z]+=1;return
 while P.bit_count()>=8-k:
  b=P&-P;i=b.bit_length()-1;P^=b;rec(k+1,P&N[i],m^mask[i])
rec(1,N[0],mask[0]);assert HC=={(0,0):300};print('PASS 300 rooted four-by-five half-shore cliques')

def private(e):
 out=set()
 for own in range(1,16):
  P=[i for i in range(4) if own>>i&1];N=[i for i in range(4)if i not in P]
  ep=[(i,j)for i in P for j in N]
  for m in range(1<<len(ep)):
   edges=[x for j,x in enumerate(ep)if m>>j&1]
   l=len(edges);sig=len(P)-len(N)
   if min(70+14*(e-l)+7*s*sig for s in(-1,1))==14:continue
   ks=[4-sum(i in edge for edge in edges)for i in range(4)]
   out.add((sum(ks),sum(k*(k-1)//2 for k in ks)))
 return out
def add(S,k,lim):
 out={(0,0)}
 for _ in range(k):out={(a+x,b+y)for a,b in out for x,y in S if a+x<=lim and b+y<=98}
 return out


for e,m in enumerate([18,20,23,25,28,30]):
 T=private(e);P=add(T,8,140-4*e);Z=add([(k,k*(k-1)//2) for k in range(6)],39,140-4*e-8*min(k for k,l in T))
 assert (128-max(a for a,b in P if (140-4*e-a,98-9*e-b) in Z))//2==m
sparse=[[[1,32],[3,4],[4,32],[6,32],[7,-8],[8,32],[9,36],[12,-8],[14,32],[16,-8],[18,-16],[19,24],[22,-16],[44,1],[45,4],[46,16]],[[2,16],[3,4],[4,8],[6,16],[7,8],[8,8],[9,4],[10,8],[12,-8],[15,16],[16,-8],[18,-16],[19,-8],[20,8],[22,-16],[44,1],[45,4],[46,12]],[[1,32],[3,4],[7,-8],[9,4],[10,32],[12,-8],[15,32],[16,-8],[18,-16],[19,-8],[20,32],[22,-16],[44,1],[45,4],[46,16]],[[3,4],[4,16],[7,-8],[8,16],[9,4],[10,16],[12,-8],[16,-8],[18,-16],[19,-8],[20,16],[22,-16],[44,1],[45,4],[46,8]],[[3,-4],[4,16],[7,-8],[8,16],[9,4],[10,16],[12,-8],[16,-8],[18,-16],[19,-8],[20,16],[22,-16],[37,4],[44,1],[46,8]]]
prices=[]
for v in sparse:
 r=[0]*len(keys)
 for i,x in v:r[i]=x
 verify_price(r);prices.append(r)
counts=[]
for e,h in [(e,None)for e in range(5)]+[(5,h)for h in(0,1,2)]:
 rows=list(cases(e,h));assert all(any(exact(r,b)<0 for r in prices)for b in rows)
 counts.append(len(rows))
assert counts==[36,98,154,182,174,90,42,90]
print('PASS all 5 integer prices on',len(A),'columns;',sum(counts),'physical parity inventories', counts)

```
