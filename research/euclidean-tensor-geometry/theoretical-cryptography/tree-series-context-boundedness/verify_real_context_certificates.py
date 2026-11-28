"""Exact planted bad-support search and real one-hole periodic witnesses."""
from fractions import Fraction as F
from itertools import product
from math import gcd,lcm

def vec(d,i,a=1):return tuple(F(a)*int(i==j) for j in range(d))
def dot(a,b):return sum(a_*b_ for a_,b_ in zip(a,b))
def add(vs,d):
    out=[F(0)]*d
    for c,v in vs:
        for i in range(d):out[i]+=c*v[i]
    return tuple(out)
def op(tab,x,y):
    d=len(x)
    return add(((x[i]*y[j],z) for (i,j),z in tab.items()),d)
def strip(m,b):
    while (g:=gcd(m,b))>1: m//=g
    return m
def den(x):return F(x).denominator
def in_ring(v,b):return all(strip(den(x),b)==1 for x in v)

cases=0; detected=0; verifies=0
for p,q,r in [(2,3,5),(6,7,11),(5,77,13),(101*103,107*109,17),(3,5,10)]:
    d=4;Es=[vec(d,i) for i in range(d)]
    # Leaf k=0 and k=3, two actual unary operators, one binary.
    leaves=Es[0],vec(d,3,F(1,r))
    U=lambda k,x: vec(d,k,x[0])
    tab={(1,1):vec(d,1,F(1,p)),(2,2):vec(d,2,F(1,q))}
    # Include fixed genuine contexts, whose siblings U_k(L0) are not nullary.
    bs=[(k,U(k,leaves[0])) for k in (1,2)]
    checks=[]
    for k,sibling in bs:
        cols=[op(tab,sibling,x) for x in Es]
        checks.append((k,cols,sum(c[i] for i,c in enumerate(cols))))
        assert all(not any(op(tab,z,e)) for e in Es for z in leaves)
    b=1;cert=[]
    # Two different true context families carry the two disjoint supports.
    while True:
        negative=next(((k,C,tr) for k,C,tr in checks if strip(den(tr),b)>1),None)
        if negative is None:break
        k,C,tr=negative
        b*=strip(den(tr),b);cert.append(k)
        y=U(k,leaves[0])
        for n in range(24):
            assert sum(y)==tr**n
            y=add(zip(y,C),d)
            verifies+=1
    assert len(cert)==2 and strip(p*q,b)==strip(b,p*q)==1
    D=strip(r,b)
    # Candidate lattice coordinates: primitive e0..e2 and e3/r.
    basis=tuple(Es[:3])+ (leaves[1],)
    coordinates=lambda x:x[:3]+(r*x[3],)
    assert all(in_ring(coordinates(x),b) for x in leaves)
    assert all(in_ring(coordinates(U(k,x)),b) for k,x in product((1,2),basis))
    assert all(in_ring(coordinates(op(tab,x,y)),b) for x,y in product(basis,repeat=2))
    assert all(strip(den(sum(x)),b) in (1,D) for x in basis)
    assert strip(den(sum(leaves[1])),b)==D
    cases+=1;detected+=len(cert)

phase=0
for p in (2,3,5,11,29,53):
    d=3; e0,e1,e2=(vec(d,i) for i in range(d))
    tab={(0,1):vec(d,2,F(1,p)),(0,2):e1}
    # Keep the actual side tree e0 fixed under this one-hole binary context.
    y=e1; seq=[]
    for n in range(83):
        seq.append(y[1]); y=op(tab,e0,y)
    assert all(seq[n+2]==seq[n]/p for n in range(len(seq)-2))
    assert seq[0]==1 and seq[1]==0 and seq[2]==F(1,p)
    for n in range(len(seq)-1):
        assert max(den(seq[n]),den(seq[n+1]))==p**((n+1)//2)
        phase+=1
print('composite-support lattice panels:',cases,'; distinct true context witnesses:',detected)
print('scalar repeated true contexts:',verifies,'; exact alternating phase windows:',phase)
