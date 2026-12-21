#!/usr/bin/env python3
"""Exact 301-coordinate two-certificate audit for two native Hoffman cocliques intersecting in one site."""
from fractions import Fraction as F
from functools import cache
from math import isqrt
import sys,json,gzip,hashlib,tarfile
from pathlib import Path
here=Path(__file__).resolve().parent
def canon_hash(j):return hashlib.sha256(json.dumps(j,sort_keys=True,separators=(',',':')).encode()).hexdigest()
j=json.load(gzip.open(sys.argv[1],'rt'))
assert canon_hash(j)=='15399a77b63044ffd5edcd70166a30efda2f88f253bb81b4be3bfd39966ef7f8'
assert hashlib.sha256(Path(sys.argv[2]).read_bytes()).hexdigest()=='106053d67cff76f826801be417bd8bd93917487cdc6b2d6438704e87d94995d5'
S=json.load(tarfile.open(sys.argv[2],'r:gz').extractfile('stable38.json'))

# These four files are original public upstream source arrays, not third-party proof bundles.
names=('unres','convex','stock','joint')
expect=('cb563fb07cb43c016c60f2c3f3e2d75d95b76b5f888318771b590254fe6668c7','fa54659cb5d05514427fee9ec77dd9734e6b23ef96b9b21a5c326566b1ba0de5','03a9bfd15785074529e5a5e9a3a4692ff74444441d41ddbe66fd80d5a8c2446d','e4e56544616e3378621466664feafd268ef79ea14ac4d47db3d438047111e27f')
def read_records(fn,nm,sha):
 if tarfile.is_tarfile(fn):
  with tarfile.open(fn)as tf:
   leaf='duals.json.gz'if nm=='joint'else'certificates.json.gz';kk=[m for m in tf.getmembers()if m.name.rsplit('/',1)[-1]==leaf];assert len(kk)==1
   src=tf.extractfile(kk[0]).read()
 else:src=Path(fn).read_bytes()
 raw=gzip.decompress(src);assert hashlib.sha256(raw).hexdigest()==sha,nm
 return json.loads(raw)
sources={k:read_records(f,k,z)for f,k,z in zip(sys.argv[3:],names,expect)};assert len(sources)==4
sources['convex']=sources['convex'][18:]
geo={}
for dd in sources['stock']:
 for mode in ('i','e'):
  for lab,vec,nw in dd[mode]:
   if lab[0]=='color':
    key=mode+':'+json.dumps(lab[1],separators=(',',':'))
    if key in geo:assert geo[key]==vec
    geo[key]=vec
class Vec(tuple):
 def __add__(self,o):return Vec(x+y for x,y in zip(self,o))
 def __sub__(self,o):return Vec(x-y for x,y in zip(self,o))
 def __mul__(self,c):return Vec(x*c for x in self)
 __rmul__=__mul__
 def __neg__(self):return self*(-1)
V={k:Vec(map(F,v)) for k,v in S['v'].items()}
def possible(a,t):
    return (t >= 11*abs(a) and (t-a)%2 == 0 and not (a==0 and 0<t<14)
            and not (abs(a)==1 and t<=19) and not (abs(a)==2 and t==24))


def switch(z,n):
    a,t,k=z
    A,T,i=a+n, t+23*n*n+2*n*(7*k+2*a), k+3*n
    j=(A+4)//9
    return A-9*j, T-22*A*j+99*j*j, i+j


@cache
def orbit(z):
    seq=[switch(z,n) for n in range(-12,13)]
    seq += [(-a,t,-i) for a,t,i in seq]
    return min(seq,key=lambda z:(9*z[1]-11*z[0]**2,z))


@cache
def values(a,t):
    return tuple(k for k in range(-isqrt(t),isqrt(t)+1)
                 if 84*k*k+6*(4*k+2*a)**2+(3*k-9*a)**2<=84*t
                 and all(possible(*switch((a,t,k),n)[:2]) for n in range(-4,5)))


def admissible(z):
    for n in range(-5,6):
        a,t,k=switch(z,n)
        if not possible(a,t) or (t<100 and k not in values(a,t)):
            return False
    return True



def get(c,a,t):
 out=0*V['_o'];key=('C' if c else 'G')+'%d%02d'%(a,t)
 for i in values(a,t):
  z=orbit((a,t,i))
  if not admissible(z):continue
  if c:out+=V['nonneg'+str(('C',z))]
  else:
   out+=344*V['nonneg'+str(('W',z))]
   if (9*t-11*a*a)%7==0:out-=343*V['nonneg'+str(('C',z))]
 if key in V:assert out==V[key],key
 return out

