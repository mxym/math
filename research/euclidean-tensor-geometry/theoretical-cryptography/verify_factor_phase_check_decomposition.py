#!/usr/bin/env python3
"""Replay for exact centroid and signed-check factorization of phase circuits."""
from itertools import product
from random import Random
from verify_factor_ordered_pauli_commuting_dilation import parity
from verify_factor_bounded_rank_readout_pencil import acc, basis, mul8, rowrank, xor
from verify_factor_variation_rank_projected_state import coords, extract_qf
from verify_factor_high_distance_path_padding import kernel
from verify_factor_projected_phase_core import (
    contained_action, group, normproj, phase_action, phase_poly, unsigned,
)


def apply(cols,y):
    return xor(v for j,v in enumerate(cols) if y>>j&1)


def transpose(m,n):
    return tuple(sum((v>>i&1)<<j for j,v in enumerate(m)) for i in range(n))


def pack(m,n):
    return xor(c<<(n*i) for i,c in enumerate(m))


def cols(m,n):
    return tuple((m>>(n*i))&((1<<n)-1) for i in range(n))


def matmul(a,b,n):
    return pack([apply(cols(a,n),x) for x in cols(b,n)],n)


def from_constraints(vs,n):
    piv={}
    for v in vs:
        while v:
            k=v.bit_length()
            if k not in piv:
                piv[k]=v
                break
            v^=piv[k]
    eq=list(piv.values())
    return kernel([sum((w>>i&1)<<j for j,w in enumerate(eq)) for i in range(n)])


def tensor(axes,n):
    return [[xor(a for a,t in axes if t&1 and a>>i&1 and a>>j&1)
              for j in range(n)] for i in range(n)]


def find_atoms(T,n):
    eq=[]
    for i,j,k in product(range(n),repeat=3):
        eq.append((T[j][k]<<(n*i))^(T[i][k]<<(n*j)))
    C=from_constraints(eq,n*n)
    assert all(matmul(a,b,n)==matmul(b,a,n) for a,b in product(C,repeat=2))
    U=kernel([matmul(a,a,n)^a for a in C])
    E=[apply(C,u) for u in U]
    I=pack([1<<i for i in range(n)],n)
    assert all(matmul(e,e,n)==e for e in E)
    parts=[I]
    for e in E:
        B=[]
        for v in parts:
            w=matmul(e,v,n)
            B.extend(u for u in (w,v^w) if u)
        parts=B
    assert xor(parts)==I
    for i,j in product(range(len(parts)),repeat=2):
        assert matmul(parts[i],parts[j],n)==(parts[i] if i==j else 0)
    assert len(parts)==len(E)
    return [basis(cols(p,n)) for p in parts]


def pick(x,inds):
    return sum((x>>j&1)<<i for i,j in enumerate(inds))


def project(mask,px,pz):
    return px&mask,pz&mask


def find_groups(H,n,atoms):
    lab={x|(z<<n) for x,z,k in H}
    hx=basis(lab)
    dual=from_constraints(hx,2*n)
    equations=[]
    for h,u in product(hx,dual):
        eq=sum(parity(u&h&(m|(m<<n)))<<i for i,m in enumerate(atoms))
        equations.append(eq)
    U=from_constraints(equations,len(atoms))
    want={m for m in range(1<<len(atoms))
          if all(((h&xor((w|(w<<n)) for i,w in enumerate(atoms) if m>>i&1)) in lab)
                 for h in hx)}
    assert set(coords(U))==want
    bunch={}
    for i,m in enumerate(atoms):
        key=tuple(v>>i&1 for v in U)
        bunch[key]=bunch.get(key,0)^m
    return list(bunch.values())


