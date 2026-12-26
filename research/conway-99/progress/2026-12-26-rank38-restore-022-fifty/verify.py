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
def calc(k):
 R,K=Ri.copy(),Ki.copy()
 # Only unconditional rows from the old enlarged chart; do not inherit no-unit-026 requirements.
 ctr,_,_,_=s['cone'](data,base,'T')
 for tag,z in ctr.items():
  if tag.startswith('clr/')or tag in ('SS','UU','Etr','N0428','nativeDoublePayment'):R[tag]=lv(z)
 g=ar['G121'];F=ar['G014']; L22=L[22]
 for tag,z in {'nog6':-b[6],'mix':1386*o0+L[24]-g-b[4],'capD':432*o0-D,'capN':21560*o0-N,'deg6':3*N-a[10],'Fano6':12*o0-F}.items():R[tag]=lv(z)
 for h in [20,24]:
  K['abs'+str(h)]=lv(L[h])
  for n,d,r in [('a',a,36),('b',b,32),('x',x,34)]:
   j=(r-h)//2
   if j in d:K[n+str(j)]=lv(d[j])
  for (tr,i),z in v.items():
   if isinstance(tr,tuple) and h in tr or tr=='obl' and h in i:K['absbox'+str((tr,i))]=lv(z)
 R['f1']=R['F<=1']=lv(2*o0-F)
 for j in range(1,6):
  for i,w in enumerate([a[3],4*L[20]]):
   for h,u in enumerate([a[4],3*L[22]]):R['wedge/%s/%s/%s'%(j,i,h)]=lv(w+u+comb(j+1,2)*N-2*j*a[10])
 R['bounded22']=lv(k*o0-L22)
 P=(k-1)*L22/2;U=v[(22,22,28),0]+v[(22,22,28),1]
 R['Uin022pairs']=lv(P-U);R['x6cap']=lv(3*L22-x[6]);R['a7cap']=lv(2*L22+2*U-a[7]);R['match22']=lv(N+3*L22-2*a[10])
 def M(sl):return sum(tr.count(sl)*z for (tr,i),z in v.items()if isinstance(tr,tuple))
 for sl in (26,30):
  ai=a[(36-sl)//2];R['m2/'+str(sl)]=lv(ai-2*M(sl));R['r2/'+str(sl)]=lv(2*L[sl]-ai)
 for tag,z in list(R.items()):
  if tag.startswith('h/'):
   j,n=map(int,tag[3:-1].split(', '))
   if n>=3:K['b2'+tag]=z
 for sl in (26,28,30,32,34,36,38):
  di=b[abs(32-sl)//2]*(2 if sl==32 else 1);mi=x[abs(34-sl)//2]*(2 if sl==34 else 1);ni=(2 if sl==36 else 1)*a[abs(36-sl)//2]-M(sl)
  dn=sl in (26,30,34,36,38);mn=sl>=28
  for tag,z in [('D+M',di+mi),('N',ni)]+([('D+N',di+ni)]if dn else[])+([('M+N',mi+ni)]if mn else[])+([('all',di+mi+ni)]if dn and mn else[]):
   R['medium/'+str(sl)+'/'+tag]=lv(L[sl]-z)
 R['26zeros']=sum(R['h/'+str((i,0))]for i in (2,3,4))-lv(b[3])
 H=4*P;Nb=ar['C028']/2;mn=sum(i*z for(tr,i),z in v.items()if isinstance(tr,tuple)and 28 in tr);mn1=M(28)-mn;A0=v['c',4];A1=a[4]-A0
 for nm,z in [('m2',a[4]-2*M(28)),('n0',A0-2*mn),('n1',A1-2*mn1),('cap',2*L[28]-a[4]),('r0',Nb-mn),('r1',L[28]-Nb-mn1)]:R['ov28/'+nm]=lv(H+z)
 O=v['obl',(18,22,28)];R['ocap']=lv(3*L22-O)
 d0=v['b',2];R['full28n']=lv(Nb-d0-A0+mn+O);R['full28other']=lv(L[28]-Nb-b[2]+d0-x[3]-A1+mn1+O);R['full28all']=lv(L[28]-b[2]-x[3]-a[4]+M(28)+O)
 R['28mNonD']=lv(L[28]-Nb-b[2]+d0-x[3]);R['28notnNM']=lv(L[28]-Nb-a[4]+M(28)+A0-mn-x[3])
 R['full26all']=lv(L[26]-b[3]-x[4]-a[5]+M(26)+P-U)
 R['Dpaircap']=lv(431*D-2*sum(b.values()));R['DNcapD']=lv(21560*D-sum(x.values()));R['DNcapN']=lv(432*N-sum(x.values()))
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
 assert len(acc)==429 and all(z==0 for z in acc)
 print('PASS',k,tuple(c['box']),len(seen),h)
print('PASS all physical stocks L022<=',k,'are excluded when true 020/024 are absent.')
