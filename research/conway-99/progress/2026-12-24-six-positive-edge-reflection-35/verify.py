"""Exact 23 physical station budgets for 3I two-flag hosts on a six-point I."""
from itertools import combinations,permutations
from collections import Counter
I=range(6);pairs=list(combinations(I,2));TR=list(combinations(I,3))
def iogrids(a=0):
 J={tuple([0,1])} if a else set()
 if a==0:gen=(((0,1,2),t) for t in [(3,4,5),(0,3,4)])
 if a:raise Exception()
 for ends in gen:
  deg=[4-sum(p in E for E in ends) for p in I]
  caps=[2-sum(i in E and j in E for E in ends) for i,j in pairs]
  sym=[P for P in permutations(I) if set(tuple(sorted(P[i] for i in E)) for E in ends)==set(ends)]
  sm=[[pairs.index(tuple(sorted((ps[i],ps[j])))) for i,j in pairs] for ps in sym];seen=set()
  def rec(k,vec):
   if k==15:
    if not any(deg):
     ss=tuple(vec)
     if ss in seen:return
     seen.update(tuple(ss[i] for i in row) for row in sm)
     cols=list(ends)+sum(([e]*(n-c) for e,n,c in zip(pairs,caps,vec)),[])
     yield ends,J,cols,[(0,1)],ss
    return
   i,j=pairs[k]
   for x in range(min(deg[i],deg[j],caps[k])+1):
    deg[i]-=x;deg[j]-=x
    if all(deg[t]<=sum(caps[u] for u in range(k+1,15) if t in pairs[u]) for t in I if deg[t]):yield from rec(k+1,vec+[x])
    deg[i]+=x;deg[j]+=x
  yield from rec(0,[])
def onegrids():
 ji={(0,1)}; st=[p for p in permutations(I) if set(p[:2])=={0,1}]
 def canon(cols,jo):
  C=tuple(tuple(sorted(c)) for c in cols)
  if len(cols)==3: return (C[0],)+tuple(sorted(C[1:]))
  return tuple(sorted([tuple(sorted(C[:2])),tuple(sorted(C[2:]))]))
 pats=[((TR[i],TR[j],TR[k],TR[h]),[(0,1),(2,3)]) for i,j in combinations(range(20),2) for k,h in combinations(range(20),2) if len({i,j,k,h})==4 and (i,j)<(k,h)]
 pats+= [((c,TR[i],TR[j]),[(0,1),(0,2)]) for c in combinations(I,4) for i,j in combinations(range(20),2)]
 u=set()
 for big,edges in pats:
  z=canon(big,edges)
  if z in u:continue
  im=[canon([tuple(p[i] for i in col) for col in big],edges) for p in st]
  u.update(im);sym=[p for p,y in zip(st,im) if y==z];sm=[[pairs.index(tuple(sorted((ps[i],ps[j])))) for i,j in pairs] for ps in sym]
  # necessary local common-neighbor bounds for big O pairs, counting only I and big O.
  adj={tuple(sorted(e)) for e in edges}
  if any(len(set(big[i])&set(big[j]))+sum(tuple(sorted((i,k))) in adj and tuple(sorted((j,k))) in adj for k in range(len(big)))>2-((i,j) in adj) for i,j in combinations(range(len(big)),2)):continue
  deg=[4-2*(p<2)-sum(sum(i in e for e in edges) for i,col in enumerate(big) if p in col) for p in I]
  caps=[2-int((i,j)==(0,1))-sum(i in E and j in E for E in big) for i,j in pairs]
  if min(caps+deg)<0:continue
  seen=set()
  def rec(k,vec):
   if k==15:
    if not any(deg):
     ss=tuple(vec)
     if ss in seen:return
     seen.update(tuple(ss[i] for i in row) for row in sm)
     cols=list(big)+sum(([e]*(n-c) for e,n,c in zip(pairs,caps,vec)),[])
     assert len(cols)==17
     yield big,ji,cols,edges,ss
    return
   i,j=pairs[k]
   for x in range(min(deg[i],deg[j],caps[k])+1):
    deg[i]-=x;deg[j]-=x
    if all(deg[t]<=sum(caps[u] for u in range(k+1,15) if t in pairs[u]) for t in I if deg[t]):yield from rec(k+1,vec+[x])
    deg[i]+=x;deg[j]+=x
  yield from rec(0,[])

def extcols(v):
 _,ji,C,jo,_=v
 E=list(ji)+[(i,j+6) for j,c in enumerate(C) for i in c]+[(i+6,j+6) for i,j in jo]
 A=[0]*23
 for i,j in E:A[i]|=1<<j;A[j]|=1<<i
 q=lambda i,j: 2-((A[i]>>j)&1)-(A[i]&A[j]).bit_count()
 if any(q(i,j)<0 for i in range(23) for j in range(i)):return None
 mask=(1<<23)-1;win=mask^63
 possible=[sum(1<<j for j in range(23) if j!=i and q(i,j)>0) for i in range(23)]
 cols=[]
 def grow(m,can,left,hit,twice):
  if not left:
   cols.append(m);return
  while can and can.bit_count()>=left:
   b=can&-can;can-=b;j=b.bit_length()-1
   # adding j cannot be a third known common neighbor, nor a second for any adjacent-to-exterior seat
   if A[j]&twice or b&twice or (A[j]&m&hit):continue
   twice2=twice|(hit&A[j]);grow(m|b,can&possible[j]&~twice2,left-1,hit|A[j],twice2)
 for s in range(64):
  can=win;hit=twice=0;good=True
  for i in range(6):
   if not(s>>i&1):continue
   if s & ~(possible[i]|1<<i) or (A[i]&twice):good=False;break
   can&=possible[i];twice|=hit&A[i];hit|=A[i]
  if good and not(s&twice):grow(s,can&~twice,s.bit_count()+2,hit,twice)
 return A,E,cols

