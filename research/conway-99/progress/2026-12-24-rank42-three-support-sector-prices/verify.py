"""Regenerate named-sector lower bounds for rank 42, unit support within {026,228,230}.
Usage: python verify.py rank42-one-fano-rich.tar.gz # Python 3.10+, NumPy, SymPy
The pinned public archive supplies source code only; its old selected face is not assumed.
No linear programming library or floating-point feasibility decision is used.
"""
import sys,io,tarfile,base64,types
from pathlib import Path
from fractions import Fraction as F
f=types.ModuleType('flint');f.fmpq_mat=None;sys.modules['flint']=f
import hashlib
b=Path(sys.argv[1]).read_bytes();assert hashlib.sha256(b).hexdigest()=='7f02f4e96647a2794fee89326a8fa68d013add64c80161d0d456faf27cbd895b';archive=tarfile.open(fileobj=io.BytesIO(b))
def source(f):return archive.extractfile(next(n for n in archive.getnames()if n.endswith('/'+f))).read().decode()
for fn in ('short_shell_moments','higher_moments'):
 mod=types.ModuleType(fn);sys.modules[fn]=mod;mod.__file__='/tmp/'+fn+'.py';exec(source(fn+'.py').split('if __name__')[0],mod.__dict__)
from higher_moments import projections,SHIFTS,GRAM,dot,times

from itertools import product
from collections import Counter
from fractions import Fraction as F
import json
Z={};exec(source('hoff-source.py').split('def main():')[0],Z)
Z['illegal']={(0,16),(0,18),(0,20),(0,24),(1,21),(1,25),(1,27),(2,26),(3,37)}
from functools import lru_cache
basic=Z['basic'];harm=lru_cache(None)(Z['harmonic'])
def anti(x):return min(x,tuple((-r)%7 for r in x))
G=[((i,j),((-t*j)%7,(t*i)%7)) for i,j in product(range(7),repeat=2) if (i*i+j*j)%7==1 for t in (1,-1)]
def phase(w,scale,g,a):
 x=tuple((w[i]+5*w[i+1])*pow(scale,-1,7)%7 for i in (0,2))
 y=tuple(v%7 for v in times(g,x));return y if a else anti(y)
S=[None,*SHIFTS]
P={(sh,n):{at:W for at,W in projections(sh,n).items() if basic(*at)}for sh in S for n in (1,2,3)}
def N(n,sh,g,h,k):
 row=Counter();scale=1 if sh is None else 3;v2=9*dot(h,times(GRAM,h))
 for (a,t),ww in P[sh,n].items():
  for w in ww:
   x=3*dot(w,h)//scale
   z=harm(k,x,v2,2*n)
   if z:row[a,t,phase(w,scale,g,a)]+=(1+(a!=0))*z
 return row
def sub(z,x,f=1):
 z=z.copy()
 for k,w in x.items():z[k]+=f*w
 return z
H=[tuple(int(i==j)for i in range(4))for j in range(4)]
H+= [(1,2,3,1),(1,-1,1,-2),(2,-1,1,2),(0,1,0,1),(1,0,1,0),(1,1,-1,-1)]
O=[]
for k in (2,4,6,8,10,14):
 for sh,g,h in product(S,G,H):
  a,b,c=[N(n,sh,g,h,k)for n in (1,2,3)]
  if k==2: O.extend([sub(b,a,48),sub(c,a,195804)])
  else:
   u,v={4:(151740,192),6:(-99180,-552),8:(50220,432),10:(-22140,-312),14:(-2700,-72)}[k]
   O.append(sub(sub(c,a,-u),b,-v))
 print('harm',k,len(O),flush=True)

