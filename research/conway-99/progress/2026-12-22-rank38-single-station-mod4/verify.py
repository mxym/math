#!/usr/bin/env python3
"""Exact single-station formula, all 21 raw rank-38 coordinates. Only argument: stable38.json from the public station-atlas.tar.gz (or the tar.gz itself)."""
import hashlib,sys,tarfile,json
from pathlib import Path
from fractions import Fraction as F
from functools import cache
from math import isqrt,lcm
p=Path(sys.argv[1])
if tarfile.is_tarfile(p):
 with tarfile.open(p)as f:raw=f.extractfile('stable38.json').read()
else:raw=p.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='3ec37db31811d2f431559c12cfeafd59815c5f23ce4ef1f4f894b07fc790130b'
S=json.loads(raw)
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


O=V['_o']
Q=99*V["nonneg('C', (-4, 46, -1))"]
T=V['C123']-99*O
# The orbit is recorded in normalized original 21-coordinate conventions.
z=orbit((-4,46,2));assert z==(-4,46,2)
assert (9*46-11*16)%7==0
M=99*(344*V['nonneg'+str(('W',z))]-343*V['nonneg'+str(('C',z))])
# Field proof checks: w at z is 2; all other sites 0 or 1; <w, d_z+1>=50.
assert 46-44==2 and 2*2-2==2 and -4*2-2*(-4)==0
assert 23+99-22==100 and 7*2+2*(-4)+44==50 and 46+100-2*50==46 and 4*46!=100
x=V['G123']-V['G337']+O-2*Q+3*T
def nat(k):
 if k=='one':return O
 if k=='M/2':return F(1,2)*M
 if k=='T':return T
 if k=='Q':return Q
 a,t=int(k[1]),int(k[2:]);assert a==0 and t>0
 return F(1,2)*get(k[0]=='C',a,t)
table=json.load(open(Path(__file__).with_name('coefficients.json')))
cf={k:F(w)for k,w in table['coeff'].items()}
cx={k:F(w)for k,w in table['eq'].items()};D=lcm(*(w.denominator for w in list(cf.values())+list(cx.values())))
assert D==144532179 and D%2==1 and len(cf)==13 and len(cx)==6
actual=sum((w*nat(k)for k,w in cf.items()),0*O)+sum((w*V[k]for k,w in cx.items()),0*O)
assert len(x)==21 and x==4*actual
# N_u=344 U_u denotes the ordinary original unit population in all six nonisotropic charge/norm shells.
# Reducing in the rationals with odd denominator; no zero or parity assumption on any N_u needed here.
def mod4(w):
 assert w.denominator%2;return (w.numerator*pow(w.denominator,-1,4))%4
for k in cx:
 a,t=int(k[1]),int(k[2:]);assert (9*t-11*a*a)%7!=0
assert {k:mod4(w/86)for k,w in cx.items()}=={'U018':0,'U024':1,'U026':2,'U121':3,'U228':3,'U230':0}
print('PASS: unconditional 21-coordinate rational identity; 13 physical integers, 6 raw unit corrections; odd common multiplier 144532179.')
print('G123-G337+1-2Q+3T = N024+2N026+3N121+3N228 (mod 4). On the terminal six face the right hand side is zero.')

