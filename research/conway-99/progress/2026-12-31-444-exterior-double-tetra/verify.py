from pathlib import Path
import numpy as np, tempfile, subprocess, json
from itertools import combinations
if not __debug__:raise RuntimeError('assertions required')
here=Path(__file__).resolve().parent
td=tempfile.TemporaryDirectory();tmp=Path(td.name);board=tmp/'rows.bin'
subprocess.run(['g++','-O3','-std=c++17',str(here/'neighbors.cpp'),'-o',str(tmp/'neighbors')],check=True)
subprocess.run([str(tmp/'neighbors'),str(board)],stdout=subprocess.DEVNULL,check=True)
from itertools import product,permutations
from collections import Counter
from functools import lru_cache
import math
U=range(-6,9,2)
opts={0:(8,12),2:(10,14),4:(4,12),6:(6,),8:(8,)}
ps=tuple(permutations(range(3)))
def matrices():
 rows=[r for r in product(U,repeat=3)if sum(r)==8 and r.count(8)<=1]
 seen=set()
 for a,b in product(rows,repeat=2):
  c=tuple(8-i-j for i,j in zip(a,b));q=(a,b,c)
  if c not in rows or any(sum(int(r[j]==8)for r in q)>1 for j in range(3)) or q in seen:continue
  orb=set()
  for m in [q,tuple(zip(*q))]:
   for p in ps:
    for t in ps:orb.add(tuple(tuple(m[i][j]for j in t)for i in p))
  seen.update(orb);yield q

F=np.array((1,0,0,0,0));I=np.eye(5,dtype=int)
V=np.array([F,I[1],I[2],F-I[1]-I[2],I[3],I[4],F-I[3]-I[4]])
def gram(c):
 Q=np.diag(24*np.ones(5,dtype=int));Q[0,1:]=8;Q[1:,0]=8
 Q[1,2]=Q[2,1]=Q[3,4]=Q[4,3]=-8
 for i,j in product(range(2),repeat=2):Q[i+1,j+3]=Q[j+3,i+1]=c[i*3+j]
 return Q
coef=np.array([x for x in product(range(-3,4),repeat=5)if any(x)and next(i for i in x if i)!=-1 and next(i for i in x if i)>0])
arcs=[(0,0,0)]+[tuple(int(i==j)-int(i==k)for i in range(3))for j,k in permutations(range(3),2)]
loc=np.array([(1,*(int(i==j)for i in range(2)),*(int(i==k)for i in range(2)))for j,k in product(range(3),repeat=2)]+[(0,*a[:2],*b[:2])for a,b in product(arcs,repeat=2)])
def check(c):
 Q=gram(c);ss=(coef@Q*coef).sum(axis=1);z=coef[(ss>0)&(ss<=36)];n24=coef[ss==24]
 if min(ss)<0 or any((ss>0)&(ss<22)):return
 if any(t not in (0,2,4,6,8,24)for t in np.abs(n24@Q@n24.T).ravel()):return
 good=((np.abs(loc@z.T)<=1).all(axis=1))&((loc@coef[ss==0].T==0).all(axis=1))
 return good,n24,z,Q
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
T=sorted(t for t in tables()if t[0]!=8 or t[-1]in (10,11));Ctab=list(matrices())
# 18 support rows, 49 exterior rows, each encoding actual 7 field evaluations.
states=np.vstack((loc[:9],-loc[:9],loc[9:]))@V.T;N=len(states)
z0=np.fromfile(board,dtype='u1').reshape((-1,7)).astype(int)
cls=z0[:,0];nei=z0[:,1:];typed=states[cls];nt=states[nei]
K=(typed==0)&(abs(nt).sum(axis=1)==0)
G0=(0,1,2,3);G1=(0,4,5,6)
OK=(K[:,G0].sum(axis=1)<=1)&(K[:,G1].sum(axis=1)<=1)
for gr in (G0,G1):
 for u,v in combinations(gr,2):
  w=(typed[:,u]!=0)&(typed[:,v]!=0);key=((nt[:,:,u]!=0)&(nt[:,:,v]!=0)).sum(axis=1)
  OK &= ~w | ((key<=3)&(key>=2)&((K[:,gr].sum(axis=1)==0)|(key==3)))
OK0=OK
def solve(ix,price):
 c=sum(Ctab[ix],());oc,n24,u,Q=check(c)
 sc=np.r_[oc[:9],oc];OK=OK0&sc[cls]&sc[nei].all(axis=1)
 # all actual short combinations; remove impossible internal like-neighbors.
 L=states[:,0:1] # use actual parameter matrix (f,g1,g2,h1,h2)
 val=states[:,[0,1,2,4,5]]@u.T;cost=(u@Q*u).sum(axis=1)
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
 for a in range(7):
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
 for a,b in combinations(range(7),2):
  ang=int(V[a]@Q@V[b]); opt=[t for t in T if t[0]==abs(ang)]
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
assert len(z0)==12390 and sum(OK0)==9331 and len(Ctab)==37 and len(set(t[:5]for t in T))==23
prices={int(k):v for i in range(4)for k,v in json.loads((here/f'prices-{i}.json').read_text()).items()}
assert sorted(set(range(37))-set(prices))==[7,34,35,36] and len(prices)==33
for ix,p in sorted(prices.items()):print(ix,Ctab[ix],solve(ix,p),flush=True)
print('PASS 67 station types, 12390 six-neighbor rows to 9331, 37 cross types to at most 4',flush=True)
