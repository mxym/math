"""Usage: verify.py source.zip base.py native-016-contrast/check.py rank38-three-shorts/verify.py"""
from pathlib import Path
from fractions import Fraction as F
from math import ceil
import hashlib,runpy,sys,json
prev=Path(sys.argv[4]);assert hashlib.sha256(prev.read_bytes()).hexdigest()=='4911e95c6338ec7c9c9ae8202929199b776c95f94c55a2c387778a32b3d8fb64'
w=runpy.run_path(str(prev));R,K,o,Q,tabs,ar,a,N,o0=[w[k]for k in ('R','K','o','Q','tabs','ar','a','N','o0')]
def l(v):return type(o)([*v,*[0]*(len(o)-len(v))])
R['oneFano']=l(2*o0-ar['G014']);R['018match']=l(N-2*a[10])
root=Path(__file__).resolve().parent
for goal,claimed in [('D',172),('N',956),('minusN',-1349),('T',24175)]:
 c=json.loads((root/('3Fmax-'+goal+'.json')).read_text());assert c['goal']==goal
 h=F(c['value']);acc=h*o;seen=set()
 for ty,k,p in c['rows']:
  w=F(p);assert (ty,k)not in seen and ((ty=='i'and w>0)or(ty=='e'and w));seen.add((ty,k))
  if k.startswith('cross/'):
   _,j,d,rt=k.split('/',3);ff,gg,xx=tabs[int(j),int(d)]
   splits=set()
   for idx,ch in enumerate(rt):
    if ch!='/':continue
    try: u,v=F(rt[:idx]),F(rt[idx+1:])
    except (ValueError,ZeroDivisionError):continue
    if str(u)==rt[:idx] and str(v)==rt[idx+1:] and max(abs(u),abs(v))==1:splits.add((u,v))
   assert len(splits)==1;(u,v),=splits
   vv=u*u*ff+v*v*gg+2*u*v*xx
   R[k]=type(o)([*vv,*([0]*(len(o)-len(vv)))])
  acc+=w*(R if ty=='i'else K)[k]
 target=(-1 if goal.startswith('minus')else 1)*Q[goal.removeprefix('minus')]
 assert len(acc)==len(o)==429
 assert acc==target and ceil(h)==claimed
 print('PASS',goal,'signed integer lower',claimed,'coordinates',len(o),'rows',len(seen),'rational bound',h)
