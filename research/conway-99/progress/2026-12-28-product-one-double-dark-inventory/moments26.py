from pathlib import Path
from collections import Counter
from itertools import combinations,combinations_with_replacement,product
import runpy,sys,json,math
def initialize(native):
 global g,ids,pop,R,A,Z
 g=native;ids=g['ids'];pop=g['pop'];R=g['row'];A=g['A'];Z=g['zz']
roles=tuple(range(2,9));prr=list(combinations_with_replacement(roles,2))
def datasets(b,a,j=1):
 n=16;p=b.index(0);q=b.index(1);s=14-j
 yp=[int(t in (5,7)or t==0)for t in b];yn=[int(t in (4,8)or t==1)for t in b]
 f=[1]*8+[-1]*8;Y=[(Z[t]+(3 if i==p else -int(A[i]>>p&1))-(3 if i==q else -int(A[i]>>q&1)))//2-f[i] for i,t in enumerate(b)]
 assert max(map(abs,Y))<=1
 cp=[int(y==1)-i for i,y in zip(yp,Y)];cn=[int(y==-1)-i for i,y in zip(yn,Y)]
 ey=lambda u:sum(y==Y[jj]==u and jj<i for i,y in enumerate(Y)for jj in ids(A[i]))
 if max(ey(1),ey(-1))>a:return None
 sizes=[[pop[r]*int(r in((0,5,7)if z==1 else (1,4,8)))+sum((int(y==z)-int(b[i]in ((0,5,7)if z==1 else (1,4,8)))) for i,y in enumerate(Y)if b[i]==r) for r in range(10)]for z in (1,-1)]
 assert sum(sizes[0])==sum(sizes[1])==s
 def role9():
  for c in (0,1):
   h=2-c
   for u,v,e in product(range(h+1),range(h+1),range(4)):
    d=e+u+v-h
    if not 0<=d<=3:continue
    yield (0,0,c,u,h-u,v,h-v,e,d,10+c-e-d)
 prof=[(a,)for a in R[:-1]]+[tuple(role9())]
 rr,cs,lab=g['model'](b);oldlen=len(rr)
 def owncalc(t,m,y,P,N,d):
  if P-N!=-4*y or min(P,N)<0 or max(P,N)>s:return False
  if y==1 and P>a or y==-1 and N>a or not y and P>2*s//5:return False
  return True
 def choices(t,m,y):
  hh=Counter(b[i]for i in ids(m));incp=sum(cp[i]for i in ids(m));incn=sum(cn[i]for i in ids(m))
  for d in prof[t]:
   if any(x>d[r]for r,x in hh.items()):continue
   P=d[0]+d[5]+d[7]+incp;N=d[1]+d[4]+d[8]+incn
   if owncalc(t,m,y,P,N,d):yield P,N,d
 desc=[];cols=[];rr=rr+[1]*16;offs=len(rr)
 add=rr.extend
 # old site consistency with its chosen total Y+ or Y− counts
 add([-sum(Y[k]==z for k in ids(A[i]))for z in (1,-1)for i in range(n)])
 # A^2 applied at each old site to each Y shore or each physical role class
 add([12*int(Y[i]==z)+2*s for z in (1,-1)for i in range(n)])
 add([12*int(b[i]==r)+2*pop[r]for r in roles for i in range(n)])
 # Full Y counts and same-shore internal degrees; all-point pair moments or mixed moments.
 add([s,s,2*a,2*a,s*(s-1)-a,s*(s-1)-a,2*s*s-(4*s+2*a)])
 add([12*pop[r]*int(r==u)-pop[r]*R[r][u]+2*pop[r]*pop[u]for r,u in prr])
 add([12*sizes[z][r]+2*s*pop[r]for z in range(2)for r in roles])
 # Global total counts of neighbors to each measured non-generic physical class, even across generic x.
 add([pop[r]*R[r][t]for t in range(10)for r in roles])
 def append(c0,i,t,m,y,P,N,d):
  cc=list(c0)+[int(i==v)for v in range(n)]; assert len(cc)==offs
  vx=[int(m>>v&1)for v in range(n)];one=[int(i==v)for v in range(n)]
  cc.extend((vx[v]*int(y==z) if i<0 else -one[v]*w)for z,w in ((1,P),(-1,N))for v in range(n))
  cc.extend((vx[v]+one[v])*w for w in (P,N)for v in range(n))
  cc.extend((vx[v]+one[v])*d[r]for r in roles for v in range(n))
  cc.extend((int(y==1),int(y==-1),P*int(y==1),N*int(y==-1),math.comb(P,2),math.comb(N,2),P*N))
  cc.extend(d[r]*d[u]for r,u in prr)
  cc.extend((w+int(y==z))*d[r]for z,w in ((1,P),(-1,N))for r in roles)
  cc.extend(d[r]*int(t==k)for k in range(10)for r in roles)
  assert len(cc)==len(rr);cols.append(cc);desc.append((i,t,m,y,P,N,tuple(d)))
 for (m,t),c in zip(lab,cs):
  y=(Z[t]-int(m>>p&1)+int(m>>q&1))//2
  for P,N,d in choices(t,m,y): append(c,-1,t,m,y,P,N,d)
 for i,t in enumerate(b):
  poss=list(choices(t,A[i],Y[i]))
  if not poss:return None
  for P,N,d in poss:append([0]*oldlen,i,t,A[i],Y[i],P,N,d)
 return rr,cols,oldlen,desc
