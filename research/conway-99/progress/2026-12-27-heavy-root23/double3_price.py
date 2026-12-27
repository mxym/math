"""Exact compatibility of two 016 cores with a common one-edge diagram."""
from itertools import combinations, permutations, product
from collections import Counter
from functools import lru_cache
from math import comb
R=(53,77,83,106,154,166,169,212)
N=tuple(r<<8 for r in R)+tuple(sum(((r>>j)&1)<<i for i,r in enumerate(R)) for j in range(8))
V=range(16);F=(1<<16)-1
def bit(s,i):return s>>i&1
def ed(i,j):return bit(N[i],j)
def bm(xs):return sum(1<<v for v in xs)
def members(s):return [v for v in V if bit(s,v)]
def sz(i,j): return sum((N[i]&N[v]).bit_count()-1 for v in range(8) if v!=i and ed(j,v))
sh=[]
for p,b in permutations(range(8),2):
 for q,y in permutations(range(8,16),2):
  if (N[p]&N[b]).bit_count()!=(1) or (N[q]&N[y]).bit_count()!=1:continue
  if ed(p,q) and not(ed(p,y) or ed(b,q) or ed(b,y)):sh.append((p,q,b,y))
assert len(sh)==16
# All shore-preserving symmetries of the positive deficiency 8-cycle that lift.
cy=(0,3,7,6,2,5,1,4);gg=[]
for off,sg in product(range(8),(-1,1)):
 pi={cy[k]:cy[(off+sg*k)%8] for k in range(8)}
 for j in range(8,16):
  m=bm(pi[k] for k in members(N[j]))
  if m not in N[8:]:break
  pi[j]=N.index(m,8)
 else:
  assert len(set(pi.values()))==16
  assert all(ed(i,j)==ed(pi[i],pi[j]) for i,j in combinations(V,2))
  gg.append(pi)
reps=sorted(set(min(tuple(t[v] for v in s)for t in gg) for s in sh))
assert len(reps)==2 and sorted(sz(p,q)for p,q,b,y in reps)==[2,3]
# Full mask of neighbors of one neutral outside station in an 016.
ext=[]
for h in range(3):
 for pos,neg in product(combinations(range(8),h),combinations(range(8,16),h)):
  vs=pos+neg; w=bm(vs)
  if any((N[i]&N[j]).bit_count()>=2-ed(i,j)for i,j in combinations(vs,2)):continue
  if all((N[i]&w).bit_count()<=2-bit(w,i)for i in V):ext.append(w)
def solve(x,y,req,one=True,collect=None):
 cores=(x,y); S=tuple(bm(v)for v in cores); prs=tuple(tuple(members(F^s))for s in S)
 tags=[(b,i)for b in (0,1)for i in prs[b]]
 ds=[]
 for b,i in tags:
  need=bm(v for a,v in zip(cores[b],cores[1-b])if ed(i,a))
  ds.append([w for w in ext if w&S[1-b]==need and
    all((N[i]&N[a]).bit_count()+(w&N[v]&(F^S[1-b])).bit_count()<=2-ed(i,a)
      for a,v in zip(cores[b],cores[1-b]))])
 for i,j in req:
  for tag,vertex in (((0,i),j),((1,j),i)):
   k=tags.index(tag);ds[k]=[w for w in ds[k] if bit(w,vertex)]
 @lru_cache(None)
 def ok(k,l,w,t):
  b,i=tags[k]; c,j=tags[l]
  if b==c:
   return not(ed(i,j) and w.bit_count()==4 and t.bit_count()==4) and ((N[i]&N[j]).bit_count()+(w&t&(F^S[1-b])).bit_count()<=2-ed(i,j))
  return bit(w,j)==bit(t,i) and (w&N[j]).bit_count()+(t&N[i]&(F^S[b])).bit_count()<=2-bit(w,j)
 def rec(d):
  while True:
   changed=False
   for k in range(len(tags)):
    z=[w for w in d[k] if all(k==l or any(ok(k,l,w,t) for t in d[l])for l in range(len(tags)))]
    if not z:return 0
    if len(z)!=len(d[k]):changed=True;d[k]=z
   if not changed:break
  opts=[(len(z),k)for k,z in enumerate(d)if len(z)>1]
  if not opts:
   if collect is not None:collect.append(tuple(z[0]for z in d[:len(prs[0])]))
   return 1
  _,k=min(opts);out=0
  for w in d[k]:
   dd=d[:];dd[k]=[w];out+=rec(dd)
   if one and out:break
  return out
 return rec(ds)


def sing(p,u):
 Q=[v for v in members(N[u])if v!=p and (N[p]&N[v]).bit_count()==1]
 X=[v for v in members(N[p])if v!=u and (N[u]&N[v]).bit_count()==1]
 if len(Q)==len(X)==1:return Q[0],X[0]
 return None
X=[]
for p in range(8):
 for u in members(N[p]):
  if sing(p,u) is None:continue
  for m in range(8):
   if m==p:continue
   for n in members(N[m]):
    if n==u or ed(p,n) or ed(u,m):continue
    X.append((p,u,m,n))
assert len(X)==144 and len(gg)==8
repsZ=sorted({min(tuple(t[i]for i in x) for t in gg) for x in X});assert len(repsZ)==18
FQ=[]
for p in range(8):
 for u in members(N[p]):
  if not sing(p,u):continue
  for m in members(N[u]):
   for n in members(N[m]&N[p]):
    if m!=p and n!=u:FQ.append((p,u,m,n))
fr=sorted({min(tuple(t[i]for i in x)for t in gg)for x in FQ})
assert len(FQ)==32 and len(fr)==4

