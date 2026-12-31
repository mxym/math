from pathlib import Path
import numpy as np, tempfile, subprocess, json
from itertools import combinations
if not __debug__:raise RuntimeError('assertions required')
here=Path(__file__).resolve().parent
td=tempfile.TemporaryDirectory();tmp=Path(td.name);board=tmp/'rows.bin'
from itertools import product
b=np.eye(6,dtype=int)
Q=np.diag([24]*3+[16]*3);Q[:3,:3]=8+16*np.eye(3,dtype=int)
es=list(combinations(range(3),2));V=list(2*b[:3]);tet=[]
for e,(i,j)in enumerate(es):
 l=3-i-j;Q[l,3+e]=Q[3+e,l]=4
 for s in (1,-1):V.append(b[j]-b[i]+s*2*b[3+e])
 tet.append((i,j,len(V)-2,len(V)-1))
V=np.array(V);D=V@Q@V.T;assert (D%4==0).all();D//=4
def val(a):
 if (np.array([a[i]for i in range(3)])==1).any() and (np.array([a[i]for i in range(3)])==-1).any():return False
 for i,j,u,v in tet:
  if a[i]-a[j]+a[u]+a[v]!=0 or sum(a[t]!=0 for t in (i,j,u,v)) not in (0,2):return False
 return all(abs(D[i,j])!=8 or a[i]*a[j]*D[i,j]>=0 for i,j in combinations(range(9),2))
states=np.array([a for a in product((0,1,-1),repeat=9)if val(a)],dtype=int)
caps=(0,1,4,7,12)
def tables():
 T=set()
 for j in (0,2,4,6,8):
  for k in (0,2,3):
   l=k+j//2;m=24-j-2*k
   if l>4 or k and (m-11)*(m-12)<4*k:continue
   u=12-l-k;s=24-2*u
   for a in range(u+1):
    r=u-a
    if r>3:continue
    for E0,E1 in product(range(caps[k]+1),range(caps[l]+1)):
     A=4*k-E0;B=4*l-E1
     if max(A,B)>a or A+B>4*u or k and E0<2*k:continue
     if 9*(a-B)>(m-11)*(m-12)-4*k or 9*(a-A)>(m+j-11)*(m+j-12)-4*l:continue
     for b in range(8-2*r):
      p=15+2*u-5*a-b
      if not 0<=p<=8:continue
      if j==8 and (b,p,2*r)!=(0,1,4):continue
      T.add((j,s,b,p,2*r,E0,E1))
 return T
T=sorted(t for t in tables()if t[0]!=8 or t[-1]in (10,11))

with open(tmp/'sites','w')as o:
 print(len(states),9,file=o)
 for r in states: print(*r,file=o)
subprocess.run(['g++','-O3','-std=c++17',str(here/'neighbors.cpp'),'-o',str(tmp/'neighbors')],check=True)
subprocess.run([str(tmp/'neighbors'),str(tmp/'sites'),str(board)],check=True)
z0=np.fromfile(board,dtype='uint16').reshape(-1,7).astype(int)
cls=z0[:,0];nei=z0[:,1:];typed=states[cls];nt=states[nei];K=(typed==0)&(abs(nt).sum(axis=1)==0)
OK0=np.ones(len(cls),dtype=bool)
for gr in tet:
 OK0&=(K[:,gr].sum(axis=1)<=1)
 for u,v in combinations(gr,2):
  w=(typed[:,u]!=0)&(typed[:,v]!=0);key=((nt[:,:,u]!=0)&(nt[:,:,v]!=0)).sum(axis=1)
  OK0&=~w|((key<=3)&(key>=2)&((K[:,gr].sum(axis=1)==0)|(key==3)))
