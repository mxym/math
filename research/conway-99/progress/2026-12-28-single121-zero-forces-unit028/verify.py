"""Independent Cartesian (private dark, the three mask strata) by two wing pairs. No price, solver or runtime cutoff."""
from pathlib import Path
from collections import Counter
from itertools import combinations,combinations_with_replacement,product
import os,runpy
os.chdir(Path(__file__).resolve().parent)
G=runpy.run_path('native.py');A=G['A'];role=G['row'];val=G['zz'];V=G['ids'];native=G['res']
def bits(m,v):return (m>>v)&1
def label(b,H,p,q,X,S):
 n=len(b);D=[]
 for sig,x,s in zip((1,-1),X,S):
  B=[]
  for i,t in enumerate(b):
   f=1 if i<8 else -1 if i<16 else 0
   ds=(3 if i==p else -bits(H[i],p))-(3 if i==q else -bits(H[i],q))
   assert not((sig*val[t]+ds)%2)
   B.append(s*((sig*val[t]+ds)//2-f)-(3 if i==x else -bits(H[i],x)))
  D.append(B)
 return D
def ext(H,masks,edges):
 n=len(H);H=list(H)+list(masks)
 for j,m in enumerate(masks,n):
  for i in V(m):H[i]|=1<<j
 for i,j in edges:H[i]|=1<<j;H[j]|=1<<i
 return H
def admissible(H,t):
 n=len(t)
 for i,r in enumerate(t):
  if H[i].bit_count()>14:return False
  for j in range(i):
   if (H[i]&H[j]).bit_count()>2-bits(H[i],j):return False
  cnt=Counter(t[j]for j in V(H[i]))
  if r!=9:
   if any(k>role[r][c] for c,k in cnt.items()):return False
   if any(cnt[c]!=role[r][c] for c in (0,1)):return False
  elif cnt[0] or cnt[1] or cnt[2]+cnt[3]+cnt[4]>2 or cnt[2]+cnt[5]+cnt[6]>2:return False
 return True
def domain(H,b,t):
 # All ordinary 016 outside masks; arbitrary incidence to the subsequently named sites.
 return [(m|(j<<16))for m in native for j in range(1<<(len(b)-16)) if admissible(ext(H,[m|(j<<16)],[]),b+[t])]
def failure(H,D):
 n=len(H)
 for w in D:
  if any(z not in (-1,0,1) for z in w) or w.count(-1)>6 or w.count(1)>17:return 'size'
  ne=sum(bits(H[i],j)for i,j in combinations((i for i,z in enumerate(w)if z==-1),2))
  if ne>1:return 'minority-edge'
  for i,z in enumerate(w):
   np=sum(w[j]==1 for j in V(H[i]));nt=sum(w[j]==-1 for j in V(H[i]))
   lo=nt;hi=nt+6-w.count(-1)
   if z==-1:hi=min(hi,1)
   if max(lo,np-2+4*z)>min(hi,np+17-w.count(1)-2+4*z):return 'signed-neighbor'
 return None
def mixed(b,p,q):
 f=[1]*8+[-1]*8;F=[]
 for eps in (1,-1):
  t=[(eps*val[c]+(3 if i==p else -bits(A[i],p))-(3 if i==q else -bits(A[i],q)))//2-f[i]for i,c in enumerate(b)]
  F.append([(i,t[i]//2)for i in range(16)if abs(t[i])==2])
 return F
def darks(b,x,y):
 # ID16 is third vertex of occupied dark color; 17..19 in the other dark shore
 # are indexed by the one of (x,y,16) which they do not see.
 r=b[x];assert r==b[y] and b.count(r)==2 and b.count(15-r)==0
 d0=domain(A,b,r);d1=domain(A,b,15-r)
 sets=[[a for a in d1 if(bits(a,x),bits(a,y))==u]for u in [(0,1),(1,0),(1,1)]]
 t=b+[r,15-r,15-r,15-r]
 for a,c,d,e in product(d0,*sets):
  h=ext(A,[a,c,d,e],[(16,17),(16,18)])
  if not admissible(h,t):continue
  if any(sum(t[j]in(7,8)for j in V(h[i]))!=1 for i,z in enumerate(t)if z in (3,4,5,6)):continue
  yield h,t
def run():
 alltypes=Counter();st=Counter();out=Counter();blocks=[]
 for p,q in G['orbs']:
  for bb in G['boards'](p,q,(0,)):
   b=list(bb);ls=mixed(b,p,q);shape=tuple(sorted(map(len,ls)));alltypes[shape]+=1
   if all(shape):
    assert shape==(1,1)
    (x,s),(y,t)=ls[0][0],ls[1][0];assert s==-t and b[x]==b[y]
    block=Counter()
    for h,roles in darks(b,x,y):
     block['H20']+=1;D=label(roles,h,p,q,(x,y),(s,t));fail=failure(h,D)
     if fail:st['H20 '+fail]+=1;continue
     block['H20 live']+=1
     assert all(z.count(-1)==4 for z in D) and not any(v==w==-1 for v,w in zip(*D))
     bank=[[],[]]
     for r in (2,3,4,5,6,9):
      for col in domain(h,roles,r):
       if r in (3,4,5,6) and sum(roles[j]in(7,8)for j in V(col))!=1:continue
       d=label(roles+[r],ext(h,[col],[]),p,q,(x,y),(s,t));vv=[u[-1]for u in d]
       if -1 in vv:
        assert vv.count(-1)==1 and r in (3,4,5,6);bank[vv.index(-1)].append((r,col))
     assert len({val[r]for bag in bank for r,m in bag})<=1
     for l,r in product(*(combinations_with_replacement(g,2)for g in bank)):
      a=l+r;block['wing lists']+=1
      roles2=roles+[r for r,m in a];h2=ext(h,[m for r,m in a],[])
      if not admissible(h2,roles2):continue
      block['physical H24']+=1;d=label(roles2,h2,p,q,(x,y),(s,t))
      assert all(z.count(-1)==6 for z in d)
      why=failure(h2,d);assert why;out[why]+=1
    blocks.append(tuple(block[k]for k in ('H20','H20 live','wing lists','physical H24')))
 print('zero-role shapes',dict(alltypes),'five dark and two-minority books',blocks,'H20 deletions',dict(st),'terminal reasons',dict(out))
 assert alltypes=={(0,0):4,(0,1):12,(1,1):5}
 assert blocks==[(5,4,327,22),(5,4,327,22),(2,2,450,72),(7,7,606,78),(10,5,956,183)]
 assert st=={'H20 signed-neighbor':7} and out=={'signed-neighbor':377}
 print('PASS. Every zero-product through ordinary line has at least one unit 028 reflection.')
if __name__=='__main__':run()
