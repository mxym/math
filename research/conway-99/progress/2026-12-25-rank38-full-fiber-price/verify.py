from itertools import product,combinations,combinations_with_replacement
from collections import Counter
from math import comb
from functools import lru_cache
from pathlib import Path
from hashlib import sha256
from importlib.util import spec_from_file_location,module_from_spec
import sys
assert __debug__
p=Path(sys.argv[1]);assert sha256(p.read_bytes()).hexdigest()=='4bb4d3462450c1a7e4e47e6b47294768e2ba70e7a509fcbdc0dccc93e7615b07'
ss=spec_from_file_location('circle',p);pr=module_from_spec(ss);ss.loader.exec_module(pr)
Tu=pr.Tu;fd=pr.fd
def cases(m,cap):
 for ds in range(m-4):
  for d in fd(ds,5):
   base=sum(x*(x-1)for x in d)
   for c in range(m-4-ds):
    h=m-5-ds-c;occ=(ds,c,h);keys=[(0,0),(1,1),(2,2),(0,1),(0,2),(1,2)]
    w=[base,comb(c,2)-c//2,Tu(h,5),c*sum(d[:2]),3*h*d[0],h*int(c>0)]
    z=sum(w)
    for mask in range(1,8):
     pay=sum(v for v,(i,j)in zip(w,keys)if not(mask>>i&1 and mask>>j&1))
     z=max(z,pay+Tu(sum(v for i,v in enumerate(occ)if mask>>i&1),5))
    if 2*ds+2*c+3*h+z<=cap:yield d,c,h
@lru_cache(None)
def mother():
 V=[]
 for a in product(range(7),repeat=6):
  if sum(x*x for x in a)%7!=4:continue
  w=sum(a[:5]);nz=[j for j,x in enumerate(a[:5])if x]
  if w<=1 or w==2 and len(nz)==1:continue
  V.append((a,int(w>2),nz[0]if len(nz)==1 else -1))
 return V
def enumeration(m,cap,d,c,h):
 mult=tuple(1+x for x in d);budget=cap-sum(x*(x+1)for x in d);n=c+h;lo=(2+d[0]+d[1],3);P=[]
 for a,t,ix in mother():
  if not((c,h)[t]):continue
  cost=sum(x*y for x,y in zip(a,mult))
  if cost+(c-(t==0))*lo[0]+(h-t)*lo[1]+Tu(n,5)>budget:continue
  P.append((cost,t,a,m if ix<0 else mult[ix]))
 P.sort(key=lambda v:(v[0],v[1],tuple(reversed(v[2]))))
 # Any fixed order is valid; use the same lexicographic coordinate order as the independent c++ run.
 P.sort(key=lambda v:(v[0],v[1],v[2]))
 sz=len(P);w=[[4*sum(a*b for a,b in zip(v[2],z[2]))%7 for z in P]for v in P]
 co=[u[0]for u in P];cnt=[0]*sz;nodes=0
 def dfs(st,c,h,B):
  nonlocal nodes
  nodes+=1
  if c+h==0:return True
  tar=[c,h];bb=[[],[]];mm=[[],[]];ids=[]
  for i in range(st,sz):
   _,t,_,lim=P[i]
   if tar[t] and cnt[i]<lim and co[i]<=B:
    bb[t].append(co[i]);ids.append(i);mm[t].extend(co[i]+2*j for j in range(min(lim-cnt[i],tar[t])))
  if any(len(v)<q for v,q in zip(mm,tar)):return False
  mn=[min(v)if v else 0 for v in bb]
  if sum(x*y for x,y in zip(tar,mn))+Tu(c+h,5)>B:return False
  if sum(sum(sorted(v)[:q])for v,q in zip(mm,tar))>B:return False
  for i in ids:
   _,t,_,lim=P[i];a,b=c-(t==0),h-t
   z=co[i]
   if z+a*mn[0]+b*mn[1]+Tu(c+h-1,5)>B:continue
   for j in range(i,sz):co[j]+=w[i][j]
   cnt[i]+=1;found=dfs(i,a,b,B-z);cnt[i]-=1
   for j in range(i,sz):co[j]-=w[i][j]
   if found:return True
  return False
 assert not dfs(0,c,h,budget)
 return nodes
def six(m,cap):
 pat=[a[::-1]for a in combinations_with_replacement(range(4),6)if sum(x*x for x in a)%7==4 and sum(x!=0 for x in a)>1]
 out=[]
 for h in range(m-5):
  for n in fd(m-h,6,1):
   z=sum(x*(x-1)for x in n)+Tu(h,6)+h*min(sum(x*y for x,y in zip(n,t))for t in pat)
   if z<=cap:out.append((n,h,z))
 return out
def exacts():
 # The older aggregate lower Q for 18..32, also strengthened at 24,25 in the subsequent tight fan proof.
 qs=[0,1,3,4,6,8,11,13,14,17,20,22,24,27,31]
 for m,q in ((22,6),(23,8),(26,14),(27,17),(30,24)):
  cap=pr.L(m)+7*q;rows=list(cases(m,cap))
  assert Tu(m,3)>cap and pr.anchor(m,4)>cap
  nodes=sum(enumeration(m,cap,*v) for v in rows)
  sd=six(m,cap)
  if m not in (22,23):assert not sd;qs[m-18]=q+1
  else:
   assert all(h==0 and cap-w<3*(min(n)-1)for n,h,w in sd)
   ns={n for n,h,w in sd}
   if m==22:assert ns=={(2,4,4,4,4,4),(3,3,3,4,4,5),(3,3,4,4,4,4)}
   else:assert ns=={(3,3,4,4,4,5),(3,4,4,4,4,4)}
  print('m, old ceiling W, five-anchor boxes, visited nodes',m,cap,len(rows),nodes,flush=True)
 for m,q in zip(range(18,33),qs):assert 3*q>=7*m-137
 assert 7*17<=137 and 227**2<12*32*137
 return qs
def fields():
 # Norm and corner evaluation of alpha D_P + beta D_H + c 1 - sum(b).
 for m,L,aa,bb,c,norm,q,p,h in [(22,21,9,0,-5,37,-3,0,-1),(26,-11,11,1,-6,12,0,-1,1),(27,-25,12,1,-6,19,-1,1,0)]:
  nn=18*m*m+19*m-2*L+50*(aa*aa+bb*bb)-40*aa*bb+99*c*c-44*c*(aa+bb)-2*m*(26*aa-2*bb-33*c)
  assert (nn,2*aa+2*bb-9*c-3*m,3*aa-2*bb+c-m,-2*aa+3*bb+c+m)==(norm,q,p,h)
if __name__=='__main__':
 fields();qs=exacts()
 for B,t in ((96443,35152),(97054,36578)):assert (7*B-137*4158+2)//3==t
 print('PASS 3Q_m >= 7m-137, every size; seven Q>=35152/36578; all-size L(22,26,27)<=20,-12,-26.')