PRICES={12:[[[4,6],[5,6],[30,3],[36,-6],[37,-6],[38,3],[39,3],[40,3],[41,-3],[42,-3],[43,-3],[44,-3],[45,3],[51,3],[54,3],[55,3],[56,3],[57,-3],[58,-3],[62,-6],[63,-6],[64,-3],[65,-3],[66,3],[74,2],[75,2],[76,2],[77,-4],[78,-4],[79,2],[80,2],[81,2],[82,-4],[83,-4],[84,-4],[85,-4],[86,2],[96,-6],[97,-6],[101,-6],[102,-6],[103,-6],[104,-6],[114,-6],[115,-6],[119,-6],[120,-6],[121,-6],[122,-6],[236,6],[237,6],[238,6],[239,6],[244,6],[245,6],[246,6],[247,6],[268,6],[269,6],[271,6],[272,6]],-12],14:[[[3,2],[4,2],[5,2],[30,1],[36,-2],[37,-2],[38,1],[39,1],[40,1],[41,-1],[42,-1],[43,1],[44,-1],[45,-1],[51,1],[54,1],[55,1],[56,1],[57,-1],[58,-1],[62,-2],[63,-2],[64,1],[65,-1],[66,-1],[77,-2],[78,-2],[82,-2],[83,-2],[85,-2],[86,-2],[96,-2],[97,-2],[101,-2],[102,-2],[104,-2],[105,-2],[114,-2],[115,-2],[119,-2],[120,-2],[122,-2],[123,-2],[236,2],[237,2],[239,2],[240,2],[244,2],[245,2],[247,2],[248,2],[269,2],[270,2],[272,2],[273,2],[276,2]],-2],61:[[[4,6],[5,6],[36,-6],[37,-6],[38,3],[39,3],[40,-3],[41,-3],[42,-3],[43,-3],[44,3],[45,3],[55,3],[56,3],[57,-3],[58,-3],[61,-6],[62,-6],[63,-3],[64,-3],[65,3],[66,3],[74,2],[75,2],[76,2],[77,-4],[78,-4],[79,2],[80,2],[81,-4],[82,-4],[83,-4],[84,-4],[85,2],[86,2],[96,-6],[97,-6],[100,-6],[101,-6],[102,-6],[103,-6],[114,-6],[115,-6],[118,-6],[119,-6],[120,-6],[121,-6],[235,6],[236,6],[237,6],[238,6],[243,6],[244,6],[245,6],[246,6],[263,6],[264,6],[267,6],[268,6]],-12],63:[[[3,2],[4,2],[5,2],[36,-2],[37,-2],[38,1],[39,1],[40,-1],[41,-1],[42,1],[43,-1],[44,1],[45,-1],[55,1],[56,1],[57,-1],[58,-1],[61,-2],[62,-2],[63,1],[64,-1],[65,1],[66,-1],[77,-2],[78,-2],[81,-2],[82,-2],[84,-2],[86,-2],[96,-2],[97,-2],[100,-2],[101,-2],[103,-2],[105,-2],[114,-2],[115,-2],[118,-2],[119,-2],[121,-2],[123,-2],[235,2],[236,2],[238,2],[240,2],[243,2],[244,2],[246,2],[248,2],[264,2],[266,2],[268,2],[270,2],[275,2]],-2],157:[[[2,1],[29,-1],[31,-1],[46,-1],[48,-1],[50,-2],[51,-1],[52,-2],[53,-1],[155,1],[156,1],[184,1],[185,1]],-2]}
def run():
 c=Counter()
 for t,v in enumerate(onegrids()):
  r=extcols(v)
  if r is None:c['fixed-pair violation']+=1;continue
  A,E,C=r;qq=list(combinations(range(23),2))
  b=[76]+[14-a.bit_count() for a in A]+[2-(A[i]>>j&1)-(A[i]&A[j]).bit_count() for i,j in qq]
  u=[0]*23
  for m in C:
   for i in range(23):
    if m>>i&1:u[i]|=m
  if any(b[24+k]>0 and not(u[i]>>j&1) for k,(i,j) in enumerate(qq)):
   c['no column']+=1;continue
  if t in PRICES:
   ks,want=PRICES[t];ks=dict(ks)
   assert sum(val*b[j] for j,val in ks.items())==want and want<0
   def feature(j,m):
    if j==0:return 1
    if j<=23:return m>>(j-1)&1
    h,k=qq[j-24];return (m>>h)&(m>>k)&1
   sm=[sum(w*feature(j,m) for j,w in ks.items()) for m in C]
   assert min(sm)>=0;c['strict price']+=1
   print(t,len(C),len(ks),min(sm),want,flush=True);continue
  c['not excluded']+=1
 print(dict(c));assert c=={'fixed-pair violation':12,'no column':18,'strict price':5,'not excluded':149}
if __name__=='__main__':run()