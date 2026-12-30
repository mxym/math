"""Rebuild exact unrestricted rank-38 certificates. All hypotheses are audited in the original coordinates."""
from pathlib import Path
from fractions import Fraction as F
from math import ceil
import sys,json,runpy
P=Path(__file__).resolve().parent;src=runpy.run_path(str(P/'source.py'));S=src['matrices'](True);r,k,N,J,nn,a,v,Fa,o=src['support'](S,'acdgkuvw',True)
assert 'B0' not in k and not any(z.startswith(('active/','positive/')) for z in r)
assert {z[4:] for z in k if z.startswith('abs/')}=={'l'}
ar=S[6];G=ar['G226'];W=344*ar['U127']+ar['G230'];s0=ar['C123']-99*o;H=ar['C028']/2;h=6*s0-693*r['atom770']
assert not any(s.startswith('c0') for s in set(k)|set(r)); assert 'abs/d' not in k
r['welch0']=324*N+2*sum(j*j*y for j,y in a.items())-F(324,44)*nn
def check(f,rs,target=None,shift=0):
 z=json.loads((P/(f+'.json')).read_text());assert z['allow']=='acdgkuvw'
 h=F(z['floor']);seen=set();acc=h*o
 for t,key,num in z['terms']:
  assert (t,key)not in seen;seen.add((t,key));w=F(num);assert w!=0 and (t=='e' or t=='i' and w>0)
  if t=='e':row=k[key]
  elif key.startswith(('fineNt','tan/')):
   j=int(key[6:]if key.startswith('fineNt')else key[4:]);row=nn-(2*j+1)*N+j*(j+1)*o
  else:row=rs[key]
  acc+=w*row
 if target is None:
  t,key=z['pivot'];assert z['goal']=='contr' and t=='i'and(t,key)not in seen and h>0;target=-rs[key]
 else:assert z['goal']==f.split('-')[-1]
 assert len(acc)==len(target)==221 and acc==target
 tcap=sum(F(w) for t,tag,w in z['terms'] if (t,tag)==('i','maskCeil'))
 return h-shift*tcap,len(seen)
size=0;front=dict(r);front['maskCeil']=1000*o-W
mc=700
p=[]
for f,t in [('J',J),('N',N),('hiG226',-G)]:
 n,c=check('base-'+f,front,t,mc-1000);size+=c;p.append(ceil(n))
assert p==[18, 2615, -1752];s=15;d=44-s;L=p[1];K=-p[2];alpha=F(7,44);beta=F(7,18);off=(1-beta)*s+F(s*14,12)+F(1692,90)
rs=dict(r);rs['maskCeil']=mc*o-W;rs['minJActual']=J-p[0]*o;rs['smallF']=o-Fa;rs['trueNfloor']=N-L*o;rs['real226cap']=K*o-G
sig=F(25*s*(s-1)-18*ceil(F(5*s*s-27*s,18)),484)
M=(F(d,324)*(324*N+2*sum(j*j*y for j,y in a.items()))-nn)/(d-1)
for t,u in [(340, 1), (360, 1)]:
 z=F(44*t,s);x=F(u,4)*(1-alpha)*t/sig;A=L-z-d*x;assert A>=0
 # Subtracting the exact upper envelope gives (N-L)*beta*(K-G)>=0.
 rs[f'same/{t}/{u}']=M+(2*(beta*A+2*d*x*alpha)*G+2*(beta*K+off)*N+(z*t+d*x*x*sig-2*beta*K*L-2*off*(z+d*x))*o)/(d-1)
_,c=check('final',rs);size+=c
assert size==540
print('PASS full rank-38 unrestricted source absent only 020; ordinary016, 127 and 226 freely allowed; no-337 and marker positivity rows absent. Native,018,226 bounds',p,'; strict terminal; exact terms',size,'; actual 127+230>=',mc+1)
