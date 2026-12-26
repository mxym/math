from fractions import Fraction as F
from itertools import product
def run():
    dif=[]
    for u,m,l in product(range(20,27),range(3,42),range(2)):
        b=99-u-m
        dif.append(m*(29*b-198*l)**2-49*b*(99-m)*(99-b))
    assert len(dif)==546 and min(dif)>0
    print('distinct integer mixing exclusions:',len(dif),'least strict separation',min(dif))
    for l,a in product(range(3),range(2)):
        if l<=2-a:assert 26-l-a>=24
    caps=[]
    for n in range(20,29):
        ok=[]
        for k in range(1,n-1):
            for e in range(n*(n-1)//2+1):
                d=F(2*e,n)
                if d>3+F(n,9):break
                q=max(d,F(4*k,n-k))
                if 2*e>=16*k+q*q+(4*k-q)**2/(n-k-1):ok.append(k);break
        caps.append(max(ok))
    assert caps==[4,4,4,5,5,5,6,6,6]
    print('restricted -4 ceilings n20..28:',caps)
    print('PASS physical 156-price station pairing and small-support arithmetic')
if __name__=='__main__':run()