def solve(price):
 idx=[0,1,2,3,5,7];Q=D[np.ix_(idx,idx)]
 co=np.array([v for v in product(range(-2,3),repeat=6)if any(v)and next(i for i in v if i)>0])
 cost=(co@Q*co).sum(axis=1);u=co[cost<=36];cost=cost[cost<=36];val=states[:,idx]@u.T
 sc=(abs(val)<=1).all(axis=1);OK=OK0&sc[cls]&sc[nei].all(axis=1)
 assert(len(states),len(cls),int(OK0.sum()),int(OK.sum()))==(95,29581,17459,13612)
 for l,v in enumerate(cost):
  if v<=28:
   t=val[cls,l];OK&=(t==0)|(np.all(val[nei,l]!=t[:,None],axis=1))
 n=OK.sum();cc=cls[OK];nn=nei[OK];k=K[OK];fv=typed[OK];nv=nt[OK];live=set(cc)
 # Total restricted row populations, small integral RHS, all labels actually permitted
 if not n:return(n,'empty')
 assert n>0
 E=dict(price['eq']);U=dict(price['ub']);assert max(U.values(),default=0)<=0
 assert max(E,default=-1)<price['rows'][0] and max(U,default=-1)<price['rows'][1]
 assert min(E,default=0)>=0 and min(U,default=0)>=0
 assert 1000*sum(abs(w) for w in (*E.values(),*U.values()))<2**56
 inv={}; col=np.zeros(n,dtype='int64'); ie=iu=rhs=0
 def er(z,b,key=None):
  nonlocal ie,rhs
  w=E.get(ie,0);ie+=1
  if w:
   rhs+=w*int(b);col[:]+=w*np.asarray(z,dtype='int64')
   for a,t in key or []:inv[a]=inv.get(a,0)+w*int(t)
 def urw(z,b):
  nonlocal iu,rhs
  w=U.get(iu,0);iu+=1
  if w:rhs+=w*int(b);col[:]+=w*np.asarray(z,dtype='int64')
 er(np.ones(n),55)
 for a in range(9):
  for sgn in (1,-1):er(fv[:,a]==sgn,12)
  er(k[:,a],7)
 for a in sorted(live):
  for b in sorted(live):
   if b<=a:continue
   x=(cc==a)*(nn==b).sum(axis=1)-(cc==b)*(nn==a).sum(axis=1)
   if np.any(x):er(x,0)
 for l,v in enumerate(cost):
  t=val[cc,l];w=(val[nn,l]==1).sum(axis=1)*(t==1)
  if w.any():urw(w,2*((v//2-11)*(v//2-12)//9))
 # Conditional pair marginals; add one nonnegative variable per pair table subtype.
 cats=[];pairs=[]
 for a,b in combinations(range(9),2):
  ang=int(D[a,b]); opt=[t for t in T if t[0]==abs(ang)]
  if not opt:return(n,'no table')
  start=len(cats);cats.extend((a,b,t)for t in opt)
  tags=[t[1]for t in opt];pkey=[(start+r,1)for r in range(len(opt))]
  er(np.zeros(n),1,pkey)
  for sgn,ssg in product((1,-1),repeat=2):
   er((fv[:,a]==sgn)&(fv[:,b]==ssg),0,[(start+r,-(t[1]+sgn*ssg*ang)//4) for r,t in enumerate(opt)])
  for ai,bi in ((a,b),(b,a)):
   for sgn in (1,-1):er((fv[:,ai]==sgn)&k[:,bi],0,[(start+r,-t[4]//2)for r,t in enumerate(opt)])
  er(k[:,a]&k[:,b],0,[(start+r,-t[2])for r,t in enumerate(opt)])
  for sign0 in (1,-1):
   sv=fv[:,a]*fv[:,b];adj=(nv[:,:,a]*nv[:,:,b]==sign0).sum(axis=1); yy=(sv==sign0)*adj
   er(yy,0,[(start+r,-2*t[6 if sign0*(1 if ang>=0 else -1)>0 else 5])for r,t in enumerate(opt)])
  pairs.append((a,b))
 assert [ie,iu]==price['rows']
 mx=int(max(col));upper=55*mx+sum(max(inv.get(i,0)for i,x in enumerate(cats)if x[:2]==ab)for ab in pairs)
 assert rhs-upper==price['gap']>0 and -mx==price['minroot'];return int(n),rhs-upper
n,g=solve(json.loads((here/'price.json').read_text())); assert n==13612 and g==696
print('PASS 95 word types; 29581 six-neighbor lists to 17459 to 13612; strict integer gap',g)
