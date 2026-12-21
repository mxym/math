#!/usr/bin/env python3
"""Run: python verify-parity.py path/to/published/station-atlas.tar.gz"""
from fractions import Fraction as F
from functools import cache
from math import isqrt
from pathlib import Path
import sys,hashlib,json,tarfile
path=Path(sys.argv[1])
assert hashlib.sha256(path.read_bytes()).hexdigest()=='106053d67cff76f826801be417bd8bd93917487cdc6b2d6438704e87d94995d5'
S=json.load(tarfile.open(path,'r:gz').extractfile('stable38.json'))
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



def flag(c,a,t):
    w=get(c,a,t)
    return F(1,2)*w if a==0 else w
o=V['_o'];H=V['C222'];T=V['C123']-99*o
target=get(1,2,36)-693*o-T-(V['C339']-231*o-22*H)
rhs=(-24917242581*o-639303*flag(1,0,28)+120189699*H+14389431*T
  +405248*flag(0,0,20)-5643211*flag(0,0,14)-5843679*flag(0,0,16)
  +184548*flag(1,1,37)-89448*flag(0,2,26)+2053*flag(0,3,47)-549*flag(0,1,39))
diff=495537*target-2*rhs
zero={'U018','U024','U026','U121','U228','U230','C014'}
assert not any(x for n,x in zip(S['basis'],diff)if n not in zero)
print('Exact identity verified on all free coordinates; 495537 is odd. S_g and Q have the same parity.')
