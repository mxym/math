"""Six coherently oriented ordinary Fanos of heavy graph C6 with a common positive root: exact finite blind-star obstructions. Standard library verifier; all separators are exact integers."""
from itertools import combinations,permutations
from functools import lru_cache
from collections import Counter
import sys, json, zlib, base64
I=range(6)
e={(0,4),(0,5),(1,3),(1,5),(2,3),(2,4)}
pair=list(combinations(I,2)); target=[1+int(x in e)for x in pair]
def h(i,j):return tuple(sorted((i,j)))in e
bits=lambda a:tuple(i for i in I if a>>i&1)
perms=[q for q in permutations(I)if all(h(q[i],q[j])for i,j in e)]
assert len(perms)==12
permasks=[tuple(sum(1<<q[i]for i in bits(a))for a in range(64))for q in perms]
hm=[sum(1<<j for j in I if h(i,j))for i in I]
ZM=[v for v in range(64)if all(not(v&hm[i])for i in bits(v))]
@lru_cache(None)
def allB():
 W=[m for m in range(1,64)if m.bit_count()>=2
    and all(any(h(i,j)for i,j in combinations(T,2))for T in combinations(bits(m),3))
    and all(h(i,j) or (hm[i]&hm[j])&~m==0 for i,j in combinations(bits(m),2))]
 inc={m:tuple(t for t,(i,j)in enumerate(pair)if (m>>i)&(m>>j)&1)for m in W};seen=set();out=set()
 def gen(R,d,v):
  if v in seen:return
  seen.add(v)
  if not any(R):
   B=list(v)+[1<<i for i in I for _ in range(4-d[i])]
   if len(B)<=14:
    B+=[0]*(14-len(B));out.add(min(tuple(sorted(p[x]for x in B))for p in permasks))
   return
  j=next(i for i,q in enumerate(R)if q)
  for m in W:
   ix=inc[m]
   if j in ix and all(R[t]for t in ix)and all(d[i]<4 for i in bits(m)):
    gen(tuple(R[t]-int(t in ix)for t in range(15)),tuple(d[i]+(m>>i&1)for i in I),tuple(sorted((*v,m))))
 gen(tuple(target),tuple([0]*6),());return sorted(out)
def allmates(B):
 def gen(L):
  if not L:yield ();return
  a,*tail=L;seen=set()
  for i,b in enumerate(tail):
   if a&b or b in seen:continue
   seen.add(b)
   for T in gen(tail[:i]+tail[i+1:]):
    yield tuple(sorted(((a,b),)+T))
 return sorted(set(gen(list(B))))
def unpack(m):
 B=[];mate=[]
 for a,b in m:
  k=len(B);B.extend((a,b));mate.extend((k+1,k))
 return B,mate
def build(m):
 B,mt=unpack(m);cols=[];rhs=[0]*243
 for t in range(14):
  for i in I:
   rhs[i*14+t]=3 if not(B[t]>>i&1)else 0
   rhs[84+i*14+t]=0 if (B[t]|B[mt[t]])>>i&1 else 1
 for k,(i,j)in enumerate(pair):
  l=int((i,j)not in e);rhs[168+5*k:173+5*k]=[2*l,l,l,l,l]
 for a,b in combinations(range(14),2):
  if mt[a]==b:continue
  p=B[a]&B[b];N=(0,)if p else(0,)+tuple(1<<i for i in I if not((B[a]|B[b]|B[mt[a]]|B[mt[b]])>>i&1));K=[]
  for n in N:
   bad=B[a]|B[b]|p|n
   for i in bits(p|n):bad|=hm[i]
   for z in ZM:
    if z&bad or not(1<=z.bit_count()+p.bit_count()+n.bit_count()<=2)or(n and not z):continue
    c=[i*14+t for i in bits(z)for t in (a,b)]+[84+i*14+t for i in bits(n)for t in (a,b)]
    for k,(i,j)in enumerate(pair):
     for s,(u,v)in enumerate(((z,z),(z,p),(z,n),(p,z),(n,z))):
      if (u>>i)&(v>>j)&1:c.append(168+5*k+s)
    K.append(c)
  cols.append(K)
 assert len(cols)==84;return rhs,cols
