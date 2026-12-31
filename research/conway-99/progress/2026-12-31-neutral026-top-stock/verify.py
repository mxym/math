"""Exact tariff for the three tightest 026 occupancies; Python standard library."""
from itertools import product
from functools import lru_cache
from math import comb

if not __debug__:raise RuntimeError("assertions required")

@lru_cache(None)
def cost(n,e,path,a,b):
    def c(l,t):
        return min(l*x*x-t*x for x in range(-n,n+1,2))
    if path:
        assert e==2
        return (6*c(3,a)+4*c(3,2*b-a)+c(3,2*a-b)+2*c(3,b)
                +40*c(1,a)+90*c(1,b))
    left=13-2*e
    strips=e*left
    def strip_cost(num):
        return min((strips-num+2*i)*c(2,0)+(num-2*i)*c(2,a-b)
                   for i in range(max(0,num-strips),num//2+1))
    out=[]
    for h in range(2*e*e+1):
        m=52+2*e-20*e+h
        if not 0<=m<=left*left: continue
        z=min((e*e-h+j)*c(4,0)+(h-2*j)*c(4,a-b)+j*c(4,2*(a-b))
              for j in range(max(0,h-e*e),h//2+1))
        out.append(z+2*strip_cost(10*e-h)+m*c(1,a)+(left*left-m)*c(1,b))
    return min(out)

def second(size,total):
    if not 0<=total<=7*size:return 10**6
    if not size:return 0
    q,r=divmod(total,size)
    return size*comb(q,2)+r*q

def frontier(n,e,path):
    for J in range(10*n,20*n+1,2):
        for K in range(2*n+1):
            feasible=False
            for H in range(K,4*K+1):
                lower=(second(K,H)+second(5*n-2*K,J-2*H)
                       +second(73-5*n+K,130-4*e-J+H))
                if lower<=78-9*e-int(path):
                    feasible=True
                    break
            if feasible:
                yield J,K
                break

def one(n,e,path):
    a,b={12:(14,-6),11:(12,-4),10:(10,-6)}[n]
    if n==10 and e==3:a,b=14,-5
    if n==10 and e==2 and not path:a,b=10,-3
    w=cost(n,e,path,a,b)
    z=[]
    for J,K in frontier(n,e,path):
        S=(52-2*e)*n-2*J
        C=(a-b)*S-n*b+w
        rebate=26 if n%2 else 4*n
        z.append(3*C-507*n-21*n*(n-1)-26*n+128*K+rebate)
    return (min(z)+31)//32

for n in (12,11,10):
    t=[one(n,e,p)for e,p in ((0,False),(1,False),(2,False),(2,True),(3,False))]
    print(n,t)
    assert min(t)>={12:51,11:18,10:-25}[n]

def admissible(n,b,y):
    if n>12 or b>n or b+y>comb(n,2):return False
    if n>=10 and 8*b-y<{12:51,11:18,10:-25}[n]:return False
    if b and n-y>6:return False
    return True

for n in range(13):
    opt=[(b,y)for b in range(n+1)for y in range(comb(n,2)+1)if admissible(n,b,y)]
    assert opt
    for b,y in opt:
        v=comb(n,2)-b-y
        assert 8*b-y>=38*n-405
        assert b>=8*(n-11) and b>=5*n-52 and v>=9*(n-11)
        if n==12:assert b>=8 and v>=9
    if n>=10:print('minimum red pairs / minimum (20,26) pairs',n,min(x for x,y in opt),min(comb(n,2)-x-y for x,y in opt))
print('PASS all stock inequalities')
