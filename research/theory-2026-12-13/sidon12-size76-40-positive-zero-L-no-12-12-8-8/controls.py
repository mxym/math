"""Elementary 8-cell checks. Low six bits after the chosen identification give K."""
from collections import Counter
from functools import reduce
from itertools import combinations
from operator import xor

def span(b):
    a={0}
    for h in b:a|={h^x for x in a}
    return a
def dim(S):
    return len(span(S)).bit_length()-1
def chi(t,x):
    return 1-2*((t&x).bit_count()%2)

def check(S,u,v):
    assert len(S)==8 and not reduce(xor,S)
    s=dim(x^S[0]for x in S)
    m=Counter(a^b for a,b in combinations(S,2))
    assert max(m.values())<=2 and m[0]<=1
    w=u^v
    rho=m[0]+m[u]+m[v]+m[w]
    signed=m[0]-m[u]-m[v]+m[w]
    assert rho<=3
    # Fix K by adjoining the two marked vectors after a six-dimensional complement.
    vectors=[u,v]
    for i in range(8):
        if (1<<i)not in span(vectors):vectors.append(1<<i)
    ordered=vectors[2:]+vectors[:2]
    tab={0:0}
    for i,x in enumerate(ordered):tab.update({a^x:b^(1<<i)for a,b in tab.items()})
    assert len(tab)==256
    Y=[tab[x]&63 for x in S]
    d=dim(x^Y[0]for x in Y)
    vu=[sum(chi(t,p)for p in Y)for t in range(64)]
    vs=[sum(chi(t+192,tab[p])for p in S)for t in range(64)]
    assert all(x%4==0 for x in vu+vs)
    g=lambda v:[x//4%2 for x in v]
    g0,g1=g(vu),g(vs)
    assert all((g0[0]^g0[a]^g0[b]^g0[a^b])==(g1[0]^g1[a]^g1[b]^g1[a^b])
               for a,b in combinations(range(64),2))
    H={t for t in range(64)if abs(vu[t])==8}
    h=sum(abs(x)==8 for x in vs)
    assert len(H)==1<<(6-d)
    D=span([x^S[0] for x in S])
    assert h==(0 if (u in D or v in D)else len(H))
    assert sum(g1)==32+8*signed-4*h
    print('s,d',s,d,'multiplicities',m[0],m[u],m[v],m[w],'signed',signed,'h,wt',h,sum(g1))
    if sum(g1)==16:
        A=span([reduce(xor,(y for y in Y if y>>i&1),0)for i in range(6)])
        assert len(A)==4 and len(H)>=4
        assert all(chi(t,x)==1 for x in A for t in H)
        assert {t for t,v0 in enumerate(g1)if v0}=={t for t in range(64)
                  if all(chi(t^g1.index(1),x)==1 for x in A)}
        # Test every candidate 2-dimensional support of the other polar.
        n=0
        for a,b in combinations(range(1,64),2):
            if a^b<=b:continue
            if not (A&{a,b,a^b}):continue
            n+=1
            assert len({(chi(t,a),chi(t,b))for t in H})<=2
        print('meeting supports checked',n)
    return s,d,rho,signed,h,sum(g1)

cap=[0,1,2,4,8,16,32,63]
planes=[0,1,2,3,16,20,24,28]
repeat=[0,0,32,33,34,36,40,47]
assert check(cap,1,6)==(6,4,2,-2,0,16)
assert check(planes,1,32)==(5,4,2,-2,0,16)
assert check(planes,16,21)==(5,3,2,-2,0,16)
assert check(planes,32,37)==(5,4,0,0,4,16)
assert check(repeat,32,64)==(5,4,3,-1,0,24)
print('OK')

