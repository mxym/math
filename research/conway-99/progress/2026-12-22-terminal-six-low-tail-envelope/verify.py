#!/usr/bin/env python3
"""Exact terminal-six lower-tail envelope on the terminal six-type face; standard library."""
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

# Two new physical rows, plus the prior J0 double-shared-zero bound.
Ffail=3*J0-M-D-P
X339=693*iq['atom3715']
iq['new.native339.PZZ']=12*J0+8*J1+4*Q+4*Q0-2*X339-2*P-Ffail
iq['new.native137.full236']=C137-14*I-129*T+27*E-154*H-D-Sg
iq['no-overkill']=D-2*M
iq['Tlo']=T
iq['new.grid-U']=iq['C137grid']-2*P-X339+26*T-6*E
iq['new.grid-I']=iq['C137grid']-5*U+25*I-2*P-X339+26*T-6*E
iq['old.F<=7T']=7*T-3*E-Ffail
Vlo=6*J0+2*D-2*M-2*X339+Ffail
K236=693*iq['atom3660']
base136=iq['new.native137.full236']
iq['new.full236-V']=base136-Vlo
iq['new.native137.isolated236']=2*base136-3*Sg+K236-2*P-2*Ffail+7*T-E
iq['new.native137.full-isolate']=base136-6*Sg+2*K236-4*P-7*Ffail-6*M+41*T-17*E
iq['old.native028.edge-cap']=5*I+26*T-6*E-R
iq['Elo']=E

Y=base136+Sg
Ksub=K236-2*P-Ffail
for label,ru in [('I',5*I),('U',U),('R',R)]:
    gd=iq['C137grid']-5*U+4*ru+Ksub-159*T+29*E
    iq['new_rare_'+label+'K']=gd-8*Sg+6*Y
    iq['new_rareV_'+label+'K']=gd-8*Sg+6*Y-6*Vlo
iq['new.isolate-positive-matching']=2*Y-8*Sg+2*K236-4*P-2*Ffail+T+6*E


# Additional disjoint true-123 reflected positive-double pool and stronger
# genuine236 isolate deficit; K/S's raw stock is the directly marked negative cap.
Saxis=8316*iq['atom2837']
iq['R-K-S-comp']=K236-Saxis+6*J0+2*J1+4*Q0+26*T-9*E-R
for label,ru in [('I',5*I),('U',U),('R',R)]:
 for name in ('new_rare_','new_rareV_'):
  key=name+label+'K'
  iq[key+'.123-stock']=iq[key]-633*T+127*E


G=8316*iq['atom2837']-P-Ffail-2*M
iq['native339.GXlo']=G
Vlo2={'.Vzero':0*o,'.Vdef1':Vlo+4*J1+8*Q0-2*E,
      '.Vdef2':Vlo+4*J1+9*Q0-G,
      '.Vdef3':Vlo+4*J1+11*Q0-3*G,'.Vdef4':2*Q0,'.Vdef5':3*Q0-G}
vl={'':Vlo,**Vlo2}
W=7*Sg+9*T+3*E+18*J0+6*J1+11*Q0-2*R-2*D
Ws={'base':W,'SQ':W+G-2*E}
for wtag,ww in Ws.items(): iq['C137-whole-defect-'+wtag]=Y-ww
Kreb=4*M+3*E+G
N0=W-Vlo-8*J1-4*(Q-Q0)-11*Q0
nlo=[
 Sg,
 F(1,2)*(5*Sg-K236+Kreb+2*P+2*Ffail-7*T+E),
 7*Sg-2*K236+2*Kreb+4*P+7*Ffail+6*M-41*T+17*E,
 4*Sg-K236+Kreb+2*P+Ffail-F(1,2)*(T+6*E),
 N0, N0+2*(G-2*E),
]
def bare(ru):
 return iq['C137grid']-5*U+4*ru+Ksub-792*T+156*E-Kreb
