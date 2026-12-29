from fractions import Fraction as F
from itertools import product
def q(ip,cc,s1,s2,q1,q2):
    return 9*ip-21*cc+F(3*(s1*s2-3*q1*s2-3*q2*s1-33*q1*q2),7)
allowed=[]
for (o,c,p),t in product([(7,2,5),(9,0,4),(9,1,3)],range(3)):
    b=(9+2*t-o)//2
    zs=[-1]*o+[0]*p+[2]*t+[-2]*b
    ss=[5]*c+[3]*(o-c)+[2]*p+[0]*(t+b)
    assert len(zs)==len(ss)<=22
    zs+=[0]*(22-len(zs));ss+=[0]*(22-len(ss))
    assert sum(zs)==-9 and sum(ss)==35
    Qz=q(76,sum(v*v for v in zs),-9,-9,4,4)
    Qs=q(220,sum(v*v for v in ss),35,35,0,0)
    Qx=q(0,sum(a*b for a,b in zip(zs,ss)),-9,35,4,0)
    det=Qz*Qs-Qx**2
    print(o,c,p,t,int(Qz),int(Qx),int(Qs),int(det))
    assert Qz==(354 if o==7 else 396)-168*t
    assert (Qx,Qs)=={(7,2):(210,90),(9,0):(252,468),(9,1):(294,216)}[o,c]
    if det>=0:allowed.append((o,c,p,t))
assert allowed==[(9,0,4,0),(9,0,4,1)]
print("PASS: only o=9, central multiplicity 0 and t=0 or 1.")
