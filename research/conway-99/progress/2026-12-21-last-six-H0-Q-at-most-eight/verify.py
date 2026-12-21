#!/usr/bin/env python3
"""Exact 143-coordinate H=0 census envelope on the terminal six-type face; standard library."""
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


def branch(q,fl):
    ee=dict(eq)
    ee['H=0']=H
    if q>=0:
        ee['Q='+str(q)]=Q-q*o
    ii=dict(iq)
    if q<0:
        ii['Qfloor=7']=Q-7*o
    if fl:
        assert q<0 and fl==100000
        ii['conditional.floor']=G337-fl*o
    ii['native339.F.needs.D']=2*D-4*M-Ffail
    for j,ng in enumerate(nlo):
        for sn,uu in [('Q0',Q0),('GX',G)]:
            nm=str(j)+sn+'z0'
            # The two weaker no-double rows are retained when their supports
            # are shorter; the stronger rows use the same physical counts.
            ii['D0.usable-twopath.'+nm]=2*W-2*Q0+5*uu-ng-Sg-3*J0+5*D+5*Ffail-7*M
            ii['D0.usable-twopath.parity.'+nm]=2*W-6*Q0+5*uu-ng-Sg-3*J0+3*D+F(7,2)*Ffail-3*M
            ii['D0.usable-twopath-K.'+nm]=2*K236+4*W-12*Q0+10*uu-6*J0+6*D+5*Ffail-14*M-4*P-9*Sg-ng-6*E-2*G
            # One-sided single-path orientations give a nonsaturated fifth
            # edge or pay one missing edge from the 5-per-field budget.
            ii['D0.onesided.isolate.'+nm]=5*I-R+26*T-6*E+2*W-6*Q0+5*uu-ng-Sg-6*J0+2*D+4*Ffail+2*M+P
            # Same-source joint parity and bad-path budget, plus disjoint
            # private/fifth reversals. Use Z>=0 without an E=0 hypothesis.
            ii['D0.nonsaturation-joint.'+nm]=3*W-9*Q0+F(15,2)*uu-2*ng-Sg-F(9,2)*J0+F(3,2)*D+F(9,2)*Ffail+F(3,2)*M
            ii['D0.nonsaturation-joint.K.'+nm]=2*K236+4*W-12*Q0+10*uu-6*J0+2*D+4*Ffail-6*M-4*P-9*Sg-ng-6*E-2*G
            ii['D0.nonsaturation-strong.'+nm]=6*W-18*Q0+15*uu-5*ng-Sg-9*J0+3*D+9*Ffail+3*M
            ii['D0.nonsaturation-strong.K.'+nm]=2*K236+8*W-24*Q0+20*uu-12*J0+4*D+10*Ffail-4*M-4*P-9*Sg-5*ng-6*E-2*G
        if q>=0:
            # Fixed-q old rare budget, in the N (true good edge) form.
            for lab,ru in [('I',5*I),('U',U),('R',R)]:
                base=iq['C137grid']-5*U+4*ru-792*T+156*E+F(1,2)*(7*Sg-ng)
                for sn,vs in vl.items():
                    pp=(6*Sg+4*ng-6*Y+6*vs if q==0 else
                      F(21,2)*Sg+F(5,2)*ng-9*Y+6*vs-48*(q*q//3)*o)
                    ii['raw137.paired.'+str(j)+lab+'z0N'+sn]=base-pp
    if q>=0:
        for lab,ru in [('I',5*I),('U',U),('R',R)]:
            base=iq['C137grid']-5*U+4*ru-792*T+156*E+F(7,2)*Sg
            cS,cY,al,cq=(F(6),6,F(9,2),0) if q==0 else (F(21,2),9,F(3),48*(q*q//3))
            for wn,ww in [('Q',W),('G',W+G-2*E)]:
                for sn,vs in vl.items():
                    ii['raw137.Wpaired'+lab+'N'+wn+sn]=base-cS*Sg+(cY+6-al)*Y-6*ww-(6-al)*vs+cq*o
    return ee,ii

def tzero(ee,ii):
    ee.update({'T=0':T,'E=0':E,'F=0':Ffail,'M=0':M,'Qadj=0':Q-Q0})
    nn=[nlo[0],nlo[1]+F(1,2)*G,nlo[2]+2*G,nlo[3]+G,nlo[4],nlo[5]]
    kk=Kreb+G
    vv=dict(vl)
    vv['.Vdef5']=3*Q0+G
    ii['native339.PZZ.Tzero']=ii['new.native339.PZZ']-4*G
    for j,ng in enumerate(nn):
        for sn,uu in [('Q0',Q0),('GX',G)]:
            nm=str(j)+sn+'z0'
            ii['D0.nonsaturation-joint.'+nm]=3*W-9*Q0+F(15,2)*uu-2*ng-Sg-F(9,2)*J0+F(3,2)*D+F(9,2)*Ffail+F(3,2)*M
        for sn,vs in vv.items():
            ii['C137-two-disjoint-'+str(j)+sn]=Y-ng-vs
        for lab,ru in [('I',5*I),('U',U),('R',R)]:
            bb=iq['C137grid']-5*U+4*ru-792*T+156*E+Ksub-kk
            nm=str(j)+lab+'z0K'
            for sn,vs in vv.items():
                zz=bb-F(9,2)*(Sg+ng)+6*Y-6*vs
                ii['raw137.rare.'+nm+sn]=zz
                ii['raw137.rare.'+nm+sn+'.u6g']=zz-Y+W+G
                ii['raw137.rare.'+nm+sn+'.u6q']=zz-Y+W+Q0

rows=json.load(gzip.open(here/'H0-Q8-high-tail.json.gz','rt'))
assert [(r['H'],r['Q'],r['T'],r['E'],r['GX'],r['target'])for r in rows]==[(0,9,-1,-1,-1,'maxT'),(0,9,0,0,-1,'empty')]
for j,r in enumerate(rows):
    # The discovery used Q=9. No Q-dependent row is retained: move its
    # multiplier to the target to certify an affine inequality for every Q.
    ee,ii=branch(-1,0)
    del ii['Qfloor=7']
    if j:
        tzero(ee,ii)
    seen=set();out=0*o;ni=ne=0
    qq=None
    for m,k,a in r['mult']:
        a=F(a)
        assert m in ('e','i') and (m,k) not in seen
        seen.add((m,k))
        if (m,k)==('e','Q=9'):
            assert qq is None and a>0
            qq=a
            continue
        if ':' in k and k.split(':',1)[0] in sources:
            name,cert,mode,off=k.split(':')
            assert mode==m
            lab,form,wt=sources[name][int(cert)][mode][int(off)]
            assert lab[0] in ('cone','color') and form is not None
            if m=='e':
                assert lab[0]=='color'
            else:
                assert F(wt)>0
            z=sparse(form)
        elif m=='i':
            assert k not in ('conditional.floor','N337_floor','Qfloor=7')
            z=ii[k]
        else:
            assert not k.startswith('Q=')
            z=ee[k]
        if m=='i':
            assert a>0
            ni+=1
        else:
            assert a!=0
            ne+=1
        out+=a*z
    assert qq is not None and len(out)==143
    if j==0:
        b=-F(r['rhs'])
        assert ('e','_o') in seen and 0<=b<1
        assert out==-T-qq*(Q-9*o)
        print('All Q: T +',qq,'*(Q-9) <=',b,';',ni,ne,'terms excluding the formal Q anchor')
    else:
        assert ('e','_o') not in seen and F(r['rhs'])==-1
        assert out==-o-qq*(Q-9*o)
        print('T=0: Q <=',9-1/qq,'< 9;',ni,ne,'terms excluding the formal Q anchor')