# We keep both represented possibilities for the third cross-edge, even when symmetry would remove one.
for x,y in product(fr,repeat=2):
 p,u,m,n=x;a,b,c,d=y
 if not sing(m,n) or not sing(c,d):continue
 xf,yf=sing(p,u);xg,yg=sing(a,b);bf,cf=sing(m,n);bg,cg=sing(c,d)
 for last in ((bf,cg),(cf,bg)):
  assert not solve(x,y,[(xf,yg),(yf,xg),last])
print('PASS square-four: 32 rooted templates, four orbits, 16 ordered pairs including ineligible ones, zero three-invoice diagrams.')
def shell(x,y,boards,jdrop,cert,used):
 original_y=y
 aa,bb,cc,dd=y
 y=(aa,bb,dd,cc)
 p,u,m,n=x;S=bm(x);SY=bm(y);priv=[i for i in V if i not in x];priv2=[i for i in V if i not in y]
 ll={**dict(zip(y,x)),**dict(zip(priv2,range(16,28)))};V28=range(28);ALL=(1<<28)-1
 gmask=lambda w:bm(ll[i]for i in members(w))
 gfull=gmask(F)
 seed=[0]*28
 for i,j in combinations(V,2):
  if ed(i,j):
   for a,b in ((i,j),(ll[i],ll[j])):
    seed[a]|=1<<b;seed[b]|=1<<a
 pairs=list(combinations(V28,2))
 cols=sorted(set(w|gmask(h) for w in ext for h in ext if w&S==gmask(h)&S))
 wext=len(cols);allb=(1<<len(cols))-1
 def fg(ips):return sum(1<<k for k,w in enumerate(cols)if ips(w))
 P=[fg(lambda w:bit(w,i)) for i in V28]
 high=[fg(lambda w:(w&ms).bit_count()==4) for ms in (F,gfull)]
 def u(ls):
  s=0
  for l in ls:s|=l
  return s
 def ge23(ls):
  a=b=c=0
  for t in ls:
   c|=b&t;b|=a&t;a|=t
  return b,c
 rows=[allb]+P+[P[i]&P[j] for i,j in pairs]+high
 for fmask,gmask0 in [(F,F),(gfull,gfull)]:
  rows.append(fg(lambda w:(w&fmask).bit_count()==0))
 hist=Counter();
 for seq in boards:
  G=seed[:]
  for i,w in zip(priv,seq):
   G[i]|=gmask(w&~SY)
   for j in priv2:
    if bit(w,j):G[ll[j]]|=1<<i
  active=allb;rhs=[71]+[14-v.bit_count() for v in G]+[2-bit(G[i],j)-(G[i]&G[j]).bit_count()for i,j in pairs]
  for k,ms in enumerate((F,gfull)):
   rhs.append(8-sum((G[i]&ms).bit_count()==4 for i in V28 if not bit(ms,i)))
  for k,ms in enumerate((F,gfull)):
   # number of exterior blind vertices: 83 outside, 80 cross-edges per shore minus twice H2; total unique external nonblind = 80−8=72, so 11 zero
   rhs.append(11-sum(not(G[i]&ms) for i in V28 if not bit(ms,i)))
  if min(rhs)<0:hist['neg']+=1;continue
  for i in V28:
   s,t=ge23(P[j]for j in V28 if bit(G[i],j))
   active&=~(t|(s&P[i]))
   for h,ms in enumerate((F,gfull)):
    if not bit(ms,i) and (G[i]&ms).bit_count()==4:active&=~(high[h]&P[i])
  active&=~u(rr for rr,r in zip(rows,rhs)if r==0)
  if any(r>0 and not(rr&active)for rr,r in zip(rows,rhs)):
   hist['empty']+=1;continue
  key=','.join(map(str,list(x)+list(original_y)+[jdrop]+list(seq)))
  assert key in cert and key not in used;used.add(key)
  proof=cert[key];assert len(set(i for i,z in proof))==len(proof)
  masses={0:active}
  for i,z in proof:
   assert isinstance(i,int) and 0<=i<len(rows) and isinstance(z,int) and z
   nxt={}
   for w,h in masses.items():
    for v,hh in ((w,h&~rows[i]),(w+z,h&rows[i])):
     if hh:nxt[v]=nxt.get(v,0)|hh
   masses=nxt
  assert masses and min(masses)>=0 and sum(rhs[i]*z for i,z in proof)<0
  hist['strict']+=1
 return hist
from itertools import combinations_with_replacement
import gzip,json,base64,sys
from pathlib import Path
pp=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('double3-prices.b64')
cert=json.loads(gzip.decompress(base64.b64decode(pp.read_bytes())))
used=set();hist=Counter();count=cases=0
for x,y in combinations_with_replacement(repsZ,2):
 p,u,m,n=x;a,b,c,d=y
 if not sing(m,n) or not sing(c,d):continue
 xf,yf=sing(p,u);xg,yg=sing(a,b);bf,cf=sing(m,n);bg,cg=sing(c,d)
 both=[(xf,yg),(yf,xg),(bf,bg),(cf,cg)]
 for jdrop in (2,3):
  req=[v for i,v in enumerate(both) if i!=jdrop]
  z=[];assert solve(x,(a,b,d,c),req,one=False,collect=z)==len(z)==len(set(z))
  cases+=1;count+=len(z)
  if z:hist+=shell(x,y,z,jdrop,cert,used)
assert cases==90 and count==106 and hist=={'empty':64,'strict':42} and len(used)==42 and used==set(cert)
print('PASS Z: 144 oriented disjoint-edge templates, 18 roles, 45 eligible unordered pairs x two third arrows, 106 rooted boards; 64 empty rows + 42 strict integer prices, zero unresolved.')
