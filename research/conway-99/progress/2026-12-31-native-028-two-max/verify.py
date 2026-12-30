from itertools import permutations, combinations as C, product
from collections import Counter
from pathlib import Path
import json
G=[10430979146022720012,3068259398399931136]
PS=json.loads((Path(__file__).parent/'prices.json').read_bytes())
panels=[4095^s for s in (15,240,3840)]
A={0:31,**{(1<<i)|(1<<j):3 for i in range(4)for j in range(4,8)},
   **dict.fromkeys((85,90,165,170),3),**dict.fromkeys((53,83,92,106,154,166,169,197),1)}
assert sum(A.values())==99
def ed(g,i,j):
 i,j=sorted((i,j));return g>>(j*(j-1)//2+i)&1
def iso(g,m):
 ids=[i for i in range(12)if m>>i&1];s=set()
 for p in permutations(ids):
  if all(bool(ed(g,p[i],p[j]))==(i//4==j//4 and (j-i)%2==1)for i,j in C(range(8),2)):
   s.add(tuple(sorted((sum(1<<p[i]for i in range(8)if b>>i&1),v)for b,v in A.items())))
 assert len(s)==4;return sorted(s)
def proj(q,d):
 c=Counter()
 for m,n in q:c[m&d]+=n
 return tuple(sorted(c.items()))
def replay(g,Q,z):
 B=[b for b in range(4096)if all(b&m in dict(q) for m,q in zip(panels,Q))]
 E=[];y=[]
 for m,q in zip(panels,Q):
  for k,v in q:E.append([int(b&m==k)for b in B]);y.append(v)
 R=E+[[-a for a in row]for row in E];r=y+[-a for a in y]
 for t in C(range(12),3):
  t0=sum(1<<i for i in t);edge=any(ed(g,i,j)for i,j in C(t,2))
  v=[int(b&t0==t0)for b in B];R.append(v);r.append(1 if edge else 4)
  if not edge:R.append([-u for u in v]);r.append(-3)
 assert z and len({i for i,w in z})==len(z) and all(type(i)is int and type(w)is int and 0<=i<len(r) and w>0 for i,w in z)
 assert all(sum(R[i][k]*w for i,w in z)>=0 for k in range(len(B)))
 v=-sum(r[i]*w for i,w in z);assert v>0
 return len(B),len(z),v
pat={(i,i+1)for i in range(0,12,2)}
for i,j in C(range(3),2):
 for s,u in product(range(2),repeat=2):pat.add((4*i+2*s+u,4*j+2*(1-s)+u))
group=tuple(permutations(range(4)))
assert any(all(((i,j)in pat)==bool(ed(G[0],4*(i//4)+p[i//4][i%4],4*(j//4)+p[j//4][j%4])) for i,j in C(range(12),2))for p in product(group,repeat=3))
out=[]
for g,prices,nq in zip(G,PS,[2,64],strict=True):
 L=[iso(g,m)for m in panels]
 Q=[q for q in product(*L)if all(proj(q[i],panels[i]&panels[j])==proj(q[j],panels[i]&panels[j])for i,j in C(range(3),2))]
 assert len(Q)==len(prices)==nq
 s=[replay(g,q,z)for q,z in zip(Q,prices)];out+=s
 print(g,'cases',len(Q),'columns',sum(a for a,b,c in s),'terms',sum(b for a,b,c in s),'minimum deficit',min(c for a,b,c in s))
assert sum(b for a,b,c in out)==78
print('PASS: two charts excluded; at most two induced-matching receipts per raw native 028 axis.')
