#!/usr/bin/env python3
"""Exact residue-coset counts, direct suffix equivalence, and signed graph spectra."""
from itertools import product


def signed_d1(n, reverse):
    state={0}
    hist=[state]
    for _ in range(n):
        if reverse:
            state={a*(x-b) for x in state for a,b in product((1,-1),(-1,2))}
        else:
            state={a*x+b for x in state for a,b in product((1,-1),(-1,2))}
        hist.append(state)
    return hist


F=signed_d1(100,False);B=signed_d1(100,True)
assert [{x%3 for x in s} for s in F[:4]]==[{0},{2},{0,1},{0,1,2}]
assert [{x%3 for x in s} for s in B[:3]]==[{0},{1,2},{0,1,2}]
d1vals=[]
for n in (4,8,12,24,48,96):
    common=F[n]&B[n]
    assert len({x%3 for x in common})==3
    assert abs(len(common)-4*n)<=10
    d1vals.append(len(common))
print("signed three-residue overlap counts:",d1vals)


# Graph with a full-rank parity lattice and sparse cross digits.
E=[(0,1,0),(1,0,2),(0,0,0),(1,1,-2)]
D=((1,0),(-1,0),(0,1),(0,-1))


def paths(k,u):
    # Each record contains the final vertex, shear slope, translation, and exact word labels.
    out=[(u,0,0,0,())]
    for _ in range(k):
        out=[(v,s+h,x+h*y+a,y+b,t+((i,j),))
             for u,s,x,y,t in out for i,(r,v,h) in enumerate(E) if r==u
             for j,(a,b) in enumerate(D)]
    return out


def test():
    direct=quotients=compatible=0
    for n,m in product(range(1,5),repeat=2):
        P=paths(n,0)
        Q={u:[(h,a,b,t) for w,h,a,b,t in paths(m,u) if w==0] for u in (0,1)}
        for L in ("all","horizontal","vertical","zero"):
            seen=set()
            by_coset={}
            for u,_,x,y,_ in P:
                mod=(x+y)%2
                assert mod==n%2
                R=tuple(t for h,a,b,t in Q[u] if
                        ((x+h*y+a==0 or L in ("vertical","zero")) and
                         (y+b==0 or L in ("horizontal","zero"))))
                seen.add(R)
                by_coset.setdefault((u,mod),set()).add(R)
                direct+=1
            assert seen==set().union(*by_coset.values())
            if L=="all":
                if (n+m)%2:
                    assert seen=={()}
                else:
                    allowed=sum(1 for u,x,y in {(u,x,y) for u,_,x,y,_ in P}
                                if any(x+h*y+a==y+b==0 for h,a,b,_ in Q[u]))
                    assert allowed+int(() in seen)==len(seen)
                    compatible+=1
            quotients+=len(seen)
    return direct,quotients,compatible


print("parity graph direct evaluations, classes, full compatible horizon pairs:",*test())

# A rank-one binary alphabet, with a genuinely different lattice at each vertex.
def cyc(x):
    return x[2],x[0],x[1]


def uncyc(x):
    return x[1],x[2],x[0]


def shear(x):
    return x[0],x[1]+2*x[0],x[2]


E3=((0,0,shear),(0,1,cyc),(1,0,uncyc))
L=((2,4,2),(2,2,4))
unit=(2,0,0)


def orbit_lattice_fixture():
    V=[{unit},{unit}]
    for _ in range(6):
        V=[V[v]|{f(x) for u,w,f in E3 if w==v for x in V[u]} for v in range(2)]
    required=[[(2,0,0),(0,4,0),(0,0,2)],[(2,0,0),(0,2,0),(0,0,4)]]
    for v in range(2):
        assert all(not any(a%b for a,b in zip(x,L[v])) for x in V[v])
        for e in required[v]:
            assert e in V[v] or any(tuple(a-b for a,b in zip(x,y))==e for x in V[v] for y in V[v])
    # Parse a concrete closed word at 0, returning the entire residue fibre.
    seq=[shear]*8+[cyc,uncyc]*2
    def through(x,fs,digit):
        for f in fs:
            a,b,c=f(x)
            x=(a+digit,b,c)
        return x
    for x in product(*map(range,L[0])):
        assert tuple(a%b for a,b in zip(through(x,seq,-1),L[0]))==x
    orbit_diffs={through(unit,seq[i+1:],0) for i in range(len(seq))}
    assert required[0][0] in orbit_diffs and required[0][2] in orbit_diffs
    assert any(tuple(a-b for a,b in zip(x,y))==required[0][1] for x in orbit_diffs for y in orbit_diffs)
    # Exact per-phase support projected to the differing local quotient fibres.
    Z={(0,(0,0,0))}
    R=Z
    comparisons=0
    for n in range(16):
        assert {(v,tuple(a%b for a,b in zip(x,L[v]))) for v,x in Z}==R
        next_Z=set();next_R=set()
        for u,v,f in E3:
            for w,x in Z:
                if u==w:
                    a,b,c=f(x)
                    next_Z.update(((v,(a-1,b,c)),(v,(a+1,b,c))))
            for w,x in R:
                if u==w:
                    a,b,c=f(x)
                    next_R.add((v,tuple(z%q for z,q in zip((a-1,b,c),L[v]))))
        Z,R=next_Z,next_R
        comparisons+=1
    return tuple(map(len,V)),len(seq),len(orbit_diffs),comparisons


print("binary varying-orbit lattice panels, full return length/slots, phase comparisons:",*orbit_lattice_fixture())