iqu={k:Vec(map(F,w)) for k,w in j['ie']};v={k:Vec(map(F,w))for k,w in j['native'].items()};o=v['_o'];n=len(o);assert n==138
def addall(terms,base):return sum(terms,0*base)
S0=addall((a*v[k]for a,k in zip(get(1,2,36),S['basis'])),o)-693*o
T=v['C123']-99*o;E=693*iqu['atom770'];H=v['C222'];I=v['C028']-12*T+2*E;R=693*iqu['atom486']
L=v['C339']-231*o-22*H;Q=99*v["nonneg('C', (-4, 46, -1))"];J=L-Q;J1=T+E-693*iqu['atom3803'];J0=J-J1
assert 'C042' in v
eq={'_o':o,'A13_exact':8316*iqu['atom420']+1386*iqu['atom784']-196*I-1716*T+372*E}
for k in ('U018','U024','U026','U121','U228','U230'):eq[k]=v[k]
for k,z in geo.items():
 rr=addall((F(a)*iqu['atom'+i]for i,a in z.items()),o)
 (iqu if k.startswith('i:')else eq)['geom'+k]=rr
iqu['N14_cap']=4*o-v['G014']
iqu['integer.028.edge.excess']=R-26*T+6*E-2*I-280*o
iqu['R236Strong']=3*S0-21*T-8*E-J1-R
Z=3*S0-47*T-2*E-J1
# All retained special names not present in the reduced input are reconstructed above/below.
iqu['Ilo']=I-790*o
iqu['TminusE']=T-E
iqu['N337_floor']=v['G337']-97150*o
def check(tar,eq,iq,fn,expect):
 c=json.load(gzip.open(here/fn,'rt'));rhs=F(c['rhs']);assert rhs==F(expect)
 ac=0*tar;seen=set();ec=ic=0
 for tag,k,a in c['mult']:
  a=F(a);assert(tag,k)not in seen;seen.add((tag,k))
  if tag=='e':z=eq[k];ec+=1
  else: assert tag=='i' and a>0;z=iq[k];ic+=1
  ac=ac+a*z
 assert ac==tar and [a for tag,k,a in c['mult']if(tag,k)==('e','_o')]==[str(rhs)]
 print(fn,':',len(seen),'terms,',ec,'equations,',ic,'nonnegative rows;',len(tar),'exact coordinates;',rhs,'=>',-(-rhs.numerator//rhs.denominator))


def lift(x):return Vec(tuple(x)+(F(0),)*5)
c137=addall((a*v[k]for a,k in zip(get(1,1,37),S['basis'])),o)
eq={k:lift(x)for k,x in eq.items()};iq={k:lift(x)for k,x in iqu.items()}
o,R,T,E,H,J0,J1,Q,I,S0,C42,G337,C137=map(lift,[o,R,T,E,H,J0,J1,Q,I,S0,v['C042'],v['G337'],c137])
JP,M,B,D,P=(Vec((F(0),)*138+tuple(F(i==j)for j in range(5)))for i in range(5))
Q0=Q+J1-T-E;Sg=S0-17*T-3*J0-J1-2*Q0
U=3*S0-51*T-J1-3*J0+P
bad=6*J0+P+2*J1+6*Q0
n=8316*iq['atom2837']
eq['Bzero']=B
iq['t143.CF']=3*J0-3*B-M-D-P
iq['X.b']=B;iq['X.m']=M;iq['X.fr']=J0-JP-B;iq['t143.Dzero']=D
iq['t143.PF<=3Jp']=3*JP-P
iq['t143.Zwit']=n-3*J0-M+D
iq['t143.Zwitup']=3*J0+M-D+4*J1+Q0-n
iq['t143.R']=U+26*T-6*E-R
iq['C137grid']=7*C137-693*iq['atom786']-98*I+5*U-616*H
iq['C137-wholeSat236']=C137-14*I-129*T+27*E-154*H-D-(R-26*T+6*E)+bad+2*Sg
iq['Hcap']=3*o-H;iq['G016cap']=2310*o-lift(v['G016'])
iq['native042.generic.R']=C42-140*I+6*R-2310*H-10222*o-284*T+106*E
def sparse(row):
 return sum((F(a)*iq['atom'+str(i)]for i,a in row.items()),0*o)

# Stable 236-137 resource refinements.
Y=C137-14*I-129*T+27*E-154*H-D
iq['C137-all236-must']=Y-Sg
iq['C137edgesGG']=iq['C137grid']-U+3*Sg-159*T+29*E
iq['C137rareGG']=iq['C137edgesGG']-8*Sg+6*Y
iq['X.C42Rhf']=iq['native042.generic.R']-2*iq['X.fr']+2*M
eq['H=3']=H-3*o

eq['H=2']=H-2*o
eq['fixE']=E;eq['fixT13']=T-13*o;eq['fixT14']=T-14*o;eq['noQ']=Q
Ff=3*J0-3*B-M-D-P;X339=693*iq['atom3715'];K=693*iq['atom3660']
Vlo=6*J0+2*D-2*M-2*X339+Ff
iq['MxF9']=9*T-5*E-Ff-2*M
iq['no-overkill']=D-2*M
iq['new.native137.isolated236']=2*Y-5*Sg+K-2*P-2*Ff+7*T-E
nlo=[Sg,(5*Sg-K+2*P+2*Ff-7*T+E)*F(1,2),7*Sg-2*K+4*P+7*Ff+6*M-41*T+17*E,(8*Sg-2*K+4*P+2*Ff-T-6*E)*F(1,2)]
under=(0*o,Vlo)
for i,nnl in enumerate(nlo):
 for j,VV in enumerate(under):
  ij=str(i)+str(j)
  iq['fulljointn'+ij]=Y-nnl-VV
  for lab,up in [('U',U),('R',R),('K',K+6*J0-P+2*J1+4*Q0-3*E)]:
   gd=iq['C137grid']-5*U+4*up-159*T+29*E+K-2*P-Ff
   iq['newrareQ:'+ij+lab+'grid-GoodK']=gd-F(9,2)*(Sg+nnl)-6*VV+6*Y
   iq['rareQ:'+ij+lab+'grid-GoodK']=gd-6*Sg-3*nnl-6*VV+6*Y
   iq['newrareNoQ:'+ij+lab+'grid-GoodK']=gd-6*Sg-4*nnl-6*VV+6*Y

# Apply the unchanged 179-column published fixed-Hoffman angle equations.
from types import SimpleNamespace
axns={};prev=sys.argv[:];sys.argv=['angle_rows.py',prev[2]]
exec(compile((here/'angle_rows.py').read_text(),'angle_rows.py','exec'),axns);sys.argv=prev
a=SimpleNamespace(**axns)
assert len(a.cols)==179
ac=[i for i,tag in enumerate(a.cols)if tag[0]!='x'];assert len(ac)==158
W=301
def ext(w): assert len(w)==143;return Vec((*w,)+(F(0),)*158)
oall=ext(o)
ll={}
for i,k in enumerate(a.cols):
 if k[0]=='x':ll[i]=ext(lift(v[a.S['basis'][k[1]]]))
 else:ll[i]=Vec((F(0),)*143+tuple(F(j==i) for j in ac))
wE={};wI={'axis:nn:'+str(i):ll[i]for i in ac}
for mode,rows in [('e',a.eq),('i',a.ub)]:
 for j,(row,b) in enumerate(rows):
  n=sum((F(c)*ll[i]for i,c in row.items()),-F(b)*oall)
  (wE if mode=='e'else wI)['axis:'+mode+':'+str(j)]=n if mode=='e'else -n
def row(t,k,d):
 if k=='fixed-delta':assert t=='e';return ll[a.idx[('delta',)]]-d*oall
 if k.startswith('axis:'):return (wE if t=='e'else wI)[k]
 if k.split(':')[0] in sources:
  name,cert,mode,ix=k.split(':');assert t==mode
  lab,z,old_weight=sources[name][int(cert)][mode][int(ix)]
  assert lab[0] in ('color','cone') and z is not None
  return ext(sparse(z))
 return ext((eq if t=='e'else iq)[k])

for target,nm,expected in [(E,'positive-edges','-31904962014171424724729425738459596/17999972615733528535945710683090785'),(T,'true123','12400279610843217240929052669944/1016678048907241924502144299967')]:
 c=json.loads(gzip.decompress((here/(nm+'.json.gz')).read_bytes()))
 sg=-1 if nm=='positive-edges'else 1;k0=F(c['c'])
 assert c['s']==sg and k0==F(expected)
 ac=k0*oall
 cutwe=F(0)
 for kind in ('i','e'):
  for k,x in c[kind].items():
   x=F(x);assert x and k not in ('_o','H=3','fixT13','fixT14','noQ')
   if kind=='i':
    assert x>0
    if 'grid-GoodK'in k:cutwe+=x
   elif nm=='positive-edges':assert k!='fixE'
   ac+=x*row(kind,k,1)
 assert ac==sg*ext(target) and len(ac)==301
 print(nm,':',len(c['i']),'positive +',len(c['e']),'signed; all 301 coordinates exact;',sg,'target >=',k0)
 if sg==-1:
  assert 0< -k0 < 2
  print('E nonnegative and even by the marked-edge involution: E=0.')
 else:
  assert cutwe==F(7153303237628095963295935838,1016678048907241924502144299967)
  assert k0>0 and 285*cutwe>1
  print('extra multiplier 285 gamma =',285*cutwe,'> 1. Impossible: T >=',k0,'+ 285 gamma T.')
