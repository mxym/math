from pathlib import Path
from fractions import Fraction as F
from math import ceil,comb
from ast import literal_eval
import hashlib,runpy,json,sys
P=Path(__file__).resolve().parent
if len(sys.argv)==1:
 phys=P.parent/'2026-12-31-kl-reciprocal-private-pencils'/'physical.py';prev=P.parent/'2026-12-31-kl020-feedback'/'verify.py';rest=[]
else:
 assert len(sys.argv)>=3
 phys,prev=map(Path,sys.argv[1:3]);rest=sys.argv[3:]
assert hashlib.sha256(phys.read_bytes()).hexdigest()=='a3ae1575640bba342130067c32ec80d10afd5f9d16b0a14297e2b4a4f9e562cd'
assert hashlib.sha256(prev.read_bytes()).hexdigest()=='a3b6d1c4a02ebcb21c04fd546aec5179a44b60e2c5d59e942a7d973626ee7780'
C=runpy.run_path(str(phys))['columns']();assert len(C)==988
raw=prev.read_text().split('results=[(12,')[0];base={'__file__':str(prev.resolve()),'__name__':'__main__'};sys.argv=[str(prev)]+rest;exec(compile(raw,str(prev),'exec'),base)
r,k,v,put,J,N,T,S0,S1,E0,E1,HH,nn,angles,o=[base[s]for s in ('r','k','v','put','J','N','T','S0','S1','E0','E1','HH','nn','angles','o')]
L=base['env']['L'];Fa=base['env']['Fa'];r['JFano1']=o-Fa
q={}
for s0 in (10,11,12):
 for key,coef in [('L0',99-2*s0),('L1',10*s0),('L2',s0*(s0-7)),('cap',4*s0)]:q[str((s0,key))]=coef*L[2*s0]
 q[str((s0,'load'))]=(18-s0)*angles[18-s0]
for nat,ss,ee in [(False,S1,E1),(True,S0,E0)]:
 q[str(('bank',0,nat))]=6*ss-2*ee+(0 if nat else 42)*Fa;q[str(('bank',1,nat))]=2*ee
cuts=json.loads((P/'cuts.json').read_text());labs=set().union(*C);assert set(q)<=labs
for tag,cf in cuts.items():
 assert set(cf)<=labs and all(type(a)is int for a in cf.values())
 assert all(sum(cf.get(z,0)*a for z,a in cc.items())>=0 for cc in C)
 r['flow/'+tag]=sum((cf.get(z,0)*a for z,a in q.items()),0*o)
print('PASS',len(cuts),'integer duals against',len(C),'physical columns',flush=True)
def qmin(j):
 a,b=divmod(22*j,99);return ceil(F(99*comb(a,2)+a*b-comb(j,2),7))
def get(t,key,ds):
 if t=='e':return k[key]
 assert t=='i'
 d=44-ds
 if key.startswith('q028/'):
  a,b=literal_eval(key.split('/')[1].split('ranknat28')[0]);assert key.endswith('ranknat28') and a<b
  m=F(qmin(b)-qmin(a),b-a);c=qmin(a)-m*a
  assert all(qmin(j)>=m*j+c for j in range(20,37))
  return 7*(HH-m*J-c*o)-v['c',4]
 if key.startswith('scheme/'):
  _,i,di,deg=key.split('/');assert int(di)==d
  return put(int(i),int(deg),d)
 if key.startswith('natHarm/'):
  dd,i,m=literal_eval(key.split('/')[1]);assert dd==d and i==8 and m in (2,4)
  return put(i,m,d)
 if key.startswith('welch'):
  assert key=='welch'+str(ds)
  return 324*N+2*sum(i*i*z for i,z in angles.items())-F(324,d)*nn
 if key.startswith('fineNt'):
  n=int(key[6:]);return nn-(2*n+1)*N+n*(n+1)*o
 return r[key]
total=0
for goal,ds,num,f in [('J',15,22,'klflowF15-J'),('J',18,29,'klflowF18-J'),('hiS0',18,-13,'klflowF18-hiS0'),('contr',19,None,'kl-reciprocal-cleanfinal')]:
 z=json.loads((P/(f+'.json')).read_text());assert z['goal']==goal and z['allow']=='kl'
 fl=F(z['floor']);acc=fl*o;seen=set()
 if goal=='contr':
  r['stage29J']=J-29*o;r['stage13S']=13*o-S0
  assert z['pivot'][0]=='i';target=-get(*z['pivot'],ds);assert fl>0
 else:
  assert ceil(fl)==num;target=J if goal=='J'else -S0
 for t,key,wt in z['terms']:
  assert (t,key)not in seen;seen.add((t,key));w=F(wt);assert w and(t=='e'or t=='i'and w>0)
  acc+=w*get(t,key,ds)
 assert len(acc)==221 and acc==target;total+=len(seen)
 print('PASS',ds,goal,num,len(seen),str(fl)if goal=='contr'else '',flush=True)
print('PASS kl exact staged contradiction;',total,'original price terms',flush=True)
