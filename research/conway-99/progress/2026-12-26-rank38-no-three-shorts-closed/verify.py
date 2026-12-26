"""See README. Five external args: original zip, base.py, contrast/check.py, three-short/verify.py, fano/verify.py."""
from pathlib import Path
from fractions import Fraction as F
from math import ceil
import runpy,sys,json,hashlib
prev=Path(sys.argv[5]);assert hashlib.sha256(prev.read_bytes()).hexdigest()=='edc9e20884be252f11de50c85f5a4c80ac2738dc55a2231bd14a21f0ee64b043'
s=runpy.run_path(str(prev));R,K,o,Q,tabs=[s[k] for k in ('R','K','o','Q','tabs')]
u=s['w']
# The pinned predecessor uses the name w for its last positive rational coefficient.
if not isinstance(u,dict):
 data,base=[Path(f).read_bytes()for f in sys.argv[1:3]]
 m=runpy.run_path(sys.argv[3])['m']
 _,_,ar,D,N,a,b,x,V,L,o0=m.replay(data,base,None)
else:
 ar,D,N,a,b,x,V,L,o0=[u[k]for k in ('ar','D','N','a','b','x','vs','L','o0')]
def lv(v):return type(o)([*v,*[0]*(len(o)-len(v))])
def pairs(k):return sum(t.count(k)*v for (t,j),v in V.items()if isinstance(t,tuple))
mn=sum(j*V[(16,28,28),j] for j in range(3));n28=ar['C028']/2
R['26emptyE13']=sum(R['h/'+str((j,0))] for j in (2,3,4))-lv(b[3])
R['26djoint']=lv(L[26]-b[3]-x[4]-a[5]+pairs(26))
R['28nativejoint']=lv(n28-V['b',2]-V['c',4]+mn)
R['28outsidejoint']=lv(L[28]-n28-b[2]+V['b',2]-x[3]-a[4]+V['c',4]+pairs(28)-mn)
R['30joint']=lv(L[30]-b[1]-x[2]-a[3]+pairs(30))
def rowset(dl,du,nl,nu):
 d,n,xy,yy=lv(D),lv(N),lv(sum(x.values())),lv(N+2*sum(a.values()))
 return {'phy/du':du*o-d,'phy/xp0':xy-dl*n-nl*d+dl*nl*o,
         'phy/xp1':xy-du*n-nu*d+du*nu*o,'phy/N956':yy-(2*956+1)*n+956*957*o}
# Proven ranges from the checked predecessor; these disjoint integer rectangles cover them exactly.
for box in [(172,272,956,1349),(273,373,956,1349)]:
 c=json.loads((Path(__file__).parent/('c429-'+'-'.join(map(str,box))+'.json')).read_text())
 assert tuple(c['box'])==box;R.update(rowset(*box));h=F(c['value']);assert h>0
 acc=h*o;seen=set()
 for ty,k,p in c['rows']:
  w=F(p);assert (ty,k)not in seen and ((ty=='i'and w>0)or(ty=='e'and w));seen.add((ty,k))
  if k.startswith('cross/'):
   _,j,d,rt=k.split('/',3);ff,gg,xx=tabs[int(j),int(d)];splits=set()
   for idx,ch in enumerate(rt):
    if ch!='/':continue
    try: u,v=F(rt[:idx]),F(rt[idx+1:])
    except (ValueError,ZeroDivisionError):continue
    if str(u)==rt[:idx] and str(v)==rt[idx+1:] and max(abs(u),abs(v))==1:splits.add((u,v))
   assert len(splits)==1;(u,v),=splits
   R[k]=lv(u*u*ff+v*v*gg+2*u*v*xx)
  acc+=w*(R if ty=='i'else K)[k]
 assert len(acc)==len(o)==429 and all(v==0 for v in acc)
 print('PASS strict empty rank38 box',box,'positive margin',h,'rows',len(seen),'coordinates',len(acc))
print('PASS all integer rank38 candidates without genuine 020, 022 and 024 excluded.')
