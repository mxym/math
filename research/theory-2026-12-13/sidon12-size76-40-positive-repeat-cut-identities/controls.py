"""Twenty-list controls with true binary lifts and literal ordered counts."""
from collections import Counter
from functools import reduce
from itertools import combinations,product
from operator import xor

def chi(t,x):
    return 1-2*((t&x).bit_count()%2)
def Walsh(S,t):
    return sum(chi(t,x)for x in S)
def dirs(S):
    return Counter(x^y for x,y in combinations(S,2))
def check(I,mask):
    P=[195,204,240,1,2,4,8,16,32,64,128,0]
    T=P+[256+x for x in I]
    S=[x+512*((mask>>i)&1)for i,x in enumerate(T)]
    assert len(set(S))==20 and len(dirs(S))==190
    assert reduce(xor,P)==reduce(xor,I)==0
    f=dirs(T)[0]
    assert f<=1 and max(dirs(T).values())<=2
    F=[Walsh(T,t)for t in range(512)]
    assert all(y%4==0 for y in F)
    assert max(map(abs,F[1:]))==12
    g=[1-2*((y//4)%2)for y in F]
    assert g[:256]==g[256:]
    high={i for i,y in enumerate(F)if abs(y)==12}
    H=len(high)
    for i,a in enumerate(F):
        assert a**4==64*a*a-384*(1-g[i])+512*264*(i==0)+12288*(i in high)
        assert a**3==(40+24*g[i])*a+512*15*(i==0)+128*a*(i in high)
    J=[sum(b*chi(t,x)for t,b in enumerate(g))for x in range(512)]
    assert all(not a for a in J[256:])
    A={x for x,y in enumerate(J)if y}
    assert len(A)==64 and all(abs(J[x])==64 for x in A)
    h=min(A);K={x^h for x in A}
    assert {x^y for x in K for y in K}==K
    planes=[c for c in combinations(range(20),4)if not reduce(xor,(T[i]for i in c))]
    D=len(planes)
    assert all(Counter(T)[T[i]]==1 for c in planes for i in c)
    freq=Counter(len(set(c))for c in product(range(20),repeat=4)
                 if not reduce(xor,(T[i]for i in c)))
    assert freq[1]+freq[2]+freq[3]+freq[4]==3*400-40+224*f+24*D
    assert sum(freq.values())*512==sum(a**4 for a in F)
    assert 32*(D-H+4*f)==J[0]
    print('I',I,'mask',mask,'f H D',f,H,D,'offset',h,'512J(0)',J[0])
    print('ordered4 distinct index counts',sorted(freq.items()))
    triples=Counter((T[i]^T[j]^T[k],len({i,j,k})==3)for i,j,k in product(range(20),repeat=3))
    for i,x in enumerate(T):
        m=T.count(x)
        d=sum(i in c for c in planes)
        hsum=sum((F[t]//12)*chi(t,x)for t in high)
        assert triples[x,False]==58*m
        assert triples[x,True]==6*(d+f-(m==2))
        assert sum(J[x^y]for y in T)==64*(6*m+2*d+2*(f-(m==2))-5-hsum)
    for S in (P,I):
        G=Counter(min(x^k for k in K)for x in S)
        for x in S:
            assert sum((x^y)in A for y in S)%2==(1+H)%2
        if H%2==0:
            assert len(G)==4 and all(y%2 for y in G.values())
        print('fibers',len(S),sorted(G.items()))
    return f,H,D,h
checks=[check([0,0,13,31,49,239,86,154],630784),
        check([0,234,53,223,75,231,146,62],557056),
        check([0,0,124,175,26,103,216,118],827392)]
assert [v[:3]for v in checks]==[(1,8,4),(0,4,2),(1,9,5)]
assert checks[0][-1] and not checks[1][-1] and checks[2][-1]
print('OK')

