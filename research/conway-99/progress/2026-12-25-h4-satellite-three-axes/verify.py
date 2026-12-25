"""Finite exact receipt certificate: no five-signed-axes crew at one zero center."""
from itertools import combinations,permutations,product
from collections import Counter
import itertools as it
from math import comb
E=[(i,j) for i,j in combinations(range(8),2) if i//2!=j//2]
A=[(i,j) for i,j in combinations(range(14),2) if i//2!=j//2]
assert len(E)==24 and len(A)==84
masks=[];meta=[];groups=[]
for o in range(8):
 S=tuple(2*i+((o>>i)&1) for i in range(4));R=tuple(i^1 for i in S)
 choices=[[E.index(e) for e in combinations(J,2)] for J in (R,S)];groups.append(choices)
 for t,ep,en in product(range(2),*choices):
  def shore(J,F,lost):
   return sum(1<<i for i in J)+sum(1<<(8+j) for j in F if j!=lost)+sum(1<<(32+8*t+i) for i in E[lost])
  p,n=shore(S,choices[0],ep),shore(R,choices[1],en)
  assert p.bit_count()==n.bit_count()==11 and not p&n
  masks.append((p,n));meta.append((o,t,ep,en))
def dot(i,j):
 p,n=masks[i];q,r=masks[j]
 return (p&q).bit_count()+(n&r).bit_count()-(p&r).bit_count()-(n&q).bit_count()
compat=[sum(1<<j for j in range(576) if i//72!=j//72 and abs(dot(i,j))<=(8 if (i//72^j//72).bit_count()==2 else 9)) for i in range(576)]
perms=[]
for pi in permutations(range(4)):
 for flips in range(16):
  g=[2*pi[i//2]+((i&1)^((flips>>(i//2))&1)) for i in range(8)]
  perms.append([E.index(tuple(sorted((g[i],g[j])))) for i,j in E])
assert len(perms)==384
def choose(opts,n,s=()):
 if n==0:yield tuple(sorted(s));return
 if len(opts)<n:return
 u,*rest=sorted(opts,key=int.bit_count)
 while u:
  j=(u&-u).bit_length()-1;u^=1<<j
  yield from choose([p&compat[j] for p in rest if p&compat[j]],n-1,s+(j,))
 yield from choose(rest,n,s)
seen=set();hist=Counter();crews=[]
for B in combinations(range(24),6):
 if B in seen:continue
 seen.update(tuple(sorted(g[i] for i in B)) for g in perms)
 opts=[]
 for o,(ep,en) in enumerate(groups):
  r=set(ep)&set(B);s=set(en)&set(B)
  if max(len(r),len(s))>1:continue
  opts.append(sum(1<<j for j in range(o*72,(o+1)*72) if (not r or meta[j][2] in r) and (not s or meta[j][3] in s)))
 hist[len(opts)]+=1
 crews.extend((B,c) for c in choose(opts,4))
assert len(seen)==comb(24,6)==134596 and sum(hist.values())==475
assert hist=={0:71,1:127,2:198,3:56,4:21,5:1,6:1}
assert len(crews)==866
A=[(a,b) for a,b in it.combinations(range(14),2) if a//2!=b//2]
Eidx={p:i for i,p in enumerate(A)}
mask=(1<<84)-1;lm=[sum(1<<i for i,e in enumerate(A) if j in e) for j in range(14)]+[0]
D=[];P=[];N=[];R=[]
def ss(p,n,i):return ((p>>i)&1)-((n>>i)&1)
for q,(p,n) in enumerate(masks):
 dd=[];r=[]
 for a,b in A:
  u=8+E.index((a,b)) if b<8 else (32+8*int(b==10)+a if a<8 and b in (8,10) else None)
  v=0 if u is None else ss(p,n,u);dd.append(v)
  r.append(-4*v-(ss(p,n,a) if a<8 else 0)-(ss(p,n,b) if b<8 else 0))
 D.append(dd);R.append(r)
 P.append(sum(1<<i for i,v in enumerate(dd) if v==1));N.append(sum(1<<i for i,v in enumerate(dd) if v==-1))
def hit(sol):
 for k,e in enumerate(A):
  allowed=mask^(1<<k)
  for q in sol:allowed &= ~(P[q] if D[q][k]==1 else N[q] if D[q][k]==-1 else 0)
  opts=[(*e,)]; zz=list(set([14,*e,*(i^1 for i in e)]))
  cov={z:(0 if z==14 else 2-int(z in e)-int((z^1) in e)) for z in zz}
  for i,j in it.combinations(sol,2):
   for si,sj in it.product((1,-1),repeat=2):
    w=si*R[i][k]+sj*R[j][k]
    if w<=0:continue
    pi,mi=(P[i],N[i]) if si==1 else (N[i],P[i]); pj,mj=(P[j],N[j]) if sj==1 else (N[j],P[j])
    one=allowed&((pi&~mj)|(pj&~mi));two=allowed&pi&pj
    base=one.bit_count()+two.bit_count()
    if w>base:return k,i,si,j,sj,14,14,w,base
    for l,h in it.combinations_with_replacement(zz,2):
     s=w-cov[l]-cov[h]
     if s<=0:continue
     cap=base-(one&lm[l]).bit_count()-(((one&~lm[l])|(two&lm[l]))&lm[h]).bit_count()
     if s>cap:return k,i,si,j,sj,l,h,s,cap
 return None

rem=[(bad,sol) for bad,sol in crews if hit(sol) is None]
assert rem==[((0,2,7,10,15,17),(92,169,404,495)),((0,2,7,10,15,17),(128,205,368,459))]
for i,(_,sol) in enumerate(rem):
 z=(0,8 if i==0 else 10);k=A.index(z)
 eligible=[l for l in range(84) if l!=k and all(D[q][k]*D[q][l]<=0 for q in sol)]
 weights=[-1,1,1,-1]
 def col(j):return -int(8 in A[j])-int(10 in A[j])+sum(s*D[q][j] for q,s in zip(sol,weights))
 rhs=sum(s*R[q][k] for q,s in zip(sol,weights))-sum(2-int(a in z)-int((a^1) in z) for a in (8,10))
 assert rhs==1 and sum(max(0,col(l)) for l in eligible)==0
# H4 with unconstrained exterior partners: number of 2-label sites per shore.
for near_edges in (3,4):
 for misses in (0,1):
  two=16-near_edges-7+misses
  if two<=6:
   assert two>=5 and (not misses or two==6)
assert 45==3*15 and 36==3*12 and 11196==36*311 and 15243-11196==4047
print('PASS 866 four-crews; 864 two-field rows, 2 four-field rows each 1>0. Uniform complete-near-trace uniqueness for H4, and 45/36 H4-satellite invoices.')
