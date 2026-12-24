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
def check():
 na,U,E=data()
 names=['T0','T1','D0','D1','E8','E6','x2','x3','x4','y0','y3','E7','U0','U1','z7','E9','zz9']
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
 L=lc({'G018':4,'o':-28294,'G014':F(-7,4),'G020':F(-7,4),'G024':F(-1,4),'G333':-1,'G335':F(-1,2)})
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
  for t in [100,110,115]:
   D['mass20_'+str(t)]=lc({'T0':2,'T1':2,'x2':1,'x3':1,'x4':1,'E8':1-2*t,'G020':F(t*t,2)})
  for t in [25]:
   D['mass24_'+str(t)]=lc({'T0':2,'T1':2,'y0':1,'y3':1,'E6':1-2*t,'G024':F(t*t,2)})
  # On real dimension 43, the degree-two zonal kernel is (43u²−1)/42.
  zz=lambda j:(43*F(j,13)**2-1)/42
  D['real20_1']=lc({'E8':1,'T0':2*zz(1),'T1':2*zz(1),'x2':zz(2),'x3':zz(3),'x4':zz(4)})
  t=45;D['m1845']=lc({'G018':F(t*t,2),'E9':1-2*t,'x4':1,'y3':1,'z7':1,'zz9':1})
  t=48;D['m2248']=ax(t*t,L,1,lc({'E7':1-2*t,'U0':4,'U1':4,'x2':1,'z7':1}))
  for f,k in [(F(1,2),3),(F(1,7),F(34,7))]:
   v=lc({'C028':F(7,86)-F(k,4300),'G028':F(k,4300),'T1':f/2150,'E6':F(16*99,17200*140),'E8':-F(16*70,17200*99)})
   for t in [85,90,170]:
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
  return D
 records=[]
 here=Path(__file__).resolve().parent if '__file__' in globals()else Path('.')
 for pth in [here/'prices-1.json',here/'prices-2.json']:
  for packed in json.loads(pth.read_text()):records.append(json.loads(zlib.decompress(base64.b64decode(packed))))
 expect=[None,0,3500,4000,4300,4450,4600,4800,5100,5500,6100]
 assert [r[0]for r in records]==expect and [r[1]for r in records]==[None]+expect[2:]+[7012]
 for a,b,n,mode,c,(pd,pe)in records:
  D=phys(a,b,n);v=zero
  for k,ss in pd.items():
   f=F(ss);assert f>=0;v=ax(1,v,f,D[k])
  for k,ss in pe.items():v=ax(1,v,F(ss),eq[k])
  if a is None:
   target=lc({'G018':-1,'o':F(c)});assert 14636<F(c)<14637
  else:
   assert n==7950 and F(c)==-1;target=sc(-1,one)
  assert v==target,(a,b,[i for i,(x,y)in enumerate(zip(v,target))if x!=y])
  print('PASS',a,b,'coordinates',len(v),'nonnegative prices',len(pd),'signed',len(pe),'constant',c)
 assert 8*7950-56588==7012
if __name__=='__main__':check()
