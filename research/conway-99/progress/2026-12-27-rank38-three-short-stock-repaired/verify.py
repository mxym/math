"""Standard library; see README for pinned inputs."""
from pathlib import Path
from fractions import Fraction as F
import sys,json,hashlib,runpy
from math import comb
root=Path(__file__).resolve().parent
prev=Path(sys.argv[4]);assert hashlib.sha256(prev.read_bytes()).hexdigest()=='4911e95c6338ec7c9c9ae8202929199b776c95f94c55a2c387778a32b3d8fb64'
p=runpy.run_path(str(prev))
# Rebuild from UNRESTRICTED original rows, NOT the predecessor's final three-absences cone.
Ri,Ki,o,ar,D,N,a,b,x,v,L,o0,tabs,s,data,base=[p[k]for k in ('Rx','Kx','ox','ar','D','N','a','b','x','vs','L','o0','tabs','s','data','base')]
def lv(w):return type(o)([*w,*[0]*(len(o)-len(w))])
bb=b;core_s=s;core_base=base
def calc(k):
 R,K,one=Ri.copy(),Ki.copy(),o
 def l(z):return type(one)([*z,*[0]*(len(one)-len(z))])
 ctr,_,_,_=core_s['cone'](data,core_base,'T')
 for name,row in ctr.items():
  if name in ('SS','UU','Etr','N0428'):R[name]=l(row)
 def add(name,z):R[name]=l(z)
 def M(s):return sum(tr.count(s)*z for(tr,i),z in v.items()if isinstance(tr,tuple))
 def B(s,t,d):return sum(z for(tr,i),z in v.items()if tr==(s,t,d))
 def O(s,t,d):return v['obl',(s,t,d)]
 # Pad real eigenvalues of F F^T by zeros to dimension 44 (true -4 space).
 tr=256*D+sum(2*j*j*z for j,z in bb.items())
 for t in range(0,551,2):add('freeTrace/'+str(t),tr-32*t*D+44*t*t*o0)
 assert not any(name.startswith('clr/') or name=='nativeDoublePayment' for name in R)
 k20,k22,k24=(L[s]for s in(20,22,24));ct=k20+k22+k24;budget=(k-1)*ct/2
 add('budget',k*o0-ct);add('mixed24',L[24]+1386*o0-ar['G121']-bb[4]);add('capD',432*o0-D);add('capN',21560*o0-N);add('degree',3*N-a[10]);add('b6off',-bb[6])
 maxf=max(i for i in range(100)if comb(i,2)<=2*k)
 add('FanoBound',2*maxf*o0-ar['G014'])
 for i in range(maxf+1):
  # binom(F,2)<= L20+2L24 and quadratic tangent
  add('FanoPrice'+str(i),k20+2*k24-i*ar['G014']/2+i*(i+1)*o0/2)
 add('Dpaircap',431*D-2*sum(bb.values()));add('DNcapD',21560*D-sum(x.values()));add('DNcapN',432*N-sum(x.values()))
 # Each physical short-short pair pays at most one normal box, since s+t>=40.
 allboxes=sum(comb(sum(tr.count(s) for s in (20,22,24)),2)*z for(tr,i),z in v.items()if isinstance(tr,tuple)and sum(tr.count(s)for s in(20,22,24))>=2)
 add('short-rectangles',budget-allboxes)
 # Each oblique D/N rectangle of two short partners has product -2 in one orientation.
 # Their other diagonal (difference of 016s) uniquely restores the 016 pair.
 obSmall=sum(z for(tr,i),z in v.items()if tr=='obl'and max(i[:2])<=24 and min(i[:2])>=20)
 add('short-obl-distinct',budget-allboxes-obSmall)
 ms={}
 for s,t in [(20,1),(22,2),(24,3)]:
  j=(s-2)//2
  m=max(n for n in range(245)if j*j*n*n<=s*(t*n*n+(16-t)*n+2*(4-t)*(k-1)))
  ms[s]=m;add('mixed-small'+str(s),m*L[s]-x[(34-s)//2])
  obs=sum((int(i[0]==s)+int(i[1]==s))*z for(tr,i),z in v.items()if tr=='obl')
  add('small-ob'+str(s),comb(m,2)*L[s]-obs)
 n20=max(n for n in range(150)if n*(n-9)<=18*(k-1))
 add('ss20cap',n20*k20-a[8]);add('ss20box',comb(n20,2)*k20-M(20))
 rednon=lambda s:sum(tr.count(s)*z for(tr,i),z in v.items()if isinstance(tr,tuple)and 16 not in tr)
 add('ss22cap',2*k22+rednon(22)-a[7]);add('ss24cap',4*k24+rednon(24)-a[6])
 wedge=sum(comb(ms[s],2)*L[s]for s in ms)
 add('allTenWedges',wedge+a[6]+N-2*a[10])
 for j in [1,2,3,4,5]:add('tenMoment'+str(j),wedge+a[6]+comb(j+1,2)*N-2*j*a[10])
 for sl,nzero,unit in [(20,9,18),(22,2,4),(24,4,8)]:
  exc=sum(tr.count(sl)*z for(tr,i),z in v.items()if isinstance(tr,tuple)and sl in tr and
          ((sum(tr.count(h)for h in (20,22,24))>=2)if sl==20 else (16 not in tr)))
  add('shortMom'+str(sl),(nzero-1)*a[(36-sl)//2]+unit*exc-2*M(sl))
 for sl,t in [(20,1),(22,2),(24,3)]:
  j=(sl-2)//2
  I0=sum((int(i[0]==sl)+int(i[1]==sl))*z for(tr,i),z in v.items()if tr=='obl')
  ex=sum((int(i[0]==sl)+int(i[1]==sl))*((32-i[2])//2-t)*z for(tr,i),z in v.items()if tr=='obl')
  # Per opposite mixed candidates p on W: (W.p)^2 sum m^2 <= s * ||sum p||².
  add('mixMean'+str(sl),(16*sl-j*j)*x[(34-sl)//2]+2*sl*ex-2*(j*j-sl*t)*I0)
  for j0 in range(1,ms[sl]+1):add('mixTangent/%d/%d'%(sl,j0),I0-j0*x[(34-sl)//2]+comb(j0+1,2)*L[sl])
 I18=sum((int(i[0]==18)+int(i[1]==18))*z for(tr,i),z in v.items()if tr=='obl')
 K['x8iso']=l(x[8]-2*a[10])
 for j0 in range(1,8):add('allTenExact'+str(j0),I18+comb(j0+1,2)*N-2*j0*a[10])
 # The W axis of each all-red n=3 at a high norm is recovered by a distinct short pair at angle 7,8,9;
 # such axes cannot use the same short pairs as the normal or oblique charts or across costs.
 freePairs=budget-allboxes-obSmall
 # Six old red-k4 high shell prices restored with finitely many short exceptions.
 for s in (26,28,30):
  H=8*rednon(s)+3*freePairs;A=a[(36-s)//2];MS=M(s)
  for tag,z in [('m',A-2*MS),('cap',2*L[s]-A),('base',L[s]+MS-A)]:add('split'+str(s)+tag,(0 if tag=='base'else H)+z)
  if s==26:
   hs=sum(int((i:=eval(name[2:]))[1]) * (i[1]-2)*row for name,row in R.items()if name.startswith('h/')and eval(name[2:])[1]>=3)
   R['bin26over']=l(H)-hs
 # Mixed/N overlap across 26/28/30 is injective into the short pairs of product one.
 # Normal boxes use product zero, two short oblique D/N use product two. Charges disjoint.
 rem=budget-allboxes-obSmall
 obAt=lambda d:sum(z for(tr,i),z in v.items()if tr=='obl'and i[2]==d)
 mdup=O(18,26,24)
 for s in (26,28,30):
  base=L[s]-bb[(32-s)//2]-x[(34-s)//2]-a[(36-s)//2]+M(s)+obAt(s)+(mdup if s==26 else 0)
  add('sum'+str(s),base+rem)
 add('dup26',a[6]-mdup)
 nb=ar['C028']/2;d0=v['b',2];A0=v['c',4];mn=sum(i*z for(tr,i),z in v.items()if isinstance(tr,tuple)and 28 in tr)
 add('native28',nb-d0-A0+mn+obAt(28))
 add('other28',L[28]-nb-bb[2]+d0-x[3]-a[4]+A0+M(28)-mn+obAt(28)+rem)
 H=8*rednon(28)+3*freePairs
 for nm,vec in [('n0',A0-2*mn),('n1',a[4]-A0-2*(M(28)-mn)),('r0',nb-mn),('r1',L[28]-nb-M(28)+mn)]:add('ov28/'+nm,H+vec)
 # M,N,D unions on the three shelves share the same remaining pool.
 R['joint3']=sum(R['sum'+str(s)]for s in(26,28,30))-2*l(rem)
 for sl in (26,28,30):
  # Domain-specific secondary cap for each same-shelf red triangle.
  R['capred/'+str(sl)]=l(a[(36-sl)//2]-2*M(sl)+8*rednon(sl)+3*(k-1)*L[sl-6]/2)
 R['highJoint']=sum(R['split'+str(sl)+'m']for sl in(26,28,30))-6*l(freePairs)
 # E+2 P2 (where P2 is the excess at least) when adding scarcity; exact union remains applicable.
 return R,K
def boxrows(dl,du,nl,nu):
 d,n,xx,yy,xy=map(lv,[D,N,2*sum(b.values())+D,2*sum(a.values())+N,sum(x.values())])
 h={'dl':d-dl*o,'du':du*o-d,'nl':n-nl*o,'nu':nu*o-n,'dsec':(dl+du)*d-dl*du*o-xx,'nsec':(nl+nu)*n-nl*nu*o-yy,
    'xp0':xy-dl*n-nl*d+dl*nl*o,'xp1':xy-du*n-nu*d+du*nu*o,'xm0':du*n+nl*d-du*nl*o-xy,'xm1':dl*n+nu*d-dl*nu*o-xy}
 for name,y,ys,lo,hi in [('N',n,yy,nl,nu),('D',d,xx,dl,du)]:
  for t in [lo,(lo+hi)//2,hi]:h[name+str(t)]=ys-(2*t+1)*y+t*(t+1)*o
 return {'phy/'+n:v for n,v in h.items()}
spec=json.loads((root/'cases.json').read_text());k=spec['cap'];R,K=calc(k)
# Coverage uses actual integers, all 433 x 21561 possibilities, via rectangle tiling rather than sampling.
rect=[tuple(c['box'])for c in spec['cases']]
for dl,du,nl,nu in rect:assert 0<=dl<=du<=432 and 0<=nl<=nu<=21560
for d in range(433):
 q=sorted((nl,nu)for dl,du,nl,nu in rect if dl<=d<=du);pos=0
 for nl,nu in q:assert nl<=pos;pos=max(pos,nu+1)
 assert pos==21561
for c in spec['cases']:
 h=F(c['value']);assert h>0;acc=h*o;seen=set();R.update(boxrows(*c['box']))
 for ty,tag,pay in c['rows']:
  w=F(pay);assert (ty,tag)not in seen and ((ty=='i'and w>0)or(ty=='e'and w));seen.add((ty,tag))
  if tag.startswith('cross/'):
   _,j,d,rt=tag.split('/',3);ff,gg,zz=tabs[int(j),int(d)];pairs=set()
   for i,ch in enumerate(rt):
    if ch!='/':continue
    try:f,g=F(rt[:i]),F(rt[i+1:])
    except(ValueError,ZeroDivisionError):continue
    if str(f)==rt[:i]and str(g)==rt[i+1:]and max(abs(f),abs(g))==1:pairs.add((f,g))
   assert len(pairs)==1;(f,g),=pairs;R[tag]=lv(f*f*ff+2*f*g*zz+g*g*gg)
  acc+=w*(R if ty=='i' else K)[tag]
 assert not any(key.startswith('clr/') or key=='nativeDoublePayment' for _,key in seen)
 assert len(acc)==429 and all(z==0 for z in acc)
 print('PASS',k,tuple(c['box']),len(seen),h)
print('PASS rank38 total true 020 + 022 + 024 stock <=',k,'is excluded, all supports.')
