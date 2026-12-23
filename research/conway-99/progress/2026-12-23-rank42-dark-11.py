# One principal dark set of size z; only a lower bound e for its edge count is needed.
# Fractions for auditing only; all comparisons are rational and exact.
from fractions import Fraction as Q
def region(n,z,e,hlo=None):
    if 2*e>=3*z:return []
    r=2*e%z; a=6*z*(3*z-2*e)-r*(z-r)
    if a<=0:return []
    U=Q(6*z**3,a); m=n-46+z
    if not 0<=m<n-1 or z>44:return []
    ret=[]
    for h in range(max(n+1,hlo or 0),n*(n-1)//2+1):
        if (2*h-2*n)*(9+U)>4*n*n:continue
        l=Q(2*h,n)
        if 2*h<l*l+4*m+(l+2*m)**2/(n-1-m):continue
        q,r=divmod(2*h,n);ds=(n-r)*q*q+r*(q+1)**2
        if (2*(n-1)*n+2*h)**2>(44-z)*((4*(n-1)+2*h)*n*n+8*h*n-2*n*ds+4*h*h):continue
        ret.append(h)
    return ret
stock=[(z,e,h) for z in range(1,45)for e in range(17,(3*z-1)//2+1)for h in region(51,z,e,95)]
assert len(stock)==5674 and max(e for z,e,h in stock)==25
last=[v for v in stock if v[1]>=25]
assert len(last)==55 and {z for z,e,h in last}=={19,20,21,22,23}
for z in range(19,24):
    # Treat 27 edges as exact lower bound for Schur test; monotone lower cost U.
    assert region(49,z+2,27)==[]
    print('NO',49,z+2,27)
print('VERIFIED',len(stock),len(last),'dark primary multiplicity >= 11')
