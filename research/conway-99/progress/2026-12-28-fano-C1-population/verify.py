"""Simultaneous true 016, Fano endpoint and 230 populations. Zhang, Yongxian."""
import json,sys
from pathlib import Path
from itertools import combinations,permutations,product
from collections import Counter
rows=(53,77,83,106,154,166,169,212)
G=[r<<8 for r in rows]+[sum((r>>i&1)<<j for j,r in enumerate(rows)) for i in range(8)]
A=[]
for p in permutations(range(8)):
 c=[sum((q>>i&1)<<p[i] for i in range(8)) for q in G[8:]]
 if set(c)==set(G[8:]):A.append(p)
assert len(A)==8
def code(w,p):return sum((w>>t&1)<<i for i,t in enumerate(p))
words=[]
for k in range(3):
 for L,R in product(combinations(range(8),k),combinations(range(8,16),k)):
  v=L+R;b=sum(1<<t for t in v)
  if any((b&g).bit_count()>2-(b>>i&1) for i,g in enumerate(G)):continue
  if any((G[i]&G[j]).bit_count()>1-(G[i]>>j&1) for i,j in combinations(v,2)):continue
  words.append(b)
assert len(words)==113
def options(n,z):
 if any(z[t] and t.bit_count()>2 for t in range(16)):return
 for P in permutations(range(8),4):
  if min(tuple(a[t] for t in P) for a in A)!=P:continue
  y=Counter(code(v,P) for v in G[8:]);x=[v-y[q] for q,v in enumerate(n)]
  if min(x)<0 or any(x[q] for q in range(16) if q.bit_count()>2):continue
  assert all(sum((q>>i&1)*v for q,v in enumerate(x))==4 for i in range(4))
  yield P
def model(n,z,P):
 C=255-sum(1<<i for i in P);y=Counter(code(v,P) for v in G[8:]);x=[v-y[q] for q,v in enumerate(n)]
 cs=[(s,w) for s in (0,1) for w in words if (not s or w&C==0) and (x if s else z)[code(w,P)]>0]
 for q in range(16):
  for k,b in enumerate((z[q]-4*(q==0),x[q])):yield [int(s==k and code(w,P)==q) for s,w in cs],b
 for i in range(16):
  yield [w>>i&1 for s,w in cs],14-G[i].bit_count()
  yield [s*(w>>i&1) for s,w in cs],4*(not(C>>i&1))-(G[i]&C).bit_count()
  for j in range(i):yield [(w>>i)&(w>>j)&1 for s,w in cs],2-(G[i]>>j&1)-(G[i]&G[j]).bit_count()
def main():
 t=json.loads(Path(sys.argv[1]).read_text())['0'];assert len(t)==148
 prices=json.loads(Path(__file__).with_name('prices.json').read_text());keep=[];test=0;deltas=[]
 for i,(n,z,r) in enumerate(t):
  ps=list(options(n,z))
  if not ps:continue
  if str(i) not in prices:keep.append(i);continue
  pc=prices.pop(str(i))
  for p in ps:
   mult=dict(pc.pop(','.join(map(str,p))));rows=list(model(n,z,p));cols=[0]*len(rows[0][0]);b=0
   for k,(a,rhs) in enumerate(rows):
    v=mult.pop(k,0);b+=v*rhs
    if v:cols=[x+v*y for x,y in zip(cols,a)]
   assert not mult and min(cols)>=0 and b<0;test+=1;deltas.append(-b)
  assert not pc
 assert not prices and test==28 and keep==[109,110,114,115,116,119,120,133,134,139,140,141,145,146,147]
 for i in keep:
  n,z,rs=t[i];assert n[0]>=2 and n[15]==0 and sum(v for q,v in enumerate(n) if q.bit_count()==3)>=1 and not any(u[2]==2 for u in rs)
 print('PASS 148 populations -> 17 simple -> 15; 28 integer prices, least strict gap',min(deltas))
if __name__=='__main__':main()