for j,ng in enumerate(nlo):
 for suf,vq in vl.items():
  iq['C137-two-disjoint-'+str(j)+suf]=Y-ng-vq
  for label,ru in [('I',5*I),('U',U),('R',R)]:
   iq['rare123-grid-iso'+str(j)+label+suf]=bare(ru)-F(9,2)*(Sg+ng)+6*Y-6*vq
for label,ru in [('I',5*I),('U',U),('R',R)]:
 for wtag,ww in Ws.items():
  for suf,vq in Vlo2.items():
   iq['exactW.rare.'+label+wtag+suf]=bare(ru)-F(9,2)*Sg+F(15,2)*Y-6*ww-F(3,2)*vq

# Actual native123 common-zero slots (including the even-degree remainder
# after deleting paired zero witnesses).
iq['native123.zero-common.FM']=9*T-5*E-Ffail-2*M
iq['native123.zero-parity.M']=7*T-3*E-2*M
iq['native123.zero-common.FplusM']=8*T-4*E-Ffail-M


for lab,ru in [('I',5*I),('U',U),('R',R)]:
    good0=iq['C137grid']-5*U+4*ru-792*T+156*E+F(7,2)*Sg
    for j,ng in enumerate(nlo):
        for suf,vq in vl.items():
            iq['good-real.rare.'+str(j)+lab+suf]=good0-F(9,2)*Sg-5*ng+6*Y-6*vq
    for wtag,ww in Ws.items():
        for suf,vq in Vlo2.items():
            iq['good-real.W.rare.'+lab+wtag+suf]=good0-F(9,2)*Sg+7*Y-6*ww-vq
iq['shell.GC.1.23']=lift(v['G123']-v['C123'])
iq['C137edgesGGold']=iq['C137grid']-U+3*Sg-159*T+29*E
for lab,ru in [('I',5*I),('U',U),('R',R)]:
    no_rare=iq['C137grid']-5*U+4*ru-792*T+156*E
    iq['raw137.edge-base.K.'+lab]=no_rare+Ksub-Kreb
    for j,ng in enumerate(nlo): iq['raw137.edge-base.N.'+lab+str(j)]=no_rare+F(1,2)*(7*Sg-ng)




