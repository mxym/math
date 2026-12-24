from fractions import Fraction as F
from functools import lru_cache
import gzip,json,hashlib,sys
from pathlib import Path
@lru_cache(None)
def cv(s):return F(s)
def vec(a):return tuple(cv(x) if x else F(0) for x in a)
def ax(a,x,b,y):return tuple(a*i+b*j for i,j in zip(x,y))
def sc(a,x):return tuple(a*i for i in x)
def read(path,h):
 z=gzip.open(path).read();assert hashlib.sha256(z).hexdigest()==h;return json.loads(z)
def rows(A,B):
 na={k:vec(v)for k,v in A["native"].items()};ie={k:vec(v)for k,v in A["ie"]}
 U=dict(ie);E={k:na[k]for k in ('G016','G026','G337')}
 for t in B:
  for k,G in [('i',U),('e',E)]:
   for ix,(lab,D,ww) in enumerate(t[k]):
    if lab[0]!='color':continue
    nm=str(lab)
    if nm not in G:
     G[nm]=tuple(sum(cv(a)*ie['atom'+s][j]for s,a in D.items())for j in range(138))
 return na,U,E
def rho(Q):
 if Q<=0:return F(0)
 # n=0 pays zero separately. For n>2Q min(...)/n<1/2, already attained by n=2.
 return max(F(min(n*(n-1)//2,Q),n)for n in range(1,2*Q+1))
@lru_cache(None)
def rhoStar(Q,dim,pv,jmax):
 if Q<=0:return F(0)
 def hf(n):
  d,r=divmod(n*pv,dim);L=dim*d*(d-1)//2+r*d
  return min(F(Q),F(n*(n-1),2)-F(L,jmax))/n
 return max(hf(n) for n in range(1,2*Q+1))
def data():
 dd=Path(sys.argv[1]) if len(sys.argv)>1 else Path('.')
 at=read(dd/'atlas.json.gz','a19e8033e417c81449f0d0143160f105bbb4c768786fd08c27a13b1da6556459')
 u=read(dd/'unres.json.gz','cb563fb07cb43c016c60f2c3f3e2d75d95b76b5f888318771b590254fe6668c7');return rows(at,u)

from itertools import chain
import base64,zlib
import runpy
kernels=runpy.run_path(str(Path(__file__).resolve().with_name('sphere.py')))['kernels']
from itertools import product
from collections import defaultdict
from functools import lru_cache
from fractions import Fraction as F
X=(2,0,0,0,0,0)
def Q(x):return sum(i*i for i in x)%7
def D(x,y):return sum(a*b for a,b in zip(x,y))%7
@lru_cache(None)
def reps():
 ys={'same+':X,'same-':tuple(-a%7 for a in X)}
 for y in product(range(7),repeat=6):
  if any(y[1:]) and Q(y)==4:ys.setdefault(D(X,y),y)
  if len(ys)==9:break
 assert len(ys)==9
 return ys
@lru_cache(None)
def scan(ix):
 y=reps()[ix];s={(0,0,0):1}
 for xk,yk in zip(X,y):
  w=defaultdict(int)
  for (z,a,b),num in s.items():
   for j in range(7):w[(z+j*j)%7,(a+xk*j)%7,(b+yk*j)%7]+=num
  s=w
 assert sum(s.values())==7**6
 return s
def anglephi(sig,level,v):
 odd=level%2
 def f(s):return 0 if odd and not s else (-1 if odd and s>3 else 1)*v[min(s,7-s)-odd]
 return {c:sum(n*f(a)*f(b) for (z,a,b),n in scan(c).items() if z==sig)for c in reps()}
def hg(t,k):
 if k==0:return F(1)
 if k==1:return F(t,18)
 if k==2:return (44*F(t,18)**2-1)/43
 raise ValueError(k)

def check():
 na,U,E=data()
 names=['T0','T1','D0','D1','E8','E6','x2','x3','x4','y0','y3','E7','U0','U1','z7','E9','zz9','a0','a1','a2','a3','a4','c3','c4']
 zero=(F(0),)*(138+len(names)); one=zero[:-1]+(F(1),)
 def lift(v):return v[:-1]+(F(0),)*len(names)+v[-1:]
 def lc(dic):
  w=zero
  for nm,c in dic.items():
   if nm=='o':v=one
   elif nm in names:v=tuple(F(i==137+names.index(nm))for i in range(len(zero)))
   else:v=lift(na[nm])
   w=ax(1,w,F(c),v)
  return w
 orig={k:lift(v)for k,v in U.items()};eq={k:lift(v)for k,v in E.items()}
 S=lc({'G020':F(7,2),'G024':F(1,2)});T=lc({'T0':1,'T1':1});R=lc({'G020':F(1,2)});Q=lc({'G024':F(1,2)})
 L=lc({'G018':4,'o':-28294,'G014':F(-7,4),'G020':F(-7,4),'G024':F(-1,4),'G333':-1,'G335':F(-1,2),'G337':F(1,2)})
 def phys(a,b,n):
  D=dict(orig)
  for nm in names:D['positive'+nm]=lc({nm:1})
  D['nativecp']=lc({'C028':F(21,2),'T0':-1})
  D['D02T']=lc({'T0':2,'D0':-1})
  D['D0cap']=lc({'C123':126,'o':-126*99,'D0':-1})
  D['D1cap']=lc({'G123':90,'C123':-90,'G014':-378,'D1':-1})
  D['priv24']=lc({'G024':75,'D1':1,'E6':-6})
  D['noA3']=lc({'zz9':-1})
  D['pt49T0']=lc({'C028':F(21,2),'T0':-1,'U0':-1})
  D['native22n']=lc({'G028':5,'C028':-5,'T1':-1,'U1':F(5,6)})
  sq,ns=kernels()
  for i,p in enumerate(sq):
   D['zonal20_'+str(i)]=lc({'E8':1,'T0':2,'T1':2*p[1],'x2':p[2],'x3':p[3],'x4':p[3]})
   D['z22/'+str(i)]=lc({'E7':1,'U0':4,'U1':4*p[1],'x2':p[3],'z7':p[0]})
  # 024 raw absolute product order 0,1,2,3 corresponds to normalized 0,3,1,2.
  # Row at index 3 in the original raw 024 scheme has the opposite radical orientation.
  for i,u in enumerate([1,0,3,2]):
   p=sq[u]
   D['zonal24_'+str(i)]=lc({'E6':1,'T0':2,'T1':2*p[1],'y0':p[0],'y3':p[2]})
  for i,p in enumerate([ns[0],ns[1],ns[3],ns[2]]):
   D['z18/'+str(i)]=lc({'E9':1,'x4':p[0],'z7':p[2],'zz9':p[2],'y3':p[3]})
  for t in [80,100,110,115,135,300]:
   D['mass20_'+str(t)]=lc({'T0':2,'T1':2,'x2':1,'x3':1,'x4':1,'E8':1-2*t,'G020':F(t*t,2)})
  for t in [20,25]:
   D['mass24_'+str(t)]=lc({'T0':2,'T1':2,'y0':1,'y3':1,'E6':1-2*t,'G024':F(t*t,2)})
  # On real dimension 43, the degree-two zonal kernel is (43u²−1)/42.
  zz=lambda j:(43*F(j,13)**2-1)/42
  D['real20_1']=lc({'E8':1,'T0':2*zz(1),'T1':2*zz(1),'x2':zz(2),'x3':zz(3),'x4':zz(4)})
  t=45;D['m1845']=lc({'G018':F(t*t,2),'E9':1-2*t,'x4':1,'y3':1,'z7':1,'zz9':1})
  t=48;D['m2248']=ax(t*t,L,1,lc({'E7':1-2*t,'U0':4,'U1':4,'x2':1,'z7':1}))
  for f,k in [(F(1,2),3),(F(1,7),F(34,7))]:
   v=lc({'C028':F(7,86)-F(k,4300),'G028':F(k,4300),'T1':f/2150,'E6':F(16*99,17200*140),'E8':-F(16*70,17200*99)})
   for t in [85,90,150,170]:
    A=F(437,396);D['geo'+str(f)+'_'+str(t)]=ax(1,v,1,lc({'G018':-(2*A*t-21)/(86*14),'o':A*t*t/14}))
  if a is not None:
   D['NH']=lc({'o':n,'G018':-1});D['SU']=ax(-1,S,b,one)
   for j in range(1,20):
    z=F(j,20);D['P'+str(j)]=ax(F(b,7),ax(7*z*z,R,(1-z)**2,Q),-1,T)
   D['newr']=lc({'E8':rhoStar(b,79,8,4),'D0':F(1,4),'D1':F(1,4),'T0':-1,'T1':-1})
   m=(8*n-56588-a)//2;D['L22high']=ax(-1,L,m,one);Umax=sc(min(F(max(0,m-1),2),F(5*m,12)),L)
   v=lc({'C028':F(7,86)-F(3,4300),'G028':F(3,4300),'T1':F(1,10750),'E6':F(16*99,17200*140),'E8':-F(16*70,17200*99)})
   v=ax(1,v,F(1,10750),Umax)
   for t in [85,90,95]:
    A=F(437,396);D['ux1_'+str(t)]=ax(1,v,1,lc({'G018':-(2*A*t-21)/(86*14),'o':A*t*t/14}))
  D['cross18max']=lc({'x4':-1,'y3':-1,'z7':-1})
  D['s38/38']=ax(38**2,L,1,lc({'E7':-38,'U0':152}))
  D['priv20']=lc({'G020':395,'D1':1,'E8':-8})
  D['s38/40']=ax(40**2,L,1,lc({'E7':38-80,'U0':152}))
  D['q12/15']=lc({'G024':F(225,2),'E6':12-30,'T0':24})
  D['q8star']=lc({'E6':8,'T0':16,'T1':-2})
  D['a4top/3/1/2']=lc({'G028':F(3,2),'C028':-F(3,2),'c4':1,'a4':-1,'T1':F(1,2)})
  D['reg20']=lc({'E8':104,'T0':-16,'T1':-2})
  # a0,a1,a2,a3,a4 below are all unordered distinct 018 line pairs.
  # c3,c4 are the respective subsets having the same projective residue.
  pm={0:'a0',1:'a1',2:'a2',3:'a3',4:'a4',6:'E6',7:'E7',8:'E8'}
  for t in [4500,4600,5200,5250]:D['PairLower/'+str(t)]=lc({j:2 for j in pm.values()}|{'G018':F(1-2*t,2),'o':t*t})
  D['cnMore']=lc({'C028':3,'T0':F(1,21),'U0':F(1,21),'c4':-1})
  D['a4top/34/7/1/7']=lc({'G028':F(17,7),'C028':-F(17,7),'c4':1,'a4':-1,'T1':F(1,7)})
  for lev,sig,w in [(0,0,(0,0,1,-1)),(0,0,(6,-1,-1,-1)),(1,3,(1,0,0)),(0,3,(0,0,1,-1)),(0,3,(0,1,-1,0)),(0,3,(6,-1,-1,-1)),(1,0,(0,1,1)),(1,3,(1,0,-1)),(2,0,(1,1,1,1))]:
   ph=anglephi(sig,lev,w)
   row={'G018':F(ph['same+'],2)}
   for t,j in pm.items():row[j]=2*hg(t,lev)*ph[t%7]
   for t,k in [(3,'same-'),(4,'same+')]:row['c'+str(t)]=2*hg(t,lev)*(ph[k]-ph[t])
   D['allz/'+str(lev)+'/'+str(sig)+'/'+str(list(w))]=lc(row)
  return D
 records=[]
 here=Path(__file__).resolve().parent if '__file__' in globals()else Path('.')
 packed=json.loads((here/'price.json').read_text())
 records=[json.loads(zlib.decompress(base64.b64decode(packed)))]
 for a,b,n,mode,c,(pd,pe)in records:
  D=phys(a,b,n);v=zero;assert 'G337' not in pe
  for k,ss in pd.items():
   f=F(ss);assert f>=0;v=ax(1,v,f,D[k])
  for k,ss in pe.items():v=ax(1,v,F(ss),eq[k])
  if a is None:
   assert mode=='min' and 12405 < -F(c) <12406;target=lc({'G337':1,'o':F(c)})
  else:
   assert n==7950 and F(c)==-1;target=sc(-1,one)
  assert v==target,(a,b,[i for i,(x,y)in enumerate(zip(v,target))if x!=y])
  print('PASS',a,b,'coordinates',len(v),'nonnegative prices',len(pd),'signed',len(pe),'constant',c)

if __name__=='__main__':check()
