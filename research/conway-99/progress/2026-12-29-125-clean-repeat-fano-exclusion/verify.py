"""Pure integer replay of the same-key, zero-cap Fano collision exclusion."""
from itertools import combinations,permutations,product
from collections import Counter
import json
from pathlib import Path
P,N,p,n,X=range(5)
def signs(t):return (int(t in(P,X))-int(t==n),int(t in(N,X))-int(t==p))
def bits(m):
 while m:
  t=m&-m;yield t.bit_length()-1;m-=t
V=tuple(range(1,8))
def dot(a,b):return ((a&b).bit_count()&1)
def score(m):return sum(dot(a,b) for a in V if a not in dict(m) for b in V if b not in dict((v,u) for u,v in m))
def matchingboards():
 d=set()
 es=[(a,b) for a,b in product(V,repeat=2) if dot(a,b)]
 for m in combinations(es,4):
  if len({u for u,v in m})!=4 or len({v for u,v in m})!=4 or score(m)>4:continue
  for k in range(1,4):
   q=sorted((tuple(sorted((m[0],m[k]))),tuple(x for j,x in enumerate(m) if j not in (0,k))))
   d.add(tuple(q))
 return d
def gl():
 for a,b,c in permutations(V,3):
  if a^b==c:continue
  f=[0]+[(a if u&1 else 0)^(b if u&2 else 0)^(c if u&4 else 0) for u in V]
  g=[0]+[next(v for v in V if all(dot(f[j],v)==dot(j,h)for j in V))for h in V]
  yield f,g
def orbits():
 d=matchingboards();out=[]
 for w in sorted(d):
  if w not in d:continue
  orb={tuple(sorted(tuple(sorted((F[a],G[b]) if not sw else (G[b],F[a]) for a,b in pair)) for pair in w)) for F,G in gl() for sw in (0,1)}
  assert min(orb)==w and orb.issubset(d)
  out.append((w,len(orb)));d-=orb
 assert not d
 return out
def simple(w):
 m=w[0]+w[1];tags=[p if a in dict(m) else P for a in V]+[n if b in dict((b,a)for a,b in m) else N for b in V]+[X]*4
 A=[0]*18
 def edge(a,b):A[a]|=1<<b;A[b]|=1<<a
 for a,b in product(V,repeat=2):
  if dot(a,b):edge(a-1,6+b)
 for j,(a,b) in enumerate(m):edge(14+j,a-1);edge(14+j,6+b)
 edge(14,15);edge(16,17)
 signs2=[signs(t) for t in tags];pair=list(combinations(range(18),2));pidx={v:j for j,v in enumerate(pair)}
 b=[2-(A[a]&A[h]).bit_count()-(A[a]>>h&1)for a,h in pair]+[14-ad.bit_count() for ad in A]
 if min(b)<0:return
 def nu(s,mask,j):
  vals=[signs2[a][j] for a in bits(mask)];return 4*s+2+vals.count(1)-vals.count(-1)
 for j in range(18):
  av=nu(signs2[j][0],A[j],0);dv=nu(signs2[j][1],A[j],1);assert av==dv
  if av<0 or av>14-A[j].bit_count():return
  b.append(av)
 # outside masks groups: H(10),C(4), h1 neutral(32-8−4 =20),h0 neutral (53−6=47)
 b += [10,4,20,47]
 c=[]
 for t,deg,s in ((0,2,-1),(1,1,-1),(2,1,0),(3,0,0)):
  for fm in [0]+[1<<(a-1)|1<<(6+z)for a,z in product(V,repeat=2)]:
   for xs in combinations(range(14,18),deg):
    mask=fm|sum(1<<j for j in xs);ids=list(bits(mask));ps=list(combinations(ids,2))
    if any((A[j]&mask).bit_count()>2-(mask>>j&1)for j in range(18)):continue
    if any(b[pidx[g]]<1 for g in ps):continue
    if any((A[a]>>z&1) and any(sorted([s,signs2[a][i],signs2[z][i]])==[-1,-1,1] for i in (0,1))for a,z in ps):continue
    n0=nu(s,mask,0);n1=nu(s,mask,1);assert n0==n1
    if not 0<=n0<=14-mask.bit_count():continue
    if t==1 and n0:continue # common negative: sees one X, at most one private each, so d_neg=0.
    # Each zero sees ≤2 positives, known from the equality (optional)
    if s==0 and any(sum(signs2[a][i]==1 for a in ids)>2 for i in (0,1)):continue
    cl=[(pidx[g],1)for g in ps]+[(153+j,1)for j in ids]+([(171+j,1)for j in ids] if s==-1 else [])+[(189+t,1)]
    c.append(cl)
 return c,b


def verify():
 es=[(a,b)for a,b in product(V,repeat=2)if dot(a,b)];mm=Counter()
 for m in combinations(es,4):
  if len({a for a,b in m})==len({b for a,b in m})==4:mm[score(m)]+=1
 assert mm=={3:56,4:714,5:672,6:1568,7:504}
 assert len(list(gl()))==168
 with Path(__file__).with_name('prices.json').open() as fp:prices=json.load(fp)
 cnt=0; tested=0
 os=orbits(); assert len(os)==11
 for idx,(w,k) in enumerate(os):
  c,b=simple(w);v={int(i):j for i,j in prices.pop(str(w)).items()}
  assert all(0<=i<len(b) and type(j) is int for i,j in v.items())
  lhs=min(sum(v.get(j,0)*q for j,q in cl) for cl in c)
  rhs=sum(b[k]*q for k,q in v.items())
  assert lhs>=0>rhs
  cnt+=k;tested+=len(c)
  print(idx,'labelled',k,'slots',len(c),'terms',len(v),'minimum',lhs,'strict total',rhs)
 assert cnt==2310 and not prices and len(matchingboards())==2310
 print('PASS: 3514 matchings, 770 after private restriction, 2310 labelled anchor boards, 11 orbits,',tested,'exterior columns; no clean Fano pair.')
if __name__=='__main__':verify()