def branch(q,t):
    ee=dict(eq)
    ee.pop('_o')
    ee.update({'H=0':H,'Q='+str(q):Q-q*o,'T='+str(t):T-t*o,'E=0':E})
    ii=dict(iq)
    ii['native339.F.atmost.one']=D-2*M-Ffail
    if t==0:
        ee.update({'F=0':Ffail,'M=0':M,'Qadj=0':Q-Q0})
        nn=[nlo[0],nlo[1]+F(1,2)*G,nlo[2]+2*G,nlo[3]+G,nlo[4],nlo[5]]
        kk=Kreb+G
        vv=dict(vl)
        vv['.Vdef5']=3*Q0+G
        ii['native339.PZZ.Tzero']=ii['new.native339.PZZ']-4*G
    else:
        nn=list(nlo)
        kk=Kreb
        vv=dict(vl)
    zl={'z0':0*o}
    if t:
        zl.update({'z1':9*T-2*M-Ffail-Q0,'z2':9*T-2*M-Ffail-G,'z3':2*T-2*M})
        nn.extend(Sg+3*z for k,z in zl.items() if k!='z0')
    for j,ng in enumerate(nn):
        for sn,vs in vv.items():
            ii['C137-two-disjoint-'+str(j)+sn]=Y-ng-vs
        for lab,ru in [('I',5*I),('U',U),('R',R)]:
            base=iq['C137grid']-5*U+4*ru-792*T+156*E
            for zn,zz in zl.items():
                for kn,good,eta in [('K',Ksub-kk-2*zz,F(0)),('N',F(1,2)*(7*Sg-ng),F(3,2))]:
                    bb=base+good
                    nm=str(j)+lab+zn+kn
                    ii['raw137.edge-base.'+nm]=bb-eta*zz
                    for sn,vs in vv.items():
                        rare=F(9,2)*(Sg+ng)-6*Y+6*vs+(F(3,2)+eta)*zz
                        ii['raw137.rare.'+nm+sn]=bb-rare
                        if q<=6:
                            paired=(6*Sg+4*ng-6*Y+6*vs+(2+eta)*zz if q==0 else F(21,2)*Sg+F(5,2)*ng-9*Y+6*vs+(F(7,2)+eta)*zz-48*(q*q//3)*o)
                            ii['raw137.paired.'+nm+sn]=bb-paired
    for lab,ru in [('I',5*I),('U',U),('R',R)]:
        base=iq['C137grid']-5*U+4*ru-792*T+156*E
        for kn,good,eta in [('K',Ksub-kk,F(0)),('N',F(7,2)*Sg,F(1,2))]:
            bb=base+good
            for wn,wnw in [('Q',W),('G',W+G-2*E)]:
                for sn,vs in vv.items():
                    for md,alpha,cS,cY,cq in [('rare',F(9,2),F(9,2),F(6),0),(('paired',F(4),F(6),F(6),0) if q==0 else ('paired',F(5,2),F(21,2),F(9),48*(q*q//3)))]:
                        al=alpha+eta
                        ii['raw137.W'+md+lab+kn+wn+sn]=bb-cS*Sg+(cY+6-al)*Y-6*wnw-(6-al)*vs+cq*o
    if t==0:
        for nm in list(ii):
            if nm.startswith('raw137.'):
                ii[nm+'.u6g']=ii[nm]-Y+W+G
                ii[nm+'.u6q']=ii[nm]-Y+W+Q0
        ll=lambda x:x
        ff=0*o
    else:
        ll=lambda x:Vec(tuple(x)+(F(0),))
        ff=Vec((F(0),)*len(o)+(F(1),))
        ee={k:ll(x)for k,x in ee.items()}
        ii={k:ll(x)for k,x in ii.items()}
    O,RR,TT,SS,JJ,QQ,PP,DD,MM,FF,GG,KK,WW,YY,XX,UU,JJ1=map(ll,[o,R,T,Sg,J0,Q0,P,D,M,Ffail,G,K236,W,Y,X339,U,J1])
    z=9*TT-2*MM-FF-ff if t else 0*O
    n=(7*SS+4*(PP+GG)-3*TT+6*MM+3*FF-ff-2*KK if t else
       7*SS-2*RR+4*(PP+GG)+2*XX)
    good=(KK-18*TT-JJ1-2*(PP+GG)+FF+3*ff if t else RR-2*(PP+GG)-XX)
    vp=WW+GG-n
    vs=WW-QQ+2*GG-n
    u=2*JJ-F(2,3)*DD-F(1,3)*FF-F(2,3)*MM-vs+2*QQ
    ii['E0.FQlo']=ff
    ii['E0.FQhi.G']=GG-ff
    ii['E0.FQhi.Q0']=QQ-ff
    ii['E0.Zlo']=z
    ii['E0.Zisolates']=n-SS-3*z
    ii['E0.Q0.G']=QQ-GG
    ii['E0.zeroCap236']=6*TT+JJ1-FF-ff
    ii['E0.parity.real_vs']=vs-2*QQ
    ii['E0.occupancy.iso']=n-SS-3*z-3*u
    ii['E0.occupancy.GoodK']=2*good-9*SS+3*n-3*z-4*u
    ii['E0.good.raw.137.edge']=ll(iq['C137grid'])-5*UU+4*RR-792*TT+156*ll(E)+good
    ii['E0.good.raw.137.rare']=ii['E0.good.raw.137.edge']-F(9,2)*(SS+n)+6*YY-6*vp-F(3,2)*z
    return ee,ii,ll(sparse({})),O,ll


@cache
def build_case(t,e,q):
    ts=1 if t==-1 else 0
    ee0,ii0,_,_,li=branch(q,ts)
    if t==-1:ee0.pop('T=1')
    t=ts
    # t=0 retains 143+13 coordinates; t=1 has the exact F_Q axis,
    # eleven pairing masks, six non-PPP categories and exception count.
    N0=(147 if e else 143+t)
    exn=13 if t==0 else 18
    def ext(v):return Vec(tuple(v)+(F(0),)*(N0+exn-len(v)))
    ee={k:ext(v)for k,v in ee0.items()}
    ii={k:ext(v)for k,v in ii0.items() if not e or not k.startswith('E0.')}
    if e:
        ee.pop('E=0')
        ee['E='+str(e)]=ext(E-e*o)
    O,RR,TT,SS,JJ,QQ,PP,DD,MM,FF,GG,KK,WW,YY,XX,UU,JJ1,BB,EE=map(ext,[o,R,T,Sg,J0,Q0,P,D,M,Ffail,G,K236,W,Y,X339,U,J1,G337,E])
    ids=[Vec((F(0),)*N0+tuple(F(i==j)for j in range(exn)))for i in range(exn)]
    ms=ids[:11]
    deck=((0,6,6),(1,4,2),(2,3,0),(2,2,2),(2,2,0),(3,3,0),(3,1,0),(4,1,0),(4,0,0),(5,0,0),(6,0,0))
    actual=set()
    for a in range(8):
     for b in range(8):
      p1=sum((m & ~(1<<k))==0 for m in (a,b) for k in range(3))
      u=2*sum(((a|b)&~(1<<k))==0 for k in range(3))
      actual.add((a.bit_count()+b.bit_count(),p1,u))
    assert len(deck)==len(actual) and set(deck)==actual
    JD=2*sum(ms,0*O)
    VD=2*sum((b*m for (b,_,_),m in zip(deck,ms)),0*O)
    P1=sum((p*m for (_,p,_),m in zip(deck,ms)),0*O)
    US=sum((u*m for (_,_,u),m in zip(deck,ms)),0*O)
    for i,x in enumerate(ids):ii['Deck.pos.'+str(i)]=x
    if not t:
        DDP,EX=ids[11:]
        DPP=(3*(JJ-JD)-DD-DDP)*F(1,2)
        DDD=(DD-(JJ-JD)-DDP)*F(1,2)
        N=7*SS-2*RR+4*(PP+GG)+2*XX
        RG=RR-2*(PP+GG)-XX
        Z=0*O
        ii['Deck.DPPpos']=DPP
        ii['Deck.DDDpos']=DDD
        par=2*(DPP+DDP)
        ee['E0.T0.Kexact']=KK-RR+XX
        SQ=GG
    else:
        Qbad=Vec((F(0),)*143+(F(1),)+(F(0),)*exn)
        DDD,DDP,DDF,DPP,DFP,DDM,EX=ids[11:]
        ee['Deck.J0.parts']=JJ-JD-DDD-DDP-DDF-DPP-DFP-DDM
        ee['Deck.D.parts']=DD-3*DDD-2*DDP-2*DDF-DPP-DFP-2*DDM
        ee['Deck.F.parts']=FF-DDF-DFP
        ee['Deck.M.parts']=MM-DDM
        N=7*SS+4*(PP+GG)-3*TT+6*MM+3*FF-Qbad-2*KK
        RG=KK-18*TT-JJ1-2*(PP+GG)+FF+3*Qbad
        Z=9*TT-2*MM-FF-Qbad
        par=2*(DPP+DDP)+DDF+DFP
        SQ=GG
        if e:
            AA,Qbad,CC,LL=[Vec((F(0),)*143+tuple(F(i==j)for j in range(4))+(F(0),)*exn) for i in range(4)]
            SQ=GG-AA
            Z=9*TT-5*EE-2*MM-FF-AA-Qbad
            RG=KK-18*TT+6*EE-JJ1-2*(PP+GG)+FF+3*(AA+Qbad)+CC+LL
            N=7*SS+4*(PP+GG)-3*TT+7*EE+6*MM+3*FF-Qbad-3*AA-2*KK-2*LL
            vsp=WW-QQ+2*SQ-N
            vp=WW+SQ-N
            ulo=2*JJ-F(2,3)*DD-F(1,3)*FF-F(2,3)*MM-vsp+2*QQ
            ii['EG.aux.S1lo']=AA
            ii['EG.aux.FQlo']=Qbad
            ii['EG.aux.FQhi']=SQ-Qbad
            ii['EG.aux.Clo']=CC
            ii['EG.aux.Cphi']=JJ1-CC
            ii['EG.aux.Llo']=LL
            ii['EG.aux.SQlo']=SQ
            ii['EG.C0']=6*TT-2*EE+JJ1-CC-FF-Qbad
            ii['EG.aux.Lphi']=EE-LL
            ii['EG.Zlo']=Z
            ii['EG.aux.SQhi']=QQ-SQ
            ii['EG.aux.CpE']=2*EE-CC
            ii['EG.occupancy.iso.0']=N-SS-3*Z-3*ulo
            ii['EG.good.raw.137.edge']=ii['C137grid']-5*UU+4*RR-792*TT+156*EE+RG
            ii['EG.good.raw.137.rare']=ii['EG.good.raw.137.edge']-F(9,2)*(SS+N)+6*YY-6*vp-F(3,2)*Z
    VS=WW-QQ+2*SQ-N
    ii['Deck.parity']=VS-VD-2*QQ-par
    ii['Deck.E.private']=F(1,2)*(VS-VD-2*QQ)-EX
    I0=ext(I)
    Ru=RR if not t else (RR-26*TT+6*EE if e else RR-24*TT-2*JJ1)
    ii['Deck.E.e4']=F(1,2)*(5*I0-Ru)-EX
    pLo=3*JJ-DD-FF-MM-VS+2*QQ
    uLo=2*JJ-F(2,3)*DD-F(1,3)*FF-F(2,3)*MM-VS+2*QQ
    if not e:
        ii['E0.direct.P1both.service']=N-SS-pLo-uLo+DD+2*QQ-GG
        ii['E0.direct.P1both.K']=2*RG-9*SS+3*N-2*(pLo+uLo-DD-2*QQ+GG)
        ii['E0.HalfDef.known.iso']=N-SS+F(1,2)*(5*I0-Ru)-pLo-uLo
        ii['E0.HalfDef.known.good']=2*RG-9*SS+3*N-2*(pLo+uLo)+(5*I0-Ru)
    ii['Deck.pay.iso.usable']=N-SS-3*Z-3*US
    ii['Deck.pay.iso.direct']=N-SS-3*Z-P1-US+EX
    ii['Deck.pay.good.direct']=2*RG-9*SS+3*N-3*Z-2*(P1+US-EX)
    ii['rho.permask']=N-SS-3*Z-3*JD+VD
    ii['rho.common']=WW-SS-3*QQ+2*SQ-3*JJ+DD+(2*FF+MM-3*Z if t else 0*O)
    if t:
        ii['Tlo.branch']=TT-O
        ii['T.bound']=TT-(e if e else 1)*O
        ii['T.top']=(5 if e else (4,4,3,2)[q])*O-TT
    else:
        rh=sum((max(0,6-2*b)*m for (b,_,_),m in zip(deck,ms)),0*O)
        ii['rho.exact-table']=N-SS-rh
        ii['rho.exact-table.usable.iso']=N-SS-rh-US
        ii['rho.exact-table.usable.good']=2*RG-9*SS+3*N-2*(rh+US)
        ii['rho.with-m4.iso']=N-SS-rh-US-ms[4]
        ii['rho.with-m4.good']=2*RG-9*SS+3*N-2*(rh+US+ms[4])
    opts={'empty':-O,'minB':BB,'maxB':-BB,'minQG':GG,'maxJ0i':-JJ,'minJ0i':JJ,'maxDDP':-DDP,'maxMask5':-ms[5],'maxJd0':-JD,'minJd0':JD}
    return ee,ii,opts,O,ext

def verify(r):
    assert (r['H'],r['GX'])==(0,-1)
    t,e,q=r['T'],r['E'],r['Q']
    assert t in (0,-1) and e in (0,2,4) and 0<=q<=3
    assert (not e or t==-1) and (e!=4 or q<=2)
    ee,ii,opts,O,ex=build_case(t,e,q)
    target=r['target']
    rhs=F(r['rhs'])
    out=0*O
    seen=set();ni=ne=normal=0
    for m,k,a in r['mult']:
        a=F(a)
        assert m in ('e','i') and (m,k) not in seen
        seen.add((m,k))
        if ':' in k and k.split(':',1)[0] in sources:
            name,cert,mode,off=k.split(':')
            assert mode==m
            lab,form,wt=sources[name][int(cert)][mode][int(off)]
            assert lab[0] in ('cone','color') and form is not None
            if m=='e':assert lab[0]=='color'
            else:assert F(wt)>0
            z=ex(sparse(form))
        elif m=='i':
            assert k not in ('conditional.floor','N337_floor')
            z=ii[k]
        elif k=='_o':
            assert target!='empty' and a==rhs
            normal+=1
            z=O
        else:z=ee[k]
        if m=='i':
            assert a>0
            ni+=1
        else:
            assert a!=0
            ne+=1
        out+=a*z
    assert len(out)==(165 if e else (162 if t else 156)) and out==opts[target],(t,target)
    assert normal==(0 if target=='empty' else 1)
    print('Q='+str(q),'T='+str(t),'E='+str(e),target,rhs,'on',len(out),'coordinates;',ni,'positive and',ne,'signed terms')
    return rhs

hashes=["79f5ecb80ea957cde4a35cd6a3bed2107684225b67cf8452cf021d487ead94dd","47efedef9ab76212e91525a0d4b207ffed0d18e8127e5025b4f0097f3df9c820","ccc41bcfdfafc76b5344aed5ea48db3f91060ae0cd6e7eb0fc7454f7bea7ac4b","1f6427379db1f89a02cd89dc067f1f93abfc9058b30f90660d9276a3afb3c029","70b5c9f950e3e463a0609b52d1d33d2c6699ac3ea9d2e0e749a8337da9678f41","e993935360807c44daca2f02add91b899310524ca3b73ca7a42844aecf5874e3","17326e818f4419d1605f6e5aaa0375dff3b15b5d4a17147d9b066095dbbf74c1"]
rr=[]
for i,expected in enumerate(hashes,1):
    p=here/('H0-low-tail-envelope-part'+str(i)+'.json.gz')
    assert hashlib.sha256(p.read_bytes()).hexdigest()==expected
    rr.extend(json.load(gzip.open(p,'rt')))
wanted={}
for q in range(4):
    wanted[(q,0,0)]={'minB','maxB'}
    wanted[(q,-1,0)]={'minB','maxB'}
    wanted[(q,-1,2)]={'empty'} if q in (0,3) else {'minB','maxB'}
for q in range(3):wanted[(q,-1,4)]={'empty'}
seen={}
for r in rr:
    kk=(r['Q'],r['T'],r['E'])
    mm=r['target']
    assert kk in wanted and mm in wanted[kk] and mm not in seen.setdefault(kk,set())
    seen[kk].add(mm)
    val=verify(r)
    assert (mm=='empty' and val==-1) or (mm=='minB' and val>99290) or (mm=='maxB' and val>-100368)
assert seen==wanted
print('All lower-tail branches covered: 99291<=G337<=100367, including the previously certified Q=4 slice.')
