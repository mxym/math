"""Exact 221-coordinate proof excluding the mixed no-337 acgl support."""
from pathlib import Path
from math import ceil
from fractions import Fraction as F
import runpy,json
P=Path(__file__).resolve().parent;s=runpy.run_path(str(P/'source.py'));S=s['matrices'](False);r,k,N,J,nn,a,v,Fa,o=s['support'](S,'acgl',False)
assert 'B0'in k and {t[4:]for t in k if t.startswith('abs/')}==set('dkuvw')
ar=S[6];G=ar['G226'];s0=ar['C123']-99*o;h=6*s0-693*r['atom770'];H=ar['C028']/2;c4=v['c',4]
k['c0zeroCap']=r['atom2857'];k['c0oneTriangle']=693*172*r['atom3808']-G;r['c0bound']=2772*o-G
for t in list(r):
 if t.startswith(('active/','positive/')):r.pop(t)
tot=0
for name,ans in [('J',28),('N',2983),('hiS0',-14),('hiG226',-188),('final',None)]:
 rows=r.copy()
 if name=='final':
  s,d=18,26;lo=2983;cap=188;cm=F(36,28)
  for i in range(29):
   rho=max(0,i if i<=5 else 0,min(i-1,12),min(i-3,15),min(i-4,18))
   assert 18-rho<=F(18,28)*(28-i)
  kk=int(cm*cap);assert kk==241 and 44*kk<=lo*s
  rows.update(minJActual=J-28*o,trueNfloor=N-lo*o,real226cap=cap*o-G,sCap=15*o-s0,smallF=o-Fa)
  q=lambda j:F(5*(2*j+1)-27,18)*J-F(5*j*(j+1),18)*o;rows['q226C/30']=3*(H-q(30))+3*h+G/2-c4;rows['q226U/28']=3*(H-q(28))+12*h+G/2-v[(22,22,28),1]
  mom=(F(d,324)*(324*N+2*sum(i*i*ax for i,ax in a.items()))-nn)/(d-1)
  rows['natHarm/(26, 8, 2)']=mom+(2*kk*N-F(44,s)*kk*kk*o)/(d-1)
  t=240;z=F(44,s)*t;assert z<lo;rows['vSoftB/natHarm/(26, 8, 2)/240']=mom+(2*cm*(lo-z)*G+2*cm*cap*N+(z*t-2*cm*cap*lo)*o)/(d-1)
 z=json.loads((P/(name+'.json')).read_text());assert z['allow']=='acgl';val=F(z['floor']);seen=set();acc=val*o
 for ty,key,mul in z['terms']:
  assert (ty,key)not in seen;seen.add((ty,key));w=F(mul);assert w and(ty=='e'or ty=='i'and w>0)
  if ty=='e':row=k[key]
  elif key.startswith(('tan/','fineNt')):
   t=int(key[4:]if key.startswith('tan/')else key[6:]);row=nn-(2*t+1)*N+t*(t+1)*o
  else:row=rows[key]
  acc+=w*row
 if name=='final':
  ty,key=z['pivot'];assert z['goal']=='contr'and ty=='i'and(ty,key)not in seen and val>0;goal=-rows[key]
 else:
  assert z['goal']==name and ceil(val)==ans;goal={'J':J,'N':N,'hiS0':-s0,'hiG226':-G}[name]
 assert len(acc)==221 and acc==goal;tot+=len(seen)
 print('PASS',name,len(seen),ans if ans is not None else 'strict contradiction',flush=True)
print('PASS original-221 terms',tot,'; full mixed no-337 acgl support excluded')