def run(A,existing,H,O,desc):
    n=len(existing).bit_length()-1
    T=tensor(A,n)
    assert all(any(any(parity(t&z) for t in row) for row in T) for z in range(1,1<<n))
    bm=find_atoms(T,n)
    assert sorted(map(len,bm))==sorted(desc[0])
    Q=[u for v in bm for u in v]
    us=coords(Q)
    qi={u:i for i,u in enumerate(us)}
    p=[existing[y] for y in us]
    masks=[]
    total=0
    for b in bm:
        mask=((1<<len(b))-1)<<total
        masks.append(mask)
        total+=len(b)
    p0=[sum(p[y&mask] for mask in masks)%8 for y in range(1<<n)]
    g=[(a-b)%8 for a,b in zip(p,p0)]
    extract_qf(g)
    def conjug(h):
        z=qi[h[1]]
        return contained_action(lambda a:phase_action(h,us[a])+g[a]-g[a^z],n,z)
    HH={conjug(h) for h in H}
    q=conjug(O)
    ms=find_groups(HH,n,masks)
    assert sorted(m.bit_count() for m in ms)==sorted(desc[1])
    N,D=normproj(existing,H,O)
    NX=DX=(1,0,0,0)
    qk=q[2]
    for i,m in enumerate(ms):
        ii=[j for j in range(n) if m>>j&1]
        cs=coords([1<<j for j in ii])
        hl={(pick(x,ii),pick(z,ii),k) for x,z,k in HH if (x|z)&~m==0}
        x,z=project(m,*q[:2])
        k=(x&z).bit_count()%4
        if i==len(ms)-1:
            k=qk%4
        qk-=k
        nn,dd=normproj([p0[y] for y in cs],hl,(pick(x,ii),pick(z,ii),k))
        NX=mul8(NX,nn)
        DX=mul8(DX,dd)
    assert N==NX and D==DX


def make(rng,sz,groups):
    n=sum(sz)
    masks=[]
    A=[]
    p=[]
    h=[]
    q=[]
    for u in sz:
        start=len(p)
        fs=[1<<(start+i) for i in range(u)]
        masks.append(xor(fs))
        p+=fs
        if u==1:
            A.append((fs[0],1))
        else:
            assert u==3
            x,y,z=fs
            A += [(x,-1),(y,-1),(z,-1),(x^y,1),(x^z,1),(y^z,1),(x^y^z,-1)]
        h.append(fs[0])
    gen=[(0,xor(h[i] for i in g),0) for g in groups]
    H=group(gen)
    x=rng.randrange(1<<n)
    z=rng.randrange(1<<n)
    rawO=(x,z,(x&z).bit_count()%4)
    cols0=basis(rng.choices(list(range(1<<n)),k=8*n)+p)
    us=coords(cols0)
    ui={u:i for i,u in enumerate(us)}
    AA=[(sum(parity(a&c)<<i for i,c in enumerate(cols0)),t) for a,t in A]
    d1=rng.choices(range(4),k=n)
    d2=[(i,j) for i in range(n) for j in range(i) if rng.randrange(2)]
    gp=[(2*sum(t for i,t in enumerate(d1) if a>>i&1)
          +4*sum(1 for i,j in d2 if a>>i&1 and a>>j&1))%8
        for a in range(1<<n)]
    pp=[(phase_poly(AA,y)+gp[y])%8 for y in range(1<<n)]
    def conj(h):
        z=ui[h[1]]
        return contained_action(lambda y:phase_action(h,us[y])+gp[y^z]-gp[y],n,z)
    return AA,pp,{conj(h) for h in H},conj(rawO)


def main():
    r=Random(242)
    schedules=[([3],[[0]]),([1,3],[[0],[1]]),([3,1,1],[[0,2],[1]]),
               ([3,3],[[0],[1]]),([3,3],[[0,1]]),
               ([3,3,1],[[0,1],[2]]),([3,3,3],[[0],[1,2]])]
    cases=0
    for sz,gr in schedules:
        desc=(sz,[sum(sz[i] for i in g) for g in gr])
        for _ in range(5):
            run(*make(r,sz,gr),desc)
            cases+=1
    print("PASS: %d exact dense-coordinate centroid/phase/signed-check factorizations"
          %cases)


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("run in normal Python mode, without -O")
    main()