def check(rhs,cols,y):
 return sum(a*b for a,b in zip(rhs,y))-sum(max(sum(y[i]for i in c)for c in K)for K in cols)

certs=["eNqtlAtugzAQRC9EJe96/eEsKPe/RhvPc/qjBKIqERNiM7uMn3bb0mIfnzdb/H559Xtbtm2zWO4/rEiqpEn6EGezB1pRltchOUlM4pKirXmVBlZFdYrqFBkVGVUZVdfW2lAsmpab6jTVaVmil2k02BOKVddy17t29dDVw6oeVvVgKaGGqo7Z1IwS38xvBuhTSZKsjLAs8A/8A9/AN+axTMWf4IzkjOiMVIxYrLG/zQOlbmd9xXfVuqdYfGiVOvfOPafrHK/ngvJ8lr+P97mDRT/6VyyMK0egAzFwMD9PVNsnigDJj/hCXQa0TfioVsp5ovp1ono/A9Z/AZXTObDOAlXxJQ4jiK9AOUANXcsvoAygbA8o+naO1XN8B4r3OAJKT9QjoPanG5RNpK9MNyCMF1hU8eiHLO4Oxs+JOCSuDMbHRLyAMcSmQ37jCb9/cDs5zf6E1/qE15+c2klOLw6+B6e2z+n3wXe7vQNmmcUO","eNqljksKwEAIQy+kkLSrOUvw/teYWhzm02WJyEOjRILBnIZXTFzlC5TTOf3Yt2Pg1f7UJ5Afn89416NxHSaJuI2RSLCotYSIDkb4MBM=","eNqVkd0NgDAIhBfqAxSJ7kK6/xraX0pRo/kSQ/HuoKkIhAoW+ika6CJ3qbDdAkOlykz305Lp03l8efLTdeLWqWo2xEnDbTuf855gM2DckR83IedaM3U3ne4n6JxvVD09wD+pnjs3Od2879u8f5tAeXsaN/uKfW9DCiKCkQKmXCJgq469tyL3CrUqf1M6AaYRmBs=","eNrdVUkShCAM/JAHNWCYt1D+/xvjBlmIyIyerC6LkM10CBpj3w0m+s6yjAdIhlM4Ba+wa8h/zQnZCocHRQLbuc3bC429pih6m/biUnu1UPSE20oWZU387S1satWByg+s5pIrXMIZkNq1YtcAMDRwEUHTwCWrz5MBv8WsHUAGvZP7M3hDU4+cbsItOWB5woI94z4puO3Tmqy7js4Xs518kVmCWpH5UCSybJSF2+VUYq5UVmfXGx7pE3WLcp/zlGuKou78woZytTEpzyew87Fq1hKvhJ8o6YkR2dtYBZPXs2ck+Ts1c7UOJC5TNb41S/37LqHvddsdchdz13LWdR7TS+BOOoN/3jFr1uUXq7xRb+3tbcxdjPGz/EbnVfr4JOAhDEOfpHFIEkC2+qzL0rhZ5/kL5lgExg=="]
for k,B in enumerate(allB()):
 ms=allmates(B);K,pr=json.loads(zlib.decompress(base64.b64decode(certs[k])))
 assert len(ms)==len(K)==[25,87,361,1291][k]
 Y=[[dict(p).get(i,0)for i in range(243)]for p in pr];nn=0;mi=None
 for m,ix in zip(ms,K):
  b,c=build(m)
  if ix==-1:
   assert any(not x for x in c);nn+=1
  else:
   assert 0<=ix<len(Y)and all(c)
   r=check(b,c,Y[ix]);assert r>0;mi=r if mi is None else min(mi,r)
 print("tip type",k,"mate types",len(ms),"empty site",nn,"strict price",len(ms)-nn,"different prices",len(pr),"min gap",mi)
assert len(allB())==4
print("PASS no common signed site for the six coherent roots around a heavy C6 in rank38 without true018/026/125")
