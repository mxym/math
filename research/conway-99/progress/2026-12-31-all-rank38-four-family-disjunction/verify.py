"""Coupled 018/actual-native-frame contradiction. Only exact rational arithmetic."""
from pathlib import Path
from fractions import Fraction as F
from itertools import product
import json,runpy
P=Path(__file__).resolve().parent;ss=runpy.run_path(str(P/'source.py'));src=ss['matrices'](True);r,k,N,J,nn,a,v,Fa,o=ss['support'](src,'cgkv',True)
assert 'B0'not in k and {t[4:]for t in k if t.startswith('abs/')}==set('daluw')
assert not any(t.startswith(('active/','positive/'))for t in r)
ar=src[6];G=ar['G226'];S0=ar['C123']-99*o;H=ar['C028']/2;h=6*S0-693*r['atom770'];c4=v['c',4];r['smallF']=o-Fa
k['c0zeroCap']=r['atom2857'];k['c0oneTriangle']=693*172*r['atom3808']-G;r['c0bound']=2772*o-G
u=30;q=F(5*(2*u+1)-27,18)*J-F(5*u*(u+1),18)*o;r['q226C/30']=3*(H-q)+3*h+G/2-c4
j,s,d=25,18,26;mrate=F(36,25);nlo,nhi,gmax=2725,3347,1244
for i in range(j+1):
 rk=max(0,i if i<=5 else 0,min(i-1,12),min(i-3,15),min(i-4,18))
 assert 18-rk<=F(18,j)*(j-i)
# Work with the unscaled centered native Gram; the single-contact trace is exactly alpha.
sq=F(22)-F(22*22,99);off1=F(1)-F(22*22,99);off8=F(8)-F(22*22,99)
alpha=F(49,18)/sq;assert alpha==F(7,44)
q18=(99*4**2-22*s-s*(s-1))//14;assert q18==63 and 22*s==4*99
sigma=((s*(s-1)-2*q18)*off1**2+2*q18*off8**2)/sq**2
t=660;x=(1-alpha)*t/sigma;z=F(44,s)*t
assert (sigma,x,nlo-d*x-z)==(F(1629,121),F(22385,543),F(21625,543))
C=F(44,s)*t*t+d*x*x*sigma;shift=d*x*(1-alpha)+z
# Independent degree-two identity: both correction envelopes exceed the exact
# block correction by three nonnegative slack terms and the chosen NG envelope.
for n,g,tt,mm in product(range(3),repeat=4):
 exact=2*n*tt-F(44,s)*tt*tt+2*d*x*(alpha*mm-tt)+d*x*x*sigma
 for env in [nhi*g,nlo*g+gmax*(n-nlo)]:
  out=2*mrate*(env-shift*g)+C
  sl=F(44,s)*(tt-t)**2+2*(n-d*x-z)*(mrate*g-tt)+2*d*x*alpha*(mrate*g-mm)+2*mrate*(env-n*g)
  assert out-exact==sl
norm=324*N+2*sum(i*i*ax for i,ax in a.items());moment=(F(d,324)*norm-nn)/(d-1)
r['pairSoftA/660/2']=moment+(2*mrate*(nhi-shift)*G+C*o)/(d-1)
r['pairSoftB/660/2']=moment+(2*mrate*((nlo-shift)*G+gmax*(N-nlo*o))+C*o)/(d-1)
z=json.loads((P/'final.json').read_text());assert z['goal']=='contr'and z['allow']=='cgkv'
val=F(z['floor']);assert val>0;seen=set();acc=val*o
for ty,key,w in z['terms']:
 assert (ty,key)not in seen;seen.add((ty,key));w=F(w);assert w and (ty=='e' or ty=='i' and w>0)
 if ty=='e':row=k[key]
 elif key.startswith(('tan/','fineNt')):
  t=int(key[4:]if key.startswith('tan/')else key[6:]);row=nn-(2*t+1)*N+t*(t+1)*o
 else:row=r[key]
 acc+=w*row
ty,key=z['pivot'];assert ty=='i'and(ty,key)not in seen and len(acc)==221 and acc==-r[key]and len(seen)==97
print('PASS 25-label greedy basis; selected q>=63; mixed-square',sigma,'paired trace',alpha,'positive coefficient',nlo-d*x-F(44,s)*660,'162 interpolation identities',flush=True)
print('PASS 97 exact terms in 221 coordinates; at least one of genuine 020,125,127,230 exists at rank 38',flush=True)
