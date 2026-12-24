
from itertools import combinations as C,permutations as P,product
from functools import cache
from collections import Counter
import sys
m0=[53,77,83,106,154,166,169,212];X=tuple(tuple(t>>j&1 for j in range(8)) for t in m0)
def ids(z):
 while z:
  s=z&-z;yield s.bit_length()-1;z-=s
mask=lambda it:sum(1<<i for i in it)
def ren(v,p):return mask(i for i,j in enumerate(p)if v>>j&1)
@cache
def shuff(rows,c):
 best=None;maps=[]
 for h in P(range(c)):
  vals=tuple(ren(v,h)for v in rows);kk=tuple(sorted(vals))
  if best is None or kk<best:best=kk;maps=[]
  if best!=kk:continue
  for g in P(range(len(rows))):
   if tuple(vals[k]for k in g)==kk:maps.append((g,h))
 return best,tuple(maps)
@cache
def kernel(N,K):
 rows=tuple(mask(i for i,j in enumerate(K)if X[k][j])for k in N)
 deg=[u.bit_count()for u in rows]+[sum(X[k][j]for k in N)for j in K]
 co=sum((4-d)*(3-d)//2 for d in deg)
 return co,shuff(rows,len(K))
def pat0():
 d=Counter()
 for sp in (2,3):
  for N in C(range(8),sp):
   for K in C(range(8),6-sp):
    co,(p,rr)=kernel(N,K)
    if 6<=co<=21:d[co,p]+=1
 return sorted(d)
pats=pat0();print('all C8 root patterns by normalized positive/negative ',pats,flush=True)
@cache
def rcodes(p):
 return tuple(ren(i,p)for i in range(256))
def opt(S,I):
 sp=len(S);sn=6-sp;a=8-sp;b=8-sn
 mats=set();n=0
 for N in C(range(8),sp):
  for K in C(range(8),sn):
   co,(pp,pairmap)=kernel(N,K)
   if co!=I or pp!=S:continue
   CP=tuple(j for j in range(8)if j not in K);RP=tuple(i for i in range(8)if i not in N)
   for nn,kk in pairmap:
    n+=1;rows=tuple(N[i]for i in nn)+RP
    best=None;first=tuple(K[j]for j in kk)
    for last in P(CP):
     bits=rcodes(first+last)
     v=tuple(bits[m0[i]]for i in rows);k=v[:sp]+tuple(sorted(v[sp:]))
     if best is None or k<best:best=k
    mats.add(best)
 return n,sorted(mats)
def go(idx):
 cost,S=pats[idx];sp=len(S);sn=6-sp;a=8-sp;b=8-sn;nr,mats=opt(S,cost)
 print('start',idx,(cost,S),nr,len(mats),flush=True)
 Fp=tuple(range(6,6+a));Fn=tuple(range(6+a,16));Hp=tuple(range(16,16+a));Hn=tuple(range(16+a,26));J=(1<<6)-1
 def embed(m,side):
  R=tuple(range(sp))+(Fp if not side else Hp);C0=tuple(range(sp,6))+(Fn if not side else Hn);E=[0]*26
  for l,i in enumerate(R):
   E[i]|=mask(C0[j]for j in ids(m[l]))
   for j in ids(m[l]):E[C0[j]]|=1<<i
  return E
 def bad(E):
  for i in range(26):
   for j in range(i):
    if (E[i]&E[j]).bit_count()>2-(E[i]>>j&1):return True
  return False
 @cache
 def matrices(rr,cc):
  p=len(rr);n=len(cc);good=[]
  def f(i,vv,rows):
   if i==p:
    if not any(vv):good.append(tuple(rows))
    return
   for ar in C([j for j in range(n)if vv[j]],rr[i]):
    z=vv.copy()
    for j in ar:z[j]-=1
    f(i+1,z,rows+[ar])
  f(0,list(cc),[]);return good
 def seen(E0,I,K,R,C0):
  S0=[]
  for ma in matrices(R,C0):
   E=[0]*26
   for i,ss in enumerate(ma):
    for j in ss:E[I[i]]|=1<<K[j];E[K[j]]|=1<<I[i]
   if not bad([z|t for z,t in zip(E,E0)]):S0.append(E)
  return S0
 def gen(m,n,eD):
  E0=tuple(i|j for i,j in zip(embed(m,0),embed(n,1)))
  if bad(E0):return
  ks=[(E0[i]&J).bit_count()for i in range(26)]
  if max(ks[6:])>2:return
  par=product(Fp,Hn,Fn,Hp)if eD==1 else[(-1,)*4]
  for x,y,u,v in par:
   E=E0 if not eD else list(E0);k=ks.copy()
   if eD:
    for i,j in [(x,y),(u,v)]:E[i]|=1<<j;E[j]|=1<<i;k[i]+=1;k[j]+=1
    if max(k[6:])>2 or bad(E):continue
   groups=[]
   for AA,BB in [(Fp,Hp),(Fn,Hn)]:
    gg=seen(E,AA,BB,tuple(k[i]for i in AA),tuple(k[j]for j in BB))
    if not gg:break
    groups.append(gg)
   if len(groups)<2:continue
   for f,h in product(*groups):
    ed=tuple(u|v|w for u,v,w in zip(E,f,h))
    if not bad(ed):yield ed
 out=[]
 for i,m in enumerate(mats):
  for j,h in enumerate(mats[i:],i):
   for E in gen(m,h,int(sys.argv[2])):out.append((i,j,E))
 print('pattern',idx,'cost',cost,'signed',sp,sn,'mats',len(mats),'true mothers',len(out),flush=True)
 return out

from math import comb
@cache
def words(sp):
 sn=6-sp;a=8-sp;b=8-sn;sh=(0,sp,6,6+a,16,16+a);dims=(sp,sn,a,b,a,b);m=[]
 @cache
 def cc(n,k):return tuple(mask(q)for q in C(range(n),k))
 for i,j in product(range(3),repeat=2):
  for c,d in product(range(max(i,j),3),repeat=2):
   for w in product(*(cc(n,k)for n,k in zip(dims,(i,j,c-i,c-j,d-i,d-j)))):
    m.append(sum(v<<h for v,h in zip(w,sh)))
 # incidence bitsets of exterior-vertex columns.
 n=len(m);bs=[bytearray((n+7)//8)for _ in range(26)]
 for t,z in enumerate(m):
  for k in ids(z):bs[k][t//8]|=1<<(t%8)
 B=tuple(int.from_bytes(v,'little')for v in bs)
 I=tuple(tuple(b&c for c in B)for b in B)
 return n,B,I
def assess(E,sp,detail=False):
 n,B,I=words(sp);z=(1<<n)-1;need=[]
 for i in range(26):
  adj=E[i]
  for j in range(i+1):
   want=14-adj.bit_count()if j==i else 2-(adj>>j&1)-(adj&E[j]).bit_count()
   assert want>=0
   if not want:z&=~I[i][j]
   else:need.append((i,j))
  ge1=ge2=ge3=0
  for j in ids(adj):
   b=B[j];ge3|=ge2&b;ge2|=ge1&b;ge1|=b
  z&=~(ge3|ge2&B[i])
 for i,j in need:
  if not z&I[i][j]:return (i,j) if detail else 'empty'
 return (z,need)if detail else 'live'

# Check the physical transpose (so sign reversal is admissible).

tr=tuple(mask(i for i in range(8) if X[i][j]) for j in range(8))
assert any(sorted(ren(v,q)for v in tr)==sorted(m0) for q in P(range(8)))

# Include an explicit scan of all 2+4 or 3+3 patterns below cost six: all are J7.
low=set()
for sp in (2,3):
 for Jpos in C(range(8),sp):
  for Jneg in C(range(8),6-sp):
   co,(shape,maps)=kernel(Jpos,Jneg)
   if co<6:low.add((co,shape))
assert low=={(4,(3,5,7))}
assert len(pats)==35
sys.argv=['verify','all','1']
badpairs=[]
for t in range(len(pats)):
 out=go(t);assert len(out)==(12 if pats[t]==(6,(3,5,6))else 0)
 for _,_,ed in out:
  z=assess(ed,len(pats[t][1]),True)
  assert len(z)==2 and isinstance(z[1],int)
  badpairs.append(z)
print('PASS 35 signatures, exactly 12 actual boards; all missing obligatory external neighbor rows:',badpairs)
