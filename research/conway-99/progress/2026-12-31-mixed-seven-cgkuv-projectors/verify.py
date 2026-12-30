from pathlib import Path
from fractions import Fraction as F
from math import ceil
import sys,json,runpy
P=Path(__file__).resolve().parent
src=runpy.run_path(str(P/'source.py'));S=src['matrices'](False);r,k,N,J,nn,a,v,Fa,o=src['support'](S,'cgkuv',False)
assert 'B0'in k and {s[4:]for s in k if s.startswith('abs/')}==set('adlw') and 'abs/u'not in k and 'abs/c'not in k
assert not any(s.startswith('c0')for s in set(k)|set(r))
ar=S[6];G=ar['G226'];s0=ar['C123']-99*o;H=ar['C028']/2;h=6*s0-693*r['atom770']
def price(stem,rs,target=None,goal=None):
 z=json.loads((P/(stem+'.json')).read_text());assert z['allow']=='cgkuv';val=F(z['floor']);acc=val*o;seen=set()
 for ty,key,num in z['terms']:
  assert not key.startswith(('c0','active/','positive/','maskCeil'));assert(ty,key)not in seen;seen.add((ty,key));w=F(num);assert w and(ty=='e'or ty=='i'and w>0)
  if ty=='e':row=k[key]
  elif key.startswith(('tan/','fineNt')):
   t=int(key[4:]if key.startswith('tan/')else key[6:]);row=nn-(2*t+1)*N+t*(t+1)*o
  else:row=rs[key]
  acc+=w*row
 if target is None:
  ty,key=z['pivot'];assert z['goal']=='contr' and ty=='i'and(ty,key)not in seen and val>0;target=-rs[key]
 else:assert z['goal']==goal
 assert len(acc)==len(target)==221 and acc==target
 print('PASS',stem,len(seen),('strict'if goal is None else ceil(val)),flush=True);return len(seen),ceil(val)
tot=0;bounds=[]
for goal,target in [('J',J),('N',N),('hiG226',-G)]:
 c,t=price('base-'+goal,r,target,goal);tot+=c;bounds.append(t)
assert bounds==[20,2364,-2253];L,K=2364,2253
for high,s in [(True,15),(False,17)]:
 d=44-s;rs=dict(r);rs['smallF']=o-Fa;rs['minJActual']=J-20*o
 if high:rs['sFloor']=s0-16*o
 else:rs['sCap']=15*o-s0
 rs['trueNfloor']=N-L*o;rs['real226cap']=K*o-G
 for u in (28,30,32,34):
  q=F(5*(2*u+1)-27,18)*J-F(5*u*(u+1),18)*o
  rs['q226C/'+str(u)]=3*(H-q)+3*h+G/2-v['c',4]
  rs['q226H/'+str(u)]=H-q-h
 sig=F(25*s*(s-1)-18*ceil(F(5*s*s-27*s,18)),484);al=F(7,44);be=F(7,18);off=(1-be)*s
 M=(F(d,324)*(324*N+2*sum(j*j*y for j,y in a.items()))-nn)/(d-1)
 for t in ((420,440)if high else(480,500)):
  z=F(44*t,s);x=(1-al)*t/(4*sig);A=L-z-d*x;assert A>=0
  rs[f'same/{t}/1']=M+(2*(be*A+2*d*x*al)*G+2*(be*K+off)*N+(z*t+d*x*x*sig-2*be*K*L-2*off*(z+d*x))*o)/(d-1)
 c,_=price('high'if high else'low',rs);tot+=c
assert tot==654
print('PASS whole B0 mixed cgkuv allowance, both S0 intervals; 127 and 226 allowed, no clean-226 row; total exact terms',tot)
