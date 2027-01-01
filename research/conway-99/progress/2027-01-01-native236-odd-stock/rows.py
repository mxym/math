from fractions import Fraction as F
from functools import cache
from math import isqrt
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



def make(ar,R,o):
 def val(q,t,i):
  z=orbit((q,t,i));return ar['nonneg'+str(('C',z))]
 def shell(q,t):return sum((val(q,t,i)for i in values(q,t)if admissible(orbit((q,t,i)))),o*0)
 for q,t in [(0,14),(0,28),(1,23),(2,22),(3,39),(0,42)]:
  assert shell(q,t)==ar['C%d%02d'%(q,t)]
 T=ar['C123']-99*o;E=693*R['atom770'];H=ar['C222'];Q=99*val(4,46,1);P=693*R['atom3803'];J=T+E-P;I=ar['C339']-231*o-22*H-Q-J
 X=shell(2,36);K=X-3*ar['C339']+66*H+Q-15*T+2*E
 K2=(99*val(2,36,1)-66*T+2*E-18*I-6*J-12*(Q-P))/7
 assert K==K2,'2 independent censuses'
 return dict(T=T,E=E,Hoff=H,Q446=Q,Paired=P,GJ=J,GI=I,C236=X,K236=K,C137=shell(1,37),NX42=ar['C042']/2)

