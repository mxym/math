"""Exact scalar checks. The local assertions are proved in the README and by verify.py."""
from math import comb

if not __debug__:
    raise RuntimeError("enable assertions")
B=(0,0,1,3,6,10,12,13)
# The eight cases for F=46 (none of the station counts are guessed).
residues=[d*d+3*d*max(4-d,0)+4*(13-B[7-d])-14*d for d in range(8)]
assert min(residues)==0
assert 2*899+2689-4*99*13+14*49==25
print("station surpluses:",residues,"global gap >= 25")

def lower(f,h,n):
    p=comb(f,2)
    return max(0,2*h,f*(f-43)+4*h,p-14*f+h,
               (9*f*f-275*f+22*h+15)//16,
               (1460913+292*(p-h)-18600*f-30223*n+2398)//2399)

def choices(n):
    for f in range(46):
        for h in range(min(comb(f,2),4*f)+1):
            yield lower(f,h,n),f,h

minima=[min(choices(n)) for n in range(38)]
for c,total in ((10,345),(11,371),(12,379)):
    t=min((t+c*n,n,f,h)for n,(t,f,h)in enumerate(minima))
    assert t[0]==total and 38*c>=total
    print(c,t)
survivors=[(f,h)for t,f,h in choices(0) if t<=379]
assert survivors==[(f,h) for f,lo,hi in ((41,98,100),(42,76,79),(43,54,56),(44,33,33)) for h in range(lo,hi+1)]
print("N=0, T=379, necessary (F,h) pairs:",survivors)

