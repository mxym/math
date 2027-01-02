"""Exact projected native stock checks; no solver. Optional arguments override sibling folders."""
import runpy,sys,json
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha256
from math import ceil,floor
here=Path(__file__).resolve().parent
argv=list(sys.argv);arc=Path(argv[1]).resolve()
a=Path(argv[2]) if len(argv)>2 else here.parent/'2027-01-02-native042-one-sided'
b=Path(argv[3]) if len(argv)>3 else here.parent/'2027-01-02-original137-signed-double-grid'
c=Path(argv[4]) if len(argv)>4 else here.parent/'2027-01-02-native339-all-mate-four-loss'
assert sha256((a/'verify.py').read_bytes()).hexdigest()=='77cc3e47adc415c605486295ba713930f7420408cafaa921db890374ffe8f546'
assert sha256((c/'verify.py').read_bytes()).hexdigest()=='0eae23284f6cbf15733a8bda9aaa0501535aea508c16ebf47f71404c1e50854e'
sys.argv=[str(a/'verify.py'),str(arc),str(b)];d=runpy.run_path(sys.argv[0]);sys.argv=argv
o,U,D,Fano,N,T,E,H,psi=[d[n]for n in ['o','U','D','Fano','N','T','E','H','psi']]
inc=dict(d['inc']);inc['e042']-=924*H+34*T+F(2,3)*E;inc['Psi']=psi
eq=dict(d['fix']);eq.update(absent024=d['ar']['U024'],fixT=T,fixE=E,fixF=Fano-o,pinN=N-746*o,pinU=U-304*o)
prices=json.loads((here/'prices.json').read_text());rows={}
for name,target,total in [('UL',U,95),('UR',-U,95),('DR',-D,37)]:
 p=prices[name];v=target-F(p['opt'])*o;seen=set();ww={}
 for ty,key,s in p['weights']:
  w=F(s);assert (ty,key)not in seen and ty in ('i','e') and w and(ty=='e'or w>0);seen.add((ty,key))
  if ty=='e'and key in ('fixF','pinN','pinU'):ww[key]=w
  alt=eq if ty=='e'else inc;v-=w*(alt[key]if key in alt else d['row'](ty,key))
 assert len(seen)==total and not any(v);rows[name]=(F(p['opt']),ww)
def plane(name,Fano,N,U=304):
 t,ww=rows[name];return t+sum(w*x for k,x in [('fixF',Fano-1),('pinN',N-746),('pinU',U-304)]if (w:=ww.get(k)))
z=runpy.run_path(str(c/'verify.py'));joint=z['joint'];bounds=z['bounds']
def cells(f,n):
 a,b=ceil(plane('UL',f,n)),floor(-plane('UR',f,n));cs=[(u,de,i,q)for u,de,i,q in joint(f,n)if a<=u<=b and bounds(f,n,u,de,i,q)[0]<=bounds(f,n,u,de,i,q)[1]]
 return (a,b),cs,[row for row in cs if row[1]<=-plane('DR',f,n,row[0])]
ab,cs,end=cells(1,746)
assert ab==(304,304) and len(cs)==12 and min(x[1]for x in cs)==96
assert -plane('DR',1,746)==F(32510,343) and not end
print('PASS 95/95/37 exact rows; U=304, 12 integer bins all require Delta>=96 whereas Delta<=94.')
for f,n in [(0,748),(1,747)]:print('next',f,n,[(len(s)if isinstance(s,list)else s)for s in cells(f,n)])

