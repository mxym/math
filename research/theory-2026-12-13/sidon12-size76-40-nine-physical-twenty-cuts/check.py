"""Separate check of the nine representatives, all listed maps and expanded orbit hashes."""
from collections import Counter, defaultdict
from functools import reduce
from hashlib import sha256
from itertools import combinations,permutations,product
from operator import xor

V=[1<<i for i in range(8)]
cells=[[195,204,240],[135,184,192],[15,48,192]]
def C(p):
    return cells[p]+V+[0]
def F(I,t):
    return sum((-1)**((t&i).bit_count()%2)for i in I)
def H(I):
    return tuple(t for t in range(1,256)if abs(F(I,t))==8)
def normalize(I):
    return min(bytes(sorted(i^x for i in I))for x in I)
def make(cols):
    T=[0]
    for a in cols:T.extend([x^a for x in T])
    assert len(T)==len(set(T))==256
    return bytes(T)
def amap(p,cols,b):
    T=make(bytes.fromhex(cols))
    assert {T[x]^b for x in C(p)}==set(C(p))
    return T
def dual(T,t):
    return sum(x for x in V if (T[x]&t).bit_count()%2)

def symmetries(P):
    rows=[]
    for i,a in enumerate(P[:3]):
        w=[int(i==j)for j in range(3)]+[int(bool(j&a))for j in V]
        w.append(sum(w)%2)
        rows.append(w)
    assert all(not reduce(xor,(x for x,t in zip(P,w)if t))for w in rows)
    groups=defaultdict(list)
    for x,v in zip(P,zip(*rows)):groups[v].append(x)
    assert len(groups)==4
    G=list(groups.values())
    for Q in permutations(G):
        if list(map(len,Q))!=list(map(len,G)):continue
        for U in product(*(permutations(a)for a in Q)):
            m=dict(zip(sum(G,[]),sum(U,())))
            T=make([m[x]^m[0]for x in V])
            assert all(T[x]^m[0]==m[x]for x in P)
            yield T

models=defaultdict(list)
for row in open('models.txt'):
    p,k,x,y,z,D,n,m,*I=map(int,row.split())
    I=bytes(I)
    assert k==len(models[p]) and normalize(I)==I and H(I)==(x,y,z)
    assert len(set(I))==8 and not reduce(xor,I)
    T=C(p)+[256+i for i in I]
    assert max(abs(F(T,t))for t in range(1,512))<=8
    assert max(Counter(a^b for a,b in combinations(T,2)).values())<=2
    assert sum(not reduce(xor,q)for q in combinations(T,4))==D
    models[p].append((I,D,m,n))
hseen=[set()for p in range(3)]
for row in open('h-maps.txt'):
    r=row.split()
    p,x,y,z,a,b,c=map(int,r[:7])
    T=amap(p,r[7],int(r[8]))
    assert {dual(T,t)for t in (a,b,c)}=={x,y,z}
    assert all(F(C(p),t)==0 for t in (a,b,c))
    assert (a,b,c)not in hseen[p]
    hseen[p].add((a,b,c))
for p in range(3):
    Z={t for t in range(1,256)if F(C(p),t)==0}
    assert hseen[p]=={(a,b,a^b)for a,b in combinations(sorted(Z),2)if b<a^b and a^b in Z}
print('high-space maps',list(map(len,hseen)))
iseens=defaultdict(list)
for row in open('i-maps.txt'):
    r=row.split()
    p,x,y,z,D=map(int,r[:5])
    I,J=map(bytes.fromhex,r[5:7])
    T=amap(p,r[7],int(r[8]))
    assert bytes(sorted(T[q]^int(r[9])for q in I))==J==normalize(J)
    assert (x,y,z)==H(J)==H(I)
    iseens[p,I,D].append(J)
for p in range(2):
    P=C(p)
    G=list(symmetries(P))
    print('p',p,'group',len(G))
    allI={}
    for k,(I,D,m,n) in enumerate(models[p]):
        expanded={normalize(I.translate(T))for T in G}
        assert len(expanded)==m
        assert not expanded&allI.keys()
        assert len(iseens[p,I,D])==len(set(iseens[p,I,D]))==n
        assert set(iseens[p,I,D])<=expanded
        allI.update((J,(D,k))for J in expanded)
    stream=b''.join(bytes([p,*allI[I]])+I for I in sorted(allI))
    print('p',p,'models',len(models[p]),'expanded',len(allI),'sha256',sha256(stream).hexdigest())
    assert sha256(stream).hexdigest() in open('local.log').read()
print('OK')

