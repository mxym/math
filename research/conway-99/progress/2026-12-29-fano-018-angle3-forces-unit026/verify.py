"""Standalone signed integer verifier and normalized board generator."""
import itertools as it,json,sys,base64,zlib
from pathlib import Path
from functools import lru_cache
E=list(it.combinations(range(5),2))
edges=[e for e in E for _ in range(1 if e==(0,1) or e[0]>=2 else 2)]
A=[2,1,0,0,0]+[sum(1<<i for i in e) for e in edges]
for j,e in enumerate(edges,5):
 for i in e:A[i]|=1<<j
pc=int.bit_count
P=list(it.combinations(range(21),2));Y=[1]*5+[-1]*16
def nbr(v,i):return sum(v[k] for k in range(21) if A[i]>>k&1)
def support(v):return sum(1<<i for i,x in enumerate(v) if x)
def fields(x):
 seen=set();perms=[p+q for p in it.permutations(range(2)) for q in it.permutations(range(2,5)) if (p+q)[x]==x]
 ax=[int(i==x)*3-(A[x]>>i&1)-Y[i] for i in range(21)]
 for m in range(32):
  if (m>>x)&1 or m&A[x]:continue
  v=[1 if x==i else -1 if A[x]>>i&1 else -(m>>i&1) for i in range(5)]
  g=[a-b for a,b in zip(ax,v)]
  if v[0]*v[1]==1 or g[0]*g[1]==1:continue
  avail=[e for e in E if x not in e]
  for cnt in it.product(*(range(1+edges.count(e))for e in avail)):
   counts=dict(zip(avail,cnt))
   f=v+[int(edges[:j].count(e)<counts.get(e,0)) for j,e in enumerate(edges)]
   g=[a-b for a,b in zip(ax,f)]
   if tuple(sum(h[i]*Y[i] for i in range(21))for h in (f,g))!=(-4,-8):continue
   assert max(map(abs,g))<=1
   sig=min(tuple(h[i] for i in s)+tuple(sum(h[5+j] for j,e in enumerate(edges) if e==tuple(sorted((s[k],s[l]))))for k,l in E) for s in perms for h in (f,))
   if sig not in seen:seen.add(sig);yield sig,f,g
@lru_cache(None)
def ext():
 bans=[(1<<i)|(1<<j) for i,j in P if pc(A[i]&A[j])>=2-(A[i]>>j&1)]
 ans=[]
 for k in range(4):
  for s in it.combinations(range(5),k):
   for t in it.combinations(range(5,21),k+2):
    U=s+t;w=sum(1<<i for i in U)
    if any(w&b==b for b in bans):continue
    if any(pc(w&a)>2-(w>>i&1) for i,a in enumerate(A)):continue
    pairs=[j+22 for j,(a,b) in enumerate(P)if w>>a&1 and w>>b&1];ans.append((w,U,pairs))
 return ans
def choose(n):return n*(n-1)//2
def certify(x,sig,f,g,price):
 assert tuple(price[1])==sig
 # Remap the sparse discovery coordinates into the original order followed by six tangent rows.
 eq=[i for i in range(297) if i<255 or (f+g)[i-255]]
 ix=eq+[i for i in range(297)if i not in eq]+list(range(297,303)); pp=[0]*303
 for j,c in price[2]:
  assert 0<=j<303 and not pp[ix[j]];pp[ix[j]]=c
 assert all(pp[j]>=0 for j in ix[len(eq):])
 pr=[[int(v>0)for v in h]for h in (f,g)]
 rhs=[78]+[14-pc(a)for a in A]+[2-(A[i]>>j&1)-pc(A[i]&A[j])for i,j in P]+[-sum(f),14-sum(v*v for v in f)]+[-4*v-nbr(f,i)for i,v in enumerate(f)]
 rhs.extend(4*(v<0)+k*(v==0)-nbr(a,i)for h,k,a in zip((f,g),(1,3),pr)for i,v in enumerate(h))
 masks=[support(q)for v in (f,g)for q in ([z>0 for z in v],[z<0 for z in v])]
 heights=[]
 for q,k,z,a,b in zip((f,g),(1,3),(0,18),masks[::2],masks[1::2]):
  p=[pc(w&a)for w in A];n=[pc(w&b)for w in A]
  for d in (0,1,2):
   h=[(max(u,v) if d==0 else min(k,max(u,v)+d))if not w else 0 for u,v,w in zip(p,n,q)];heights.append(h);rhs.append(z+sum(choose(t+1)-v*t for t,v in zip(h,p)))
 assert len(rhs)==len(pp)==303 and sum(u*v for u,v in zip(pp,rhs))<0
 cnt=0
 for w,li,idx in ext():
  n=[pc(w&q)for q in masks]
  k0=pp[0]+sum(pp[1+i] for i in li)+sum(pp[i]for i in idx)
  k1=pp[232]+sum(pp[234+i]for i in li)
  k2=pp[233];k3=sum(pp[255+i]for i in li); k4=sum(pp[276+i]for i in li)
  hh=[sum(h[i]for i in li)for h in heights]
  for q in (-1,0,1):
   v=-(w>>x&1)-q
   if abs(v)>1:continue
   ls=[q,-q,v,-v]
   if any(nm>(0 if d>0 else 4 if d<0 else cap)for nm,d,cap in zip(n,ls,(1,1,3,3))):continue
   val=k0+k1*q+k2*q*q+k3*(q>0)+k4*(v>0)
   for i in range(6):
    z=q if i<3 else v; zz=n[:2]if i<3 else n[2:]
    val+=pp[297+i]*(choose(max(zz))*(z==0)+hh[i]*(z>0))
   assert val>=0,(x,price[0],sig,w,q,val)
   cnt+=1
 return cnt

def main():
 data=json.loads(zlib.decompress(base64.b64decode(Path(__file__).with_name('prices.b64').read_text())))
 for x,nt,cols in ((0,44,73125),(2,84,138517)):
  d={p[0]:p for p in data[str(x)]}
  assert len(d)==len(data[str(x)])==nt
  cnt=0;sg=[]
  for i,(sig,f,g)in enumerate(fields(x)):
   if i in d:cnt+=certify(x,sig,f,g,d[i])
   else:sg.append(i)
  assert not sg and cnt==cols and i+1==nt
  print('PASS',x,nt,cnt,'all excluded',flush=True)
if __name__=='__main__':main()
