"""Independent arithmetic replay for the unit 032 half-shore proof. Standard Python only."""
from math import comb

def budget(r):
    return r*r-19*r+99
def balanced(s,n):
    q,k=divmod(s,n)
    return (n-k)*(q-1)*(q-2)//2+k*q*(q-1)//2

for r in range(7,16):
    if r<=9:
        required,available=4*r,16+r*(r-7)
    elif r<=13:
        required,available=3*r-16,budget(r)
    else:
        required,available=balanced(4*r,16),budget(r)
    assert required>available,(r,required,available)
    print("radius",r,":",required,">",available)
assert [(e,48+6*e,51-5*e) for e in range(17) if 48+6*e<=51-5*e]==[(0,48,51)]
L=[]
for n1 in range(52):
    for n2 in range(52-n1):
        n3=51-n1-n2
        if n1+2*n2+3*n3==96 and n1+4*n2+9*n3==192: L.append((n1,n2,n3))
assert L==[(9,39,3)]
D=[]
for d3 in range(10):
    for d2 in range(10-d3):
        d1=9-d2-d3
        if d1+2*d2+3*d3==15 and d2+3*d3<=2*comb(3,2):
            D.append((d1,d2,d3))
assert D==[(3,6,0)]
assert 1+2+2>3
print("exterior heights",L,"low degrees into high triple",D,"private low needs 5 but has at most 3")