#!/usr/bin/env python3
"""Recover all whole physical charge series on the rank-38 station chart.
Usage: python verify.py station-atlas.tar.gz. Add --control for the additional
independently enumerated reference-lattice control (no graph assumptions).
"""
import sys,tarfile,io,hashlib
from pathlib import Path
from math import lcm,gcd
CONTROL='--control' in sys.argv
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from math import comb
def conv(p,q,N):
 return [sum(p[j]*q[i-j]for j in range(i+1)if i-j<len(q)and j<len(p)) for i in range(N+1)]
@lru_cache(None)
def invrows(w):
 a,r=divmod(w,3);N=2*a;B=[]
 theta=[sum(1 for i in range(-10,11)for j in range(-10,11)if i*i+i*j+2*j*j==n)for n in range(N+1)]
 for k in range(N+1):
  j=a-k;p=[1]
  for _ in range(r):p=conv(p,theta,N)
  for i in range(1,N+1):
   e=3*a+4*j+(3*a-4*j if i%7==0 else 0)
   # generalized (1-q^i)^e
   x=[0]*(N+1);v=1
   for t in range(N//i+1):x[t*i]=v;v=v*(t-e)//(t+1)
   p=conv(p,x,N)
  B.append([0]*k+p[:N-k+1])
 rr=[]
 for i in range(N+1):
  vv=[0]*(N+1);vv[i]=1
  for j in range(i):
   for k in range(j+1):vv[k]-=B[j][i]*rr[j][k]
  rr.append(vv)
 return rr

@lru_cache(None)
def a8(k,N):
 d={(0,0):1}
 for i in range(9):
  t=defaultdict(int)
  for (s,n),mult in d.items():
   for z in range(-int((2*N)**.5)-2,int((2*N)**.5)+3):
    q=n+z*(z-1)//2
    if q<=N:t[s+z,q]+=mult
  d=t
 return tuple(d.get((k,n),0)for n in range(N+1))

def add(x,y,s=1):
 for k,v in y.items():x[k]+=s*v
 return x
def poly(c,n,h=0):
 # c=0 original, c=1 dual unscaled native y=sqrt7*dual root
 # harmonic of O(8)xO(44) along A8
 out=defaultdict(F)
 for a in range(5):
  mult=1 if a==0 else 2
  k=(7*a if c else 4*a)%9
  r=7 if c else 1
  u0=F(k*(9-k),9)
  du=r**2*u0-F(11*a*a,9)
  assert du.denominator==1
  for j,m in enumerate(a8(k,n//r)):
   t=r*(2*n)-int(du)-2*r*r*j
   if m==0 or t<(0 if CONTROL else 11*a) or (t-11*a)%2:continue
   if c and (9*t-11*a*a)%7:continue
   if not CONTROL and (a==0 and 0<t<14 or a==1 and t<21):continue
   u=r*r*(u0+2*j);v=F(t)-F(11*a*a,9)
   # norm selected 2n (original) or 14n (dual)
   assert u+v==2*n*r
   p=harm(h,u,v)
   out[c,a,t]+=m*mult*p
 return out

def harm(h,u,v):
 # monic in u^h (only u when perpendicular v=0)
 v2=F(1);p=F(0)
 for j in range(h+1):
  p+=v2 * (u**(h-j))*(v**j)
  v2*=-F((h-j)*(2*(h-j)+6),(j+1)*(2*(j+1)+42))
 return p

def rel(i,h):
 wt=26+2*h;a,r=divmod(wt,3);j=2*a-i;R=invrows(wt)
 fac=(-1)**((26+a-r)//2)*F(7)**(-6+2*(i-a)-h)
 d=defaultdict(F)
 for n,beta in enumerate(R[i]):
  if beta:add(d,poly(0,n,h),beta)
 for n,beta in enumerate(R[j]):
  if beta:add(d,poly(1,n,h),-beta*fac)
 # vacuum on both sides equals 1
 d[(0,0,0)]+=d.pop((1,0,0),0)
 return {k:v for k,v in d.items()if v}
def dump(d):
 print(' '.join(f'{str(v)}*{"C" if c else "G"}{a}{t:02d}' for (c,a,t),v in sorted(d.items())))

# Reconstruct five centered charge sectors out of split-harmonic theta series.
from math import isqrt
from functools import cache
import json,tarfile,io,base64,hashlib
if 'ATLAS' not in globals():ATLAS=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(ATLAS).hexdigest()=='106053d67cff76f826801be417bd8bd93917487cdc6b2d6438704e87d94995d5'
sbase=json.load(tarfile.open(fileobj=io.BytesIO(ATLAS)).extractfile('stable38.json'))
V={k:tuple(map(F,v)) for k,v in sbase['v'].items()};K=len(V['_o']);null=(F(0),)*K
D0=lambda key:V.get(key,null)
if CONTROL:null=(F(0),)
def addv(x,y,q=1):return tuple(a+q*b for a,b in zip(x,y))
def scal(u,v):return tuple(u*x for x in v)
def poss(a,t):return t>=11*abs(a) and (t-a)%2==0 and not (a==0 and 0<t<14) and not (abs(a)==1 and t<=19) and not (abs(a)==2 and t==24)
def sw(z,n):
 a,t,k=z;A,T,i=a+n,t+23*n*n+2*n*(7*k+2*a),k+3*n;j=(A+4)//9;return A-9*j,T-22*A*j+99*j*j,i+j
@cache
def orb(z):
 seq=[sw(z,n) for n in range(-12,13)];seq +=[(-a,t,-i) for a,t,i in seq];return min(seq,key=lambda z:(9*z[1]-11*z[0]**2,z))
@cache
def vv(a,t):return tuple(k for k in range(-isqrt(t),isqrt(t)+1) if 84*k*k+6*(4*k+2*a)**2+(3*k-9*a)**2<=84*t and all(poss(*sw((a,t,k),n)[:2]) for n in range(-4,5)))
@cache
def ok(z):
 for n in range(-5,6):
  a,t,k=sw(z,n)
  if not poss(a,t) or (t<100 and k not in vv(a,t)):return False
 return True
@cache
def rawref(c,a):
 nmax=100;r=7 if c else 1
 E8=[1]+[240*sum(d**3 for d in range(1,n+1) if n%d==0)for n in range(1,nmax+1)]
 phi=[sum(i*i+i*j+2*j*j==n for i in range(-15,16)for j in range(-15,16))for n in range(nmax+1)]
 es=E8 if c else [E8[n//7] if n%7==0 else 0 for n in range(nmax+1)]
 rest=[1]
 for f in [es]*4+[phi]*5:rest=conv(rest,f,nmax)
 tab=defaultdict(int)
 for p in range(-32,33):
  for q0 in range(-32,33):
   if (p+q0)%3:continue
   u,w=3*p,3*q0+7*a
   if c and ((2*u+w)%7 or (u+4*w)%7):continue
   num=2*(u*u+u*w+2*w*w)+11*a*a
   assert num%9==0
   cost=num//9
   for k,t in enumerate(rest):
    total=cost+2*r*k
    if total>100:break
    tab[total]+=t
 return tab
@cache
def chartrow(c,a,t):
 if CONTROL:return (rawref(c,a)[t],)
 if c and (9*t-11*a*a)%7:return null
 v=null
 for k in vv(a,t):
  z=orb((a,t,k))
  if not ok(z):continue
  if c:v=addv(v,V['nonneg'+str(('C',z))]);continue
  v=addv(v,V['nonneg'+str(('W',z))],344)
  if (9*t-11*a*a)%7==0:v=addv(v,V['nonneg'+str(('C',z))],-343)
 key=('C' if c else 'G')+'%d%02d'%(a,t)
 if key in V:assert v==V[key],(key,v,V[key])
 return v
@cache
def Bseries(w,n):
 a,r=divmod(w,3);B=[];th=[sum(i*i+i*j+2*j*j==t for i in range(-12,13) for j in range(-12,13)) for t in range(n+1)]
 for k in range(2*a+1):
  j=a-k;p=[1]
  for _ in range(r):p=conv(p,th,n)
  for b in range(1,n+1):
   e=3*a+4*j+(3*a-4*j if b%7==0 else 0);x=[0]*(n+1);v=1
   for t in range(n//b+1):x[t*b]=v;v=v*(t-e)//(t+1)
   p=conv(p,x,n)
  B.append(([0]*k+p)[:n+1]);assert B[-1][k]==1
 return B
@cache
def Tchart(c,n,h):
 v=null
 for key,k in poly(c,n,h).items():
  if k:v=addv(v,chartrow(*key),k)
 return v
@cache
def theta(w,n):
 h=(w-26)//2;a,r=divmod(w,3);R=invrows(w);beta=[]
 for i in range(2*a+1):
  v=null
  if i<=18:
   for j,c in enumerate(R[i]):
    if c:v=addv(v,Tchart(0,j,h),c)
  else:
   kk=2*a-i;sign=(-1)**((26+a-r)//2);fac=sign*F(7)**(-6+2*(i-a)-h)
   for j,c in enumerate(R[kk]):
    if c:v=addv(v,Tchart(1,j,h),fac*c)
  beta.append(v)
 bases=Bseries(w,n);H=[]
 for i in range(n+1):
  v=null
  for k,b in enumerate(beta):
   if bases[k][i]:v=addv(v,b,bases[k][i])
  H.append(v)
 return H
@cache
def lead(a,n):
 k=4*a%9;u=F(k*(9-k),9);return int(2*n-u+F(11*a*a,9))
def invert(M):
 n=len(M);A=[list(row)+[F(i==j) for j in range(n)] for i,row in enumerate(M)]
 for i in range(n):
  j=next(j for j in range(i,n) if A[j][i]);A[i],A[j]=A[j],A[i];d=A[i][i];A[i]=[u/d for u in A[i]]
  for j in range(n):
   if i!=j and A[j][i]:
    u=A[j][i];A[j]=[x-u*y for x,y in zip(A[j],A[i])]
 return [x[n:] for x in A]
def sector(nmax=25):
 H=[theta(26+2*h,nmax) for h in range(5)];D={};checks=0
 for n in range(19,nmax+1):
  rhs=[];ll=[];ks=[(0,a,lead(a,n)) for a in range(5)]
  for h in range(5):
   v=H[h][n];s=poly(0,n,h);ll.append([F(s.pop(k,0)) for k in ks])
   for k,m in s.items():
    if m:v=addv(v,D[k] if k in D else chartrow(*k),-m)
   rhs.append(v)
  A=invert(ll)
  for k,row in zip(ks,A):
   v=null
   for x,w in zip(row,rhs):v=addv(v,w,x)
   D[k]=v
   try:w=chartrow(*k)
   except KeyError:continue
   # On the terminal six face. Some equalities hold after imposing the
   # missing-family vanishings: leave unmatched rows visibly diagnosed.
   if CONTROL:assert v==w,k
   else:assert (v==w)==(k!=(0,4,60)),k
   checks+=v==w
 assert checks==(35 if CONTROL else 16)
 print('agreeing comparison coefficients',checks);
 return D

def primitive(x):
 d=lcm(*(z.denominator for z in x));y=[int(z*d) for z in x];g=gcd(*y);s=1 if next(z for z in y if z)>0 else -1
 return tuple(s*z//g for z in y)
def termcheck(D):
 N=sbase['basis'];goal=D[0,1,49];gg=tuple(int(q*5) for q in goal);assert all(5*q==z for q,z in zip(goal,gg))
 want=(91218110544,-2784680,-2532528,-2855888,0,49192,3178904,572072,-54008,1619208,992784,-667360,-49192,48947416,0,-481944,0,0,0,0,0);assert gg==want
 print('5 G149 coefficients',gg)
 rr=primitive(addv(D[0,4,60],chartrow(0,4,60),-1));print('G460 compatibility',list(zip(N,rr)))
 wt=[('_o',11104768038), ('U016',-23950280),('U018',-46318416),('U020',-6367836),('U024',334100),('U026',-7003636),('U121',-115409712),('U125',-5763736),('U127',-6663056),('U226',-59085464),('U228',20784808),('U230',-172800),('U337',6001336),('W014',-139516818),('W123',13228817),('C222',38970540),('C339',92015),('compat(-4, 46, -1)',155925),('compat(-4, 60, -1)',-31185),('compat(-4, 60, 0)',-10395)]
 # Native C014=0 on the terminal face; assert the primitive projected row.
 vs=tuple(F(rr[i]) if k!='C014' else F(0) for i,k in enumerate(N));wantv=tuple(dict(wt).get(k,0) for k in N);assert primitive(vs)==wantv
 # Exact upper dual only on the specified terminal six face, with C014=0.
 tags=['compat(-2, 22, 0)','compat(-1, 23, -1)',"('u', (0, 16))",'mark((2, 36), -2)',"nonneg('W', (-2, 32, -1))","nonneg('C', (-4, 46, -1))","nonneg('C', (-4, 46, 0))","nonneg('C', (-2, 36, -1))",'S','444','n14_414']
 nums=[2455394581080,408950375064,1282338605376,1603916160,53844681528,145568830869,30706740603,105339090780,208515114536,5010608368]
 z=goal
 for key,a in zip(tags,list(F(k,2018041) for k in nums)+[F(2816981512401,86775763)]):
  assert key in sbase['i'] and a>0;z=addv(z,V[key],a)
 gone={'U018','U024','U026','U121','U228','U230','C014'}
 assert z[0]==F(1582819310032868502,86775763) and all(not v or k in gone for k,v in zip(N[1:],z[1:]))
 print('terminal six physical G149 upper',z[0],int(z[0]))

@cache
def beta_primal(w):
 h=(w-26)//2;a,r=divmod(w,3);R=invrows(w);beta=[]
 for i in range(2*a+1):
  v=null
  if i<=18:
   for j,c in enumerate(R[i]):
    if c:v=addv(v,Tchart(0,j,h),c)
  else:
   kk=2*a-i;fac=(-1)**((26+a-r)//2)*F(7)**(-6+2*(i-a)-h)
   for j,c in enumerate(R[kk]):
    if c:v=addv(v,Tchart(1,j,h),fac*c)
  beta.append(v)
 return beta
def dualtheta(w,n):
 h=(w-26)//2;a,r=divmod(w,3);be=beta_primal(w);B=Bseries(w,n);out=[null for i in range(n+1)]
 for i,b in enumerate(be):
  fac=(-1)**((26+a-r)//2)*F(7)**(-6+2*(i-a)-h)
  j=2*a-i
  for n0 in range(n+1):
   if B[j][n0]:out[n0]=addv(out[n0],b,B[j][n0]/fac)
 return out
def sector2(nmax=23):
 H=[dualtheta(26+2*h,nmax) for h in range(5)];D={};eq=[];eqkeys=[];ag=[];ct=0
 for n in range(nmax+1):
  rhs=[];ll=[];ks=[]
  for a in range(5):
   k=7*a%9;u=49*F(k*(9-k),9);t=14*n-u+F(11*a*a,9);assert t.denominator==1;ks.append((1,a,int(t)))
  for h in range(5):
   v=H[h][n];s=poly(1,n,h);le=[]
   for (_,a,t) in ks:
    k=7*a%9;u=49*F(k*(9-k),9);lead=(1 if a==0 else 2)*comb(9,k)*harm(h,u,14*n-u);f=s.pop((1,a,t),0)
    assert f==lead or f==0
    le.append(lead)
   ll.append(le)
   for k,m in s.items():
    if m:v=addv(v,D[k],-m)
   rhs.append(v)
  for k,row in zip(ks,invert(ll)):
   v=null
   for a,w in zip(row,rhs):v=addv(v,w,a)
   D[k]=v;_,a,t=k
   if t<0 or t<11*a and not CONTROL or (a==0 and 0<t<14) and not CONTROL:
    if any(v):eq.append(v);eqkeys.append((a,t,'forbid'))
    continue
   if CONTROL:
    if t<=100:assert v==(rawref(1,a)[t],),(a,t,v,rawref(1,a)[t]);ct+=1
   elif t<=70:
    try:w=chartrow(1,a,t)
    except KeyError:continue
    if v==w:ag.append((a,t))
    else:eq.append(addv(v,w,-1));eqkeys.append((a,t,'chart'))
 if CONTROL:print('dual direct controls',ct)
 else:
  import sympy as sp
  MM=sp.Matrix(eq);print('DUAL agreements',ag,flush=True);print('DUAL unmatched',eqkeys,'rank',MM.rank(),flush=True)
  inds=MM.T.rref()[1];print('INDEPENDENTS',[(eqkeys[i],primitive(eq[i])) for i in inds],flush=True)
  old=sector();zz=addv(old[0,4,60],chartrow(0,4,60),-1)
  print('G460 rank with',sp.Matrix(eq+[zz]).rank(), 'of',MM.rank(),flush=True)
 return D,eq,eqkeys


CERT=[[["C014"],"38028451619136470698197282849/3321791442328211274209690",[["compat(-4, 46, -1)","32191275598647456352629348/332179144232821127420969"],["mark((3, 53), 1)","41920278727979478683/332179144232821127420969"],["n16","2946246833015630211221783/9301016038518991567787132"],["lift","461779134150284621982870/332179144232821127420969"],["nonneg('W', (-4, 44, 2))","2357930624310990125449438122/11626270048148739459733915"],["nonneg('W', (-4, 50, 0))","6327462108219680568125304/81383890337041176218137405"],["nonneg('W', (-4, 50, 2))","149393355948984243452633640/16276778067408235243627481"],["nonneg('W', (-4, 52, -1))","12687038870034534159427614/2325254009629747891946783"],["nonneg('W', (-3, 35, 1))","95996760210152542506543426/11626270048148739459733915"],["nonneg('W', (-3, 37, -1))","701090727443725496523930108/11626270048148739459733915"],["nonneg('W', (-3, 41, -1))","152577667497073573505283786/11626270048148739459733915"],["nonneg('W', (-3, 43, -1))","12809671132254057971000982/11626270048148739459733915"],["nonneg('W', (-3, 45, -1))","6892686146111169612531312/11626270048148739459733915"],["nonneg('W', (-1, 29, -1))","69370035488452090803249432/11626270048148739459733915"],["nonneg('W', (-1, 31, -1))","2654890542969097344707268/332179144232821127420969"],["nonneg('C', (-2, 36, -1))","858480185247899394278736/1660895721164105637104845"],["n14_414","197263620957574456835623/332179144232821127420969"],["C14neg","5092626063984916554355073/47454163461831589631567"],["simpleC460-6897","405106766405945769764/237270817309157948157835"],["Fricke","-405106766405945769764/1569546456500079827064078525"]]],[["C014","U018","U026"],"149749293268936774554/21332111640074249",[["compat(-4, 46, -1)","1579462460102690460/21332111640074249"],["mark((2, 36), -2)","428863941548886/3047444520010607"],["mark((0, 42), 1)","479809196946/3047444520010607"],["mark((3, 53), 1)","33149141530611/42664223280148498"],["n16","123321209855376/211209026139349"],["lift","33109171006805328/149324781480519743"],["nonneg('W', (-4, 44, -1))","564463581983244108/21332111640074249"],["nonneg('W', (-3, 33, 0))","836709343938872820/149324781480519743"],["nonneg('W', (-3, 35, 1))","83803659166337236632/12692606425844178155"],["nonneg('W', (-2, 32, -1))","1168745583928446612/106660558200371245"],["nonneg('W', (-1, 29, -1))","568782194435540712/149324781480519743"],["nonneg('W', (-1, 31, -1))","597976560441830988/149324781480519743"],["nonneg('C', (-2, 22, 0))","290391900853518234/21332111640074249"],["nonneg('C', (-2, 36, -1))","32819624537544009/21332111640074249"],["n14_414","5316790251889404/3047444520010607"],["C14neg","150896836735110849/6094889040021214"],["simpleC460-6897","22087483835930/3047444520010607"],["Fricke","-4417496767186/4031769099974033061"],["U018","-7047064087093930260/149324781480519743"],["U026","-118604602637785680/149324781480519743"]]]]
# Uses exact fractions only. Domain: the fixed verified native rank-38 chart and native C460 Fricke equality.
o=V['_o'];c460=chartrow(1,4,60);c446=chartrow(1,4,46)
simple=addv(addv(addv(c460,V['C339'],-36),c446,-42),V['C222'],253)
eqn=addv(scal(F(1,10192),addv(scal(11,dualtheta(28,23)[6]),dualtheta(26,23)[6],168)),c460,-1)
rows=dict(V);rows['Fricke']=tuple(map(F,primitive(eqn)));rows['simpleC460-6897']=addv(simple,o,-6897)
for banned,bound,items in CERT:
 acc=c446
 for name,val in items:
  w=F(val);assert name in ('Fricke',*banned) or (w>0 and (name in sbase['i'] or name=='simpleC460-6897'))
  acc=addv(acc,rows[name],w)
 assert acc==scal(F(bound),o),(banned,acc,bound)
 print('rank38 native C446 upper',banned,bound,'integer floor',int(F(bound)),flush=True)
