from importlib.util import spec_from_file_location as sp,module_from_spec as mod
from pathlib import Path
import sys
P=Path(sys.argv[1])
def load(n,p):
 s=sp(n,p);m=mod(s);s.loader.exec_module(m);return m
m=load('prior',P/'verify.py'); r=load('rad',Path(sys.argv[2])/'verify.py')
import inspect
z=inspect.getsource(r.orient).replace('32**','64**');exec(z,r.__dict__)
def make33():
 raw=list(r.uns(33,[0,0,0,0,0,33]));U=[];seen=set()
 for f in raw:
  li=[0]*24
  for v,c in f:li[r.PR.index(v)]=c
  t=tuple(li)
  if t in seen:continue
  orb={r.rotindex(t,j)for j in r.rot};seen.update(orb);U.append(min(orb))
 print('unor',len(raw),len(U),flush=True);bb=r.orient(U,m.db()['scalar']);print('boardcount',len(bb),flush=True);return bb


import numpy as np,json,base64,zlib
from collections import Counter
import inspect
src=inspect.getsource(m.data).replace('def data(board,aug=False,cond=None):','def raw(board,aug=False,cond=None):').replace('return E,r,K,d,meq','return E,r,K,d,meq,Q');exec(src,m.__dict__)
from math import isqrt
def amin(a,b):return max(0,a,-b)
def matreg(n,k,S=32):
 good={}
 def add(e,a,b):
  if e not in good:good[e]=[a,b]
  else:good[e]=[min(a,good[e][0]),max(b,good[e][1])]
 r=n-k-1;l0=27+n;best=-1;witness=None
 for e in range(n*l0//18+1):
  j=2*e//n;ml=(2*j+1)*2*e-n*j*(j+1)
  H=14*n-2*e;j=H//(99-n);sh=(2*j+1)*H-(99-n)*j*(j+1)
  mh=min((2*(2*l0-63)*9*e+n*l0*(63-l0))//81,((l0-36)*2*e+4*l0*n)//9,12*n-2*e+2*n*n-sh)
  if ml>mh:continue
  for u in range(max(0,2*e*S//n,isqrt(ml*S*S//n)),l0*S//9+1):
   v=u+1
   hi=min(mh,n*v*v//(S*S));hi-=hi%2
   if ml>hi:continue
   l1=4*k*S-v;h1=4*k*S-u
   l2=max(0,(2*e-16*k)*S*S-v*v);h2=(2*e-16*k)*S*S-u*u
   if l2>h2:continue
   V=r*h2-amin(l1,h1)**2
   if V<0:continue
   p0=12*r*S*S-S*l1-l2
   if p0<0:continue
   pp=[l1*l2,h1*l2,l1*h2,h1*h2];pm=min(pp);px=max(pp)
   for t in range(e//3+1):
    l3=(6*t+64*k)*S**3-v**3;h3=(6*t+64*k)*S**3-u**3
    mx=(3*hi-4*e-6*t-256*k)*S**4-u**4
    g1=amin(12*S*S*l1-S*h2-h3,12*S*S*h1-S*l2-l3)
    if not p0 and g1:continue
    mx=min(mx,12*S*S*h2-S*l3+(-(g1*g1//p0) if p0 else 0))
    D=r*mx-l2*l2;R=amin(r*l3-px,r*h3-pm)
    if D<0 or V*D<R*R:continue
    # additionally preserve the scalar localizing minors for x+4 and 3-x
    if (3*S*r-l1)*(3*S*h2-l3)<amin(3*S*l1-h2,3*S*h1-l2)**2:continue
    if (4*S*r+h1)*(4*S*h2+h3)<amin(4*S*l1+l2,4*S*h1+h2)**2:continue
    # Fourth moment test at the upper degree squared sum gives existence at this e (relax to all m geometrically possible).
    add(e,ml,hi);break
 return good

def ext(board,size,ank=(0,0),kdim=6,aug=True):
 E,b,K,d,ne,Q=m.raw(board,aug);N=np.array([a[2]for a in board],dtype=np.int16);l=len(N)
 e,ell=ank
 # For n=35, p is the unique s site; z is a distinct zero-residue site of energy fourteen.
 t=1 if size==35 else 2;wz=1
 BB=[];KK=[];JJ=[];ZZ=[]
 for cc in range(2+wz): # 0 carry original, 1 outside zero recolored as P, 2 outside zero recolored as Z
  for j in range(t+1-(cc==1)):
   for z in range(1+wz-int(cc==2)):
    yes=(K==0) if cc else np.ones(len(K),dtype=bool);yes&=d+j+z<=14
    if size==36:
     if cc==0 and j==1:yes&=K!=0
     if cc==1:yes&=(j==e)&(d+j+z==14-ell)
    p=np.flatnonzero(yes)
    if len(p):
     BB.extend(p);KK.extend([cc]*len(p));JJ.extend([j]*len(p));ZZ.extend([z]*len(p))
 if not BB:return None
 bb=np.array(BB);cc=np.array(KK,np.int16);j=np.array(JJ,np.int16);z=np.array(ZZ,np.int16);d=d[bb];Q=Q[:,bb];K=K[bb];E=E[:,bb];ex=cc==1;ez=cc==2;S=(K!=0)|(cc!=0);ds=d+j+z;eq=[];be=[];ie=[];bi=[]
 def add(row,v):eq.append(row);be.append(v)
 add(ex,t);add(j,14*t);add(j*(j-1)+ex*j,2*t*(t-1))
 for i,n in enumerate(N):add((K==i+1)*j-ex*Q[i],0);add(Q[i]*j+ex*Q[i],2*t*n)
 if wz:
  add(ez,1);add(z,14);add(j*z+ex*z,2*t);add(ex*z-ez*j,0)
  for i,n in enumerate(N):add((K==i+1)*z-ez*Q[i],0);add(Q[i]*z+ez*Q[i],2*n)
 if size==36:add((~S)&(j==2),ell)
 el=S*ds;M=S*ds**2;opts=matreg(size,kdim,8);es=sorted(opts);ie.extend([el,-el]);bi.extend([2*min(es),-2*max(es)])
 # valid outward convex moment constraints, using small integer slope probes over complete admissible envelopes
 for slope in list(range(0,70,4))+[20,22,26,30]:
  vals=[2*opts[p][0]-slope*2*p for p in es];hi=[2*opts[p][1]-slope*2*p for p in es]
  ie.extend([2*M-slope*el,slope*el-2*M]);bi.extend([min(vals),-max(hi)])
 if size==35 and kdim==7:
  # at 35 real sites with 7 modes, e<=119 and T<=e-114; a site of internal degree d needs max(0,d-7) all-internal matched pairs
  ie.extend([el,3*el-2*S*np.maximum(ds-7,0)]);bi.extend([228,684])
 # Universal lower bound on signed physical edge costs for mixed lines; complete core triangles are corrected together.
 # Distinguish the unique zero-residue s station (energy zero) from the zero-residue station of energy fourteen.
 colors=[(i,j,6)for i,j,_ in board]+[(0,0,0),(0,0,14)]
 sig=np.array([[ -(a+b)//2 + ((p*q+r*s+(a+b)//2)%7)for q,s,b in colors]for p,r,a in colors],np.int16)
 # 2 times sum of rounded minimum physical Kij on all core edges
 typ=np.where(K>0,K-1,np.where(ez,l+1,l));Qfull=np.vstack((Q,j[None,:],z[None,:]));base=np.sum(sig[typ].T*Qfull,axis=0);e2=S*base
 energy=np.array([j[2]for j in colors],np.int16);delta=(base+4*energy[typ]);assert np.all(delta[S]%7==0)
 # for any inside edge i,j, Δ_i+Δ_j is a genuine charge-two field of squared norm at least28. Its squared norm is 36+e_i+e_j+2Kij; this lowers the mixed bound by at most one modulus.
 raw=np.array([[ -(a+b)//2-4 + ((p*q+r*s+(a+b)//2+4)%7)for q,s,b in colors]for p,r,a in colors],np.int16)
 eligible=((sig-raw)//7);nd=np.sum(eligible[typ].T*Qfull,axis=0)
 dem=np.maximum(delta//7,0)*S;pet=(dem+1)//2
 impossible=S&(dem>nd)
 # also a centre with d neighbors in S needs max(0,d-7) internal triangles. At most d//2 can be fully within.
 pet=np.maximum(pet,S*np.maximum(ds-7,0));impossible|=S&(pet>ds//2)
 ie.append(3*el-2*pet);bi.append(684)
 ie.append(-impossible.astype(np.int16));bi.append(0)
 # In a fully internal triple the true sum costs at least (cmin−sum energies)/2.
 from itertools import combinations_with_replacement as cwr
 need=0
 for triple in cwr(range(l+2),3):
  if triple.count(l)>t or triple.count(l+1)>1:continue
  a1,a2,a3=triple;p0=sum(colors[i][0]for i in triple);q0=sum(colors[i][1]for i in triple)
  em=sum(colors[i][2]for i in triple);rr=(p0*p0+q0*q0)%7;cmin={0:0,1:-6,2:2,3:10,4:4,5:12,6:6}[rr]
  need=max(need,sig[a1,a2]+sig[a2,a3]+sig[a3,a1]+(em-cmin)//2)
 # AK=-4K gives sum_{undirected edges} Kij=-2E. T≤e−114.
 if size==35 and kdim==7:
  print('need',need,flush=True)
  ie.extend([int(need)*el-e2]);bi.extend([228*int(need)+848])
 EE=np.vstack([E[:ne],eq,E[ne:],ie]);v=np.r_[b[:ne],be,b[ne:],bi].astype(np.int64)
 return EE,v,ne+len(eq),int(len(bb))


PRICE=json.loads(zlib.decompress(base64.b64decode('eNrNV21uLTcI3Ut+z0gGjLG7laespOreyzl45s7Nk/Kjldooiq+NMWB8+Jg/P0TXxx+/zj76cY7VjnPZcUprcpwT02jjXrtvotg4IlcafuRenhKtlY9N6JHESKEix4KIkRJ0DAyaYvK/e4rqvRYy16aMebjUhuTSki5YjNSgudC1tmglzyi+PHaqYtEVV8E2VkIb0vKAbggEp5jXTHhJ8sBqgSkme8lzEzdpfYtKKbm2mRtphx04AIM0HXB2uKnk44Bjw3ppuzXDPRK6Z6d4Mk1YGrEtge9IabonN8+9JUkZ+uSBNIUD0zaDIroVb6ZcOsTDdXoJWm9crz0O8uBq3/xpPmz7kX95jddCuhUy4/P4EGsAfZgm/Rh4wxmGeSdcWnNSsRJtx1Stw1hcgJ8v8onAsRaHpfsXHAqwrXSeOnyc0M0DQBWd7MnhOJaYz6dLa6gTg9WqjlFIK4kzf51x4gfeDXCjNHVEQsoeHU+tOE2cJRfDTdZFLk5YNYBGvLAt4tILQ953rBWgoELmFlEXpWjepEvxUy3FkESpVGLRtpBSByUjZzb7LQ3gY9Aa0CkuG3MCHL921UhL1YbY5PJ14rVLqU5r03c6oCIoCUImrw/7Ayb39dy1ChQ76Pj2ZL+3vgNbPstXUuagnxAGw95iom8kL8aBIA7EJtJViCOjhAcgsH9mD3i2T0GUeB9w6v6pA5JQHofptBpON5SFhYcU7atdI/mQU9MES4REZnNLiA6+H7LflDaRu3Pwkae71KOODDW8oONh7h3SpITGSqGRuVZRYzjA7ETeusZoDkBybguZuhM+g0jSBTxIjUyjYqxboARqwABqOKD8JZSJ48X8uUfcoc8GtDsSibpTWUwWFNytKbDbBeob6LVbnG88yl1yylCmY9qlL4towhZDhXUXPHA+cW+t34vTXWFRQ70YA7iXKqvPuUGsozjFRAxn1sQ7u7H8z7fpU+BW4oGjJJkpIWW0OFjuQRGN9T7XCWQFptOXsMBDaUdOSeTIl/lL5D+PCcuiJfJWIP6/KuVVRdJ/WUIYlVrVqe3Oy6/JHlWVxQB0zHvC2LPrQROGedW5DAYSuSCIsttBhsZboADBo9jP5dopF5UGKSJ32NkdSNq0I8VijhN5OracLHFsq5AhOyd6JW/0HNqYbXt1Z6wP+bS6WyaWErAZKFOqRQv2aGz0jK0du7W2l8zaxCokuMYWS02Cro8HqJOSSINcKnHcljKmbC27b4q7JlWwjl2EO2vQ2l3hY5PVkRWPM307cG/iEW1EeZ/Fi8lDKubb5hLGGnPIvcsud66LAw3n68C1+R2wgIavNP8RFak/zZCxWypVYt+A/RGZRDWYDQXlocbky05aWZDHnDWQbUpCN5G7h5Ec0ZN3orjXIGzMCkDIOChBWUwYVfQuq4ETBDY2NDu/ISr7tslECdw/9opKjpHCAiW0g8YhCEkmrj16ZwXJF9TeaBBTOEKm8ZtjMqHy24aZudZtjvckkJjBGWH5q+pRYyfsY7BJZQGdi7jkbkN3ZA3O01kVjLWodsn5xhP8uJlXz9Yu07axNGsbQUGlsi6U3475rH1/UTK4eqMPG4tjfVQxoz3nsZyfPLxGY86AqkU/GF/xMX+KLC02qzlGI2CMoHrlqCzY2eFFvM+DEquHbkxlMqu3ZHZhs/iYP0T+iyqURfC3ePjPgnA900d6K6oKZS4cn3/9DUxKDZc=')))
def final():
 bb=make33();assert len(bb)==134 and sorted(map(int,PRICE))==list(range(129,134))
 for key,p in PRICE.items():
  M,v,ne,n=ext(bb[int(key)],35,(0,0),7);w=np.array(p,dtype=np.int64)
  assert np.max(abs(w))*len(w)*max(int(abs(M).max()),int(abs(v).max()))<2**62
  assert np.min(w[ne:])>=0 and np.max(w@M)<=0 and w@v>0
  print('verified',key,M.shape,int(w@v),flush=True)
 print('PASS: no seven-dimensional native E212/C198 frame')
if __name__=='__main__':final()
