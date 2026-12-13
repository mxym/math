from collections import Counter
from itertools import product,permutations
from operator import xor
from functools import reduce
chi=lambda t,x:1-2*((t&x).bit_count()%2)
def F(S):return [sum(chi(t,x)for x in S)for t in range(64)]
A=[[0,1,2,3],[0,4,8,12],[0,5,10,15]]
B=[[0,u,4*u,5*u] for u in range(1,4)]
def det(a,b):return ((a&1)*(b>>1))^((a>>1)*(b&1))
def qq(i,t):
    a,b,c=t%4,(t>>2)%4,t>>4
    return det(a, (b,c,b^c)[i])
def polar(i):
    return [sum((qq(i,t)^qq(i,1<<v)^qq(i,t^(1<<v)))<<v for v in range(6))for t in range(64)]
def ann(S):
    return [t for t in range(64)if all(chi(t,u)>0 for u in S)]
As=[set(polar(i))for i in range(3)]
for i,h in enumerate(As):print('A',i,sorted(h),'rad',ann(h))
assert all(len(h)==16 for h in As)
assert set.intersection(*As)==set(range(4)) and len(set.union(*As))==40
assert all(qq(i,t)==0 for i in range(3)for t in ann(range(4)))
def model(i,o,offs=(0,16,32)):
    D=[x^s for q,s in zip((A,B)[o],offs) for x in q]
    if i==0:return D
    if i==1:return [x%4+((x>>4)<<2)+(((x//4)%4)<<4) for x in D]
    return [x^(((x//4)%4)<<4)for x in D]

# Real simultaneous quotient models with the same three b_i.
def T(z):return z>>2 ^ ((z^(z>>2))%4<<2)
def Iline(p):return p//2+1
C=[0,1,12,14,8,11]
assert len({x^y for x in C for y in C})==16
assert len(set(C))==6 and reduce(xor,C)==0
for z in range(16):
    assert bool(T(z))==bool(z)
    assert T(z)^z==T(T(z))
    assert all(T(z^k)==T(z)^T(k) for k in range(16))
for i in range(6):
    for j in range(i):
        a=T(C[i]^C[j])
        assert not any(C[k]^C[l]==a for k in (i,j)for l in range(6))
Q=[C,[T(x)for x in C],[T(T(x))for x in C]]
assert [(i,j,k)for i,j,k in product(range(6),repeat=3)if Q[0][i]^Q[1][j]^Q[2][k]==0]==[(i,i,i)for i in range(6)]
print('six-caps',Q)
print('T',[T(x)for x in range(16)])
P=[[(z<<2)^h*Iline(i)^((Iline(i)%3+1)if j==2 else 0) for i,z in enumerate(S)for h in range(2)]for j,S in enumerate(Q)]
print('physical quotient triples',P)
def planes(p):
    return [c for c in __import__('itertools').combinations(p,4)if not reduce(xor,c)]
for j,p in enumerate(P):
    assert len(set(p))==12 and not reduce(xor,p)
    assert Counter(map(abs,F(p)))=={0:24,4:39,12:1}
    assert all((u//4)%2==1-qq(j,t)for t,u in enumerate(F(p)))
    assert len(planes(p))==3 and sorted(sum(planes(p),()))==sorted(p)
    print('planes',j,planes(p))
    for c in planes(p):
        assert len(set(x>>2 for x in c))==2
    for x in range(16):
        assert 12-4*sum(y>>2==x for y in p)==sum((u^v)>>2==x for u in P[j-1]for v in P[j-2])
r=Counter(x*y*z for x,y,z in zip(*(F(p)for p in P)))
assert r=={0:36,-64:27,1728:1}
assert not any(x^y^z==0 for x,y,z in product(*P))
print('bright product histogram',sorted(r.items()),'cross-cell triples',0)
# Literal full quotient: common label zero is four copies of zero.
V=[0]*4+[(j<<6)^x for j,p in enumerate(P,1)for x in p]
spec=[sum(chi(t,x)for x in V)for t in range(256)]
assert spec[0]==40 and all(x in (-8,0,8)for x in spec[1:])
print('full quotient spectrum',sorted(Counter(spec).items()))