from collections import defaultdict
import numpy as np,math
K=sorted(set().union(*(set(r)for r in O)))
orb=defaultdict(list);[orb[(a,k)].append((a,k,ph))for a,k,ph in K];K2=[at for group in orb.values() for at in group[:-1]];last={at:group[-1]for group in orb.values() for at in group};m=len(K2);print('DIMS',m,flush=True)
q=1000003;bs={};L=[]
for r in O:
 a=[r[at]-r[last[at]]for at in K2];g=math.gcd(*a)
 if not g:continue
 a=[x//g for x in a];v=np.array([x%q for x in a],dtype=np.int64)
 for j in sorted(bs):
  if v[j]:v=(v-int(v[j])*bs[j])%q
 nz=np.flatnonzero(v)
 if not len(nz):continue
 j=int(nz[0]);bs[j]=v*pow(int(v[j]),-1,q)%q;L.append(a)
print('RANKMOD',len(L),flush=True)


assert len(O)==4480 and len(orb)==51 and len(K)==292 and m==241 and len(L)==233
# Upper bound dimension of the deviation kernel on the subface with no 335/444.
idx={k:j for j,k in enumerate(K2)}
for k in K:
 if k[:2] not in [(3,35),(4,44)]:continue
 v=np.zeros(m,dtype=np.int64)
 if k in idx:v[idx[k]]=1
 else:
  for t in orb[k[:2]][:-1]:v[idx[t]]=-1
 for j in sorted(bs):
  if v[j]:v=(v-int(v[j])*bs[j])%q
 nz=np.flatnonzero(v)
 if len(nz):
  j=int(nz[0]);bs[j]=v*pow(int(v[j]),-1,q)%q
assert len(bs)==240
# One primitive exact solution. Lexicographic order among canonical coordinates within a shell.
mult={(0,22):-1,(0,30):11,(0,32):44,(0,36):-44,(3,33):-1,(3,41):11,(3,43):44,(3,47):-44}
C={k:0 for k in K}
for at,b in mult.items():
 for s,k in zip(([1,-1,-1,1] if at[0]==0 else [1,-1,-1,1,1,-1,-1,1]),orb[at],strict=True):C[k]=b*s
assert all(sum(C[k] for k in grp)==0 for grp in orb.values())
assert all(sum(v*C[k] for k,v in row.items())==0 for row in O)
print('rank 240/241, all 4480 complete exact physical identities match the nonzero direction')

assert len(L)==233
spaceK=K;spaceOrb=orb;spaceOrder=K2;spaceL=L
import sys,io,tarfile,base64,types
from pathlib import Path
from fractions import Fraction as F
import sympy as sm
f=types.ModuleType('flint');f.fmpq_mat=None;sys.modules['flint']=f
import hashlib
b=Path(sys.argv[1]).read_bytes();assert hashlib.sha256(b).hexdigest()=='7f02f4e96647a2794fee89326a8fa68d013add64c80161d0d456faf27cbd895b';archive=tarfile.open(fileobj=io.BytesIO(b))
def source(f):return archive.extractfile(next(n for n in archive.getnames()if n.endswith('/'+f))).read().decode()
for fn in ('short_shell_moments','higher_moments'):
 mod=types.ModuleType(fn);sys.modules[fn]=mod;mod.__file__='/tmp/'+fn+'.py';exec(source(fn+'.py').split('if __name__')[0],mod.__dict__)
S={};s=source('hoff-source.py').split('def main():')[0]
exec(s,S);S['illegal']={(0,16),(0,18),(0,20),(0,24),(1,21),(1,25),(1,27),(2,26),(3,37)}
from collections import Counter
from itertools import product
from math import gcd
K=sorted(set().union(*(S['projections'](sh,n)for sh in [None,*S['SHIFTS']]for n in (1,2,3)),*S['rows']()));K=[at for at in K if S['basic'](*at)]
R=[];tags=[]
def put(row,b=0,tag=''):
 v=[int(row.get(k,0))for k in K]+[-b];gg=gcd(*v)
 if gg:R.append([int(i//gg)for i in v]);tags.append(tag)
for i,ro in enumerate(S['rows']()):
 r=ro.copy()
 for t,s,m in [((1,25),(0,16),8),((1,27),(0,18),9),((1,27),(2,26),2),((0,26),(1,21),8)]:r[s]=r.get(s,0)-m*r.get(t,0)
 put(r,0,('raw',i))
for at,n in [((0,0),1)]:put({at:1},n,('stock',at))
put({(3,33):2,(2,22):-2,(1,23):-2,(3,35):-1,(4,44):-1,(0,14):2},-97,('joint',0))
H=[tuple(int(i==j)for i in range(4))for j in range(4)]+[(1,2,3,1),(1,-1,1,-2),(2,-1,1,2),(0,1,0,1),(1,0,1,0),(1,1,-1,-1)]
for sh in [None,*S['SHIFTS']]:
 WT=[S['projections'](sh,i) for i in (1,2,3)]
 sc=1 if sh is None else 3
 for h in H:

  z2=9*S['dot'](h,S['times'](S['GRAM'],h))
  for d in (2,4,6,8,10,14):
   rr=[]
   for n,pro in enumerate(WT,1):
    rr.append({at:(1+int(at[0]!=0))*sum(S['harmonic'](d,3*S['dot'](w,h)//sc,z2,2*n)for w in wv)for at,wv in pro.items()if at in K})
   for co in ([(48,1,0),(195804,0,1)]if d==2 else[dict([(4,(-151740,-192,1)),(6,(99180,552,1)),(8,(-50220,-432,1)),(10,(22140,312,1)),(14,(2700,72,1))])[d]]):
    put({at:sum(c*z.get(at,0)for c,z in zip(co,rr))for at in K},0,(sh,h,d,co))

FR=[(1,23),(4,44),(3,35),(2,22),(0,14)]; ix=[K.index(k)for k in K if k not in FR]+[K.index(k)for k in FR]+[len(K)]
A=sm.Matrix(R)[:,ix];Q,piv=A.to_DM().rref();Q=Q.to_Matrix()
print('rank',len(piv),len(K),'free',[(K+[None])[ix[i]]for i in range(len(ix))if i not in piv],flush=True)
W,T,Y,M0,B0=sm.symbols('W t Y M B');tag=[W,T,Y,M0,B0,1];mval=dict(zip(FR,tag))
assert len(piv)==len(K)-5
for i,j in enumerate(piv):mval[K[ix[j]]]=-sum(Q[i,-6+k]*v for k,v in enumerate(tag))

# From the three literal mass identities, the shared ordinary row above is
# 2 W333 - 2M - 2 W123 - W335 - W444 + 2B = -97.
from fractions import Fraction as Fr
K,orb,K2,L=spaceK,spaceOrb,spaceOrder,spaceL
u,v,b,y,t0=sm.symbols("u v b y t0")
rep={W:v+99+7*b,T:t0,Y:y,M0:u,B0:b}
mean={at:sm.expand(sm.sympify(z).subs(rep)) for at,z in mval.items()}
assert mean[0,22]==27+(u+v-y+t0)/2+3*b
assert mean[3,33]==Fr(101,2)+u+v+(y+t0)/2+6*b
# Each price is a nonnegative combination of true signed-sector populations
# and the independently nonnegative parameters. Specify numerator / denominator literally.
C1=[((0,22,1,2),'5/28'),((0,22,1,5),'5/28'),((2,34,0,2),'1/112'),
    ((3,35,0,1),'411/448'),((3,35,0,6),'145/448'),
    ((4,44,3,3),'163/384'),((4,44,3,4),'23/2688'),((4,44,4,3),'163/384'),((4,44,4,4),'23/2688')]
C2=[((2,36,0,0),'3/200'),((3,35,0,1),'1/23'),((3,35,2,2),'4/23'),((3,35,6,0),'7/23'),
    ((4,44,2,0),'5/138'),((4,44,3,4),'4/69'),((4,44,4,4),'31/46'),((4,44,5,0),'44/69')]
C3=[((2,22,0,0),'5'),((3,35,1,0),'3/2'),((3,35,6,0),'3/2'),
    ((4,44,0,2),'3/4'),((4,44,0,5),'3/4'),((4,44,2,0),'5/12'),((4,44,5,0),'5/12')]
TT=[((2,28,0,3),C1,Fr(1243,16)+Fr(97,112)*v+6*b),
    ((2,30,1,2),C2,Fr(30319,200)+Fr(189,100)*v+Fr(1347,100)*b+Fr(124,115)*y+Fr(1439,1725)*t0),
    ((0,26,0,2),C3,585+5*v+37*b+Fr(2,3)*t0)]
# A modular rank lower bound was used above only to select true independent rows.
# Reduce each target identity on the exact rational row span of those actual rows.
R,pivs=sm.Matrix(L).to_DM().rref();R=R.to_Matrix()
assert len(pivs)==233
for target,C,expect in TT:
 price=Counter()
 for (a,n,x,y0),h in C:
  price[a,n,(x,y0)]-=Fr(h)
 a,n,x,y0=target;price[a,n,(x,y0)]+=1
 assert all(k in K for k in price)
 assert sm.expand(sum(f*mean[k[:2]]for k,f in price.items())-expect)==0
 diff=sm.Matrix([[price[k]-price[orb[k[:2]][-1]]for k in K2]])
 assert diff-diff[:,list(pivs)]*R==sm.zeros(1,len(K2))
 print('exact price',target,expect,flush=True)
print('PASS 78/152/585 in every allowed signed sector; isotropic 014 included.')

# Five further prices controlling all eight equitable-set sectors, not assuming h=0.
P_MORE=[
 ("sum(0, 1)","4243/113",[([2, 22, [0, 0]], '346/113'), ([2, 34, [4, 4]], '6/113'), ([3, 35, [5, 2]], '427/452'), ([3, 35, [5, 5]], '193/452'), ([4, 44, [0, 2]], '371/2712'), ([4, 44, [0, 5]], '377/2712'), ([4, 44, [2, 0]], '325/678'), ([4, 44, [3, 3]], '20/113'), ([4, 44, [3, 4]], '23/113'), ([4, 44, [5, 0]], '44/339'), ('v>=0', '256/113'), ('b>=0', '1404/113')],[],[0,1]),
 ("sum(0, 5)","101",[([2, 22, [0, 0]], '2'), ([3, 35, [5, 2]], '1'), ([4, 44, [0, 2]], '1/3'), ([4, 44, [3, 4]], '1/3'), ([4, 44, [5, 0]], '1/3'), ('v>=0', '2'), ('b>=0', '12')],[],[0,5]),
 ("sum(0, 7)","47",[([0, 22, [1, 2]], '3/2'), ([0, 22, [2, 6]], '1/2'), ([2, 22, [0, 0]], '1'), ('v>=0', '1'), ('b>=0', '6'), ('y>=0', '2')],[],[0,7]),
 ("h(0,)","3572/9",[([0, 22, [1, 2]], '152/9'), ([2, 22, [0, 0]], '76/9'), ([3, 35, [0, 1]], '64/9'), ([3, 35, [1, 0]], '16/3'), ([3, 35, [5, 2]], '64/9'), ([3, 35, [5, 5]], '16/3'), ([4, 44, [0, 2]], '4'), ([4, 44, [3, 4]], '4'), ('v>=0', '76/9'), ('b>=0', '152/3')],[([3, 33, [1, 2]], '-152/9')],[0]),
 ("h(0, 3)","1880/3",[([0, 22, [1, 2]], '20/3'), ([0, 22, [2, 6]], '20'), ([2, 22, [0, 0]], '40/3'), ([3, 35, [0, 1]], '40/3'), ([3, 35, [1, 0]], '8'), ([3, 35, [5, 2]], '40/3'), ([4, 44, [2, 0]], '8/3'), ([4, 44, [3, 4]], '4'), ([4, 44, [4, 4]], '4/3'), ('v>=0', '40/3'), ('b>=0', '80')],[([3, 33, [1, 2]], '-56/3'), ([3, 33, [2, 6]], '-8')],[0,3]),
]
ph3=[k[2]for k in orb[3,33]]
assert ph3==[(1,2),(1,5),(2,1),(2,6),(5,1),(5,6),(6,2),(6,5)]
for nm,cst,pp,eq,ii in P_MORE:
 price=Counter();zz=0
 if nm.startswith('sum'):
  for j in ii:price[3,33,ph3[j]]+=1
 else:zz+=8*(y+t0)
 for kk,vv in pp+eq:
  cc=Fr(vv)
  if (kk,vv)in pp:assert cc>0
  if isinstance(kk,str):
   zz-=cc*{'v>=0':v,'b>=0':b,'y>=0':y,'t0>=0':t0}[kk]
  else:
   aa,tt,ph=kk; price[aa,tt,tuple(ph)]-=cc
 assert sm.expand(zz+sum(f*mean[k[:2]]for k,f in price.items())-Fr(cst))==0
 diff=sm.Matrix([[price[k]-price[orb[k[:2]][-1]]for k in K2]])
 assert diff-diff[:,list(pivs)]*R==sm.zeros(1,len(K2))
 print('equitable price',nm,cst,flush=True)
import itertools
cosetnorm=5;xc=ph3[0]
def dt(a,b):return sum(x*y for x,y in zip(a,b))%7
assert sorted(set(dt(xc,z)for z in ph3 if z!=xc))==[0,2,3,4]
for a1,a2,a3 in itertools.combinations(ph3,3):assert dt(a1,a2)or dt(a2,a3)or dt(a1,a3)
assert (400-4)*9 <3572<=400*9 and (628-4)*3<1880<=628*3
print('at most two empty signed 333 sectors, necessarily orthogonal; an absence costs h>=400, two h>=628.')
