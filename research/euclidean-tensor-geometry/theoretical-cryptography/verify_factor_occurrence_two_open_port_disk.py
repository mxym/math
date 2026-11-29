#!/usr/bin/env python3
"""Exact monomial-tensor and open-selector checks; standard Python only."""
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import product
from math import prod
from random import Random

if not __debug__:
    raise RuntimeError("Run without -O")


@dataclass(frozen=True)
class Q:
    a: F = F(0)
    b: F = F(0)

    def __add__(self, other):
        other = other if isinstance(other,Q) else Q(F(other))
        return Q(self.a+other.a,self.b+other.b)

    def __sub__(self, other):
        return self + (-1)*other

    def __mul__(self, other):
        other = other if isinstance(other,Q) else Q(F(other))
        return Q(self.a*other.a-self.b*other.b,self.a*other.b+self.b*other.a)

    def norm(self):
        return self.a*self.a+self.b*self.b

    def __truediv__(self, other):
        other = other if isinstance(other,Q) else Q(F(other))
        return self*Q(other.a/other.norm(),-other.b/other.norm())

    __radd__ = __add__
    __rmul__ = __mul__


def weight(a,b):
    return 2 if a==b==0 else 1


def port_weight(parity,z):
    return (Q(2),Q(1)-z) if parity else (Q(1)+z,z)


def eval_open_graph(r,edges,ports):
    names=list(r)
    ans=Q()
    for bits in product((0,1),repeat=len(names)):
        x=dict(zip(names,bits))
        c=prod(r[v] for v in names if x[v])*prod(weight(x[u],x[v]) for u,v in edges)
        ans+=c*prod(ports[v][j][x[v]] for v in names for j in range(len(ports[v])))
    return ans


def reduce(r,edges,ports):
    r=r.copy()
    ports={v:w[:] for v,w in ports.items()}
    edges=edges[:]
    scalar=Q(1)
    detached=Q(1)
    seen=set()
    while True:
        for u,v in edges[:]:
            if u==v:
                edges.remove((u,v))
                r[u]/=2
                scalar*=2
                seen.add("loop")
        assert all(abs(x)<=2 and (abs(x)!=2 or x==-2) for x in r.values())
        adj={v:[] for v in r}
        for u,v in edges:
            adj[u].append(v)
            adj[v].append(u)
        for v,x in r.items():
            if not ports[v] and (not adj[v] or (x==-2 and len(adj[v])<=2)):
                break
        else:
            break
        A=adj[v]
        edges=[(i,j) for i,j in edges if v not in (i,j)]
        del r[v],ports[v]
        if not A:
            scalar*=1+x
            seen.add("isolated")
        elif len(A)==1:
            w,=A
            scalar*= -r.pop(w)
            detached*=prod(f[1] for f in ports.pop(w))
            edges=[(i,j) for i,j in edges if w not in (i,j)]
            seen.add("pin")
        else:
            y,w=A
            scalar*=2
            if y!=w:
                r[y]*=r.pop(w)*F(-1,2)
                ports[y]+=ports.pop(w)
                edges=[(y if i==w else i,y if j==w else j) for i,j in edges]
                seen.add("merge")
            else:
                r[y]*=F(-1,2)
                seen.add("parallel")
    for v in list(r):
        d=sum(v in e for e in edges)
        if d==0 and len(ports[v])==1:
            (u,w),=ports.pop(v)
            detached*=u+r.pop(v)*w
            seen.add("unary")
        else:
            k=len(ports[v])
            if k:
                assert d+k>=2
            else:
                assert d>=1 and (abs(r[v])<=1 or d>=3)
    return scalar,detached,r,edges,ports,seen


K=((1,1),(1,-1))
U=((1,1),(0,1))
for x,y in product((0,1),repeat=2):
    assert sum(U[x][j]*U[y][j] for j in range(2))==weight(x,y)
    assert sum(U[x][i]*K[i][j]*U[y][j] for i,j in product((0,1),repeat=2))==(
        2 if x==y==0 else -1 if x==y==1 else 0)
    assert sum(K[x][j]*K[j][y] for j in range(2))==2*(x==y)
    assert sum(weight(x,j)*w*weight(j,y) for j,w in enumerate((1,-2)))==(
        2 if x==y==0 else -1 if x==y==1 else 0)
for r in range(3,8):
    for x in product((0,1),repeat=r):
        assert 1-2*prod(x)==(-1)**prod(x)

zlist=[Q(F(a,4),F(b,4)) for a in range(-2,11) for b in range(-6,7) if (a-4)**2+b*b<32]
for z in zlist:
    for parity in (0,1):
        f=(Q(1),z)
        if parity:
            f=tuple(sum(K[i][j]*f[j] for j in range(2)) for i in range(2))
        a,b=port_weight(parity,z)
        assert (a,b)==tuple(sum(U[x][i]*f[i] for i in range(2)) for x in range(2))
        assert a.norm()>0 and 2*b.norm()<a.norm()
for z,w in product(zlist,zlist):
    assert (Q(1)+z*w).norm()>0 and (Q(1)+z+w-z*w).norm()>0
i=Q(F(0),F(1))
assert (i-Q(1)).norm()==2 and (Q(1)+i*i).norm()==0

rng=Random(20261129)
counts={}
for _ in range(450):
    n=rng.randrange(1,7)
    r={j:rng.choice([F(-2)]*3+[F(-1),F(1),F(1,2),F(-1,4)]) for j in range(n)}
    edges=[(rng.randrange(n),rng.randrange(n)) for _ in range(rng.randrange(0,11))]
    ports={j:[port_weight(rng.randrange(2),rng.choice(zlist)) for _ in range(rng.choice([0,0,0,1,2]))] for j in r}
    direct=eval_open_graph(r,edges,ports)
    s,f,r1,e1,p1,seen=reduce(r,edges,ports)
    core=eval_open_graph(r1,e1,p1)
    assert core.norm()>0 and direct==s*f*core
    for k in seen:
        counts[k]=counts.get(k,0)+1
assert set(counts)=={"isolated","pin","parallel","merge","unary","loop"}

for r in (1,2,3):
    t=F(9,4)
    exact=sum((-1)**prod(a)*t**(2*sum(a)) for a in product((0,1),repeat=r))
    assert exact==(1+t*t)**r-2*t**(2*r)<-t**(2*r)/4
    assert (t-1)**2<2
assert 4*97**3<7*81**3
# sqrt(3)<7/4 implies the Rouché lower bound strictly beats the upper.
assert F(49-14,16)>F(125,64)
print(len(zlist),"exact disk points;",counts,"; all open-port checks PASS")
