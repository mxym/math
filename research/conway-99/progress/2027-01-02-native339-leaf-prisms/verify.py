"""Check the two path-middle sites and the leaf-prism root cap on every true candidate."""
from pathlib import Path
from itertools import combinations
from hashlib import sha256
import base64,gzip,json,sys
p=Path(sys.argv[1])if len(sys.argv)>1 else Path(__file__).resolve().parent.parent/'2027-01-02-native339-seven-frames'
sys.path.insert(0,str(p))
from model import ext,narrow
from orbit import gfor
s=gzip.decompress(base64.b64decode(''.join(t.read_text().strip()for t in sorted(p.glob('certificate-*.b64')))))
assert sha256(s).hexdigest()=='2ccfeae08724146303f7eb1cdcfdf14579df28ddd0d26988fb26b2cbc32ea4c9'
boards=sorted((L,v[1])for L,k,v in json.loads(s) if k=='role' and sum(h.bit_count()==1 for h in L)==2)
assert len(boards)==7
def bits(m):return [j for j in range(m.bit_length()) if m>>j&1]
T=[1<<i|3<<(6+2*i)for i in range(6)]
hist=[];double=[];blocked=[]
for L,arc in boards:
 g=gfor(L);e,D,Y,C=ext(g);assert narrow(g,e,D,Y,C)
 for stage in arc:
  for raw,o in stage.items():
   h=int(raw);rem={m for m,c in o};assert rem<=set(D[h]);D[h]=[w for w in D[h]if w not in rem]
 def cross(i,j):return sum((T[j]&g[x]).bit_count()for x in bits(T[i]))
 partial=[(i,(i+1)%6)for i in range(6)if cross(i,(i+1)%6)==2]
 P=sorted(i for a in partial for i in a);assert len(set(P))==4
 full=[(i,j)for i,j in combinations(P,2)if i%2!=j%2 and cross(i,j)==3];assert len(full)==1
 a,b=full[0];middle=set(P)-{a,b};prism=T[a]|T[b]
 rung=[(x,y)for x in bits(T[a])for y in bits(T[b])if g[x]>>y&1]
 assert len(rung)==3 and (a,b)in rung and all(not(g[x]&g[y])for x,y in rung)
 # A grid mark would have to avoid each old exterior site already seeing the prism.
 outside_single=sum(1<<j for j,m in enumerate(g)if not(prism>>j&1) and m&prism)
 opts=[m for ds in D.values()for m in ds]
 choices=[[m for m in opts if m&prism==(1<<x|1<<y)]for x,y in rung]
 totals=[len(q)for q in choices];from math import prod
 hist.append(prod(totals));rc=[m for m in D[1<<a|1<<b]if m&prism==(1<<a|1<<b)]
 blocked.append((len(rc),sum(not(m&outside_single) for m in rc)))
 assert not any(not(m&outside_single) for m in rc)
 qq=[]
 for i in P:
  Z=[3*((T[i]>>j)&1)-(g[j]&T[i]).bit_count()-(-1)**i*(v[0]-v[1])for j,v in enumerate(Y)]
  pos=bits(sum(1<<j for j,t in enumerate(Z)if t==1))
  assert len(pos)==2 and min(Z)>=-1 and sum(j<6 for j in pos)==1
  mask=sum(1<<j for j in pos);root=next(j for j in pos if j<6)
  # Do not assume the double's root class. Inspect every allowed outside mask.
  n=sum(1 for h,dm in D.items()for m in dm if -(m&T[i]).bit_count()-(-1)**i*(C(h)[0]-C(h)[1])==-2 and m&mask==mask)
  assert n==sum(1 for m in D[1<<root] if m&T[i] and m&mask==mask)
  qq.append(n)
  if i in middle:assert n==0
 double.append(qq)
assert hist==[32,16,15,36,14,14,24] and blocked==[(2,0)]+[(1,0)]*6
assert double==[[0,2,2,0],[0,2,2,0],[0,0,1,0],[0,1,1,0],[0,1,0,0],[0,1,1,0],[0,1,1,0]]
print('Leaf cap triples',hist,'sum',sum(hist),'; root-rung possible/grid-unblocked',blocked)
print('Possible negative-double masks in four high positions',double)

