#!/usr/bin/env python3
"""Exact replay for input-stabilizer dressing and fixed-readout erasure."""
from itertools import product
from random import Random
from verify_factor_ordered_pauli_commuting_dilation import comm, heis, mul, parity


def active(ps, js):
    return [ps[j] for j in js]


def safe(ps,j,n):
    return [c for c in range(1<<n)
            if all(not comm((0,c,0),q) for q in ps[j:])]


def dress(ps,cs):
    return [mul(p,(0,c,0)) for p,c in zip(ps,cs)]


def erase_ok(ps,o,j,n):
    return any(
        not comm(mul(ps[j],(0,c,0)),o)
        and all(not comm(mul(ps[j],(0,c,0)),q) for q in ps[:j])
        for c in safe(ps,j,n)
    )


def all_endpoints(ps,o,n):
    endpoints={}
    q=[tuple(range(len(ps)))]
    seen=set(q)
    while q:
        I=q.pop()
        a=active(ps,I)
        clean=True
        for j in range(len(I)):
            if erase_ok(a,o,j,n):
                clean=False
                J=I[:j]+I[j+1:]
                if J not in seen:
                    seen.add(J)
                    q.append(J)
        if clean:
            endpoints[I]=a
    return endpoints,seen


def elim(rows):
    basis={}
    for row in rows:
        b=xor_reduce(row,basis)
        if b:
            basis[b.bit_length()-1]=b
    return basis


def xor_reduce(row,basis):
    for k,v in sorted(basis.items(),reverse=True):
        if row>>k&1:
            row^=v
    return row


def profiles(ps,c):
    return sum(comm((0,c,0),p)<<j for j,p in enumerate(ps))


def G(ps):
    return [sum(comm(p,q)<<j for j,q in enumerate(ps[:i]))
            for i,p in enumerate(ps)]


def formulation(ps,n):
    T=elim(profiles(ps,1<<j) for j in range(n))
    rows=G(ps)
    quo=[xor_reduce(g,T) for g in rows]
    d=len(elim(quo))
    ds=[]
    for j,(a,b) in enumerate(zip(rows,quo)):
        w=[c for c in safe(ps,j,n) if profiles(ps,c)==a^b]
        assert w
        ds.append(w[0])
    z=dress(ps,ds)
    assert G(z)==quo and len(elim(G(z)))==d
    return d,z


def upscale(ans,steps):
    a,b=ans
    for _ in range(steps):
        a,b=2*b,a
    return a,b


def one_case(ps,o,ts,n,rng,all_choices):
    # Direct all-outcome checks comparing arbitrary signs, not just supports.
    q,d=0,0
    width,z=formulation(ps,n)
    assert heis(ps,ts,o)==heis(z,ts,o)
    choices=[safe(ps,j,n) for j in range(len(ps))]
    if all_choices:
        live=min(len(elim(G(dress(ps,z)))) for z in product(*choices))
        assert live==width
        q+=1
    end,states=all_endpoints(ps,o,n)
    assert len(end)==1
    I=next(iter(end))
    endwidth,enddress=formulation(active(ps,I),n)
    for S in states:
        a=active(ps,S)
        t=active(ts,S)
        assert heis(ps,ts,o)==upscale(heis(a,t,o),len(ps)-len(a))
        r=len(S)
        c=[rng.choice(safe(a,j,n)) for j in range(r)]
        v=dress(a,c)
        for j in range(r):
            assert erase_ok(a,o,j,n)==erase_ok(v,o,j,n)
            d+=1
        assert formulation(a,n)[0]>=endwidth
    assert heis(ps,ts,o)==upscale(heis(enddress,active(ts,I),o),
                                   len(ps)-len(enddress))
    return q,d,len(states)


def main():
    rng=Random(233)
    checks=cases=rules=sets=0
    for n in (1,2,3):
        pa=[(x,z,parity(x&z)+k)
            for x,z,k in product(range(1<<n),range(1<<n),(0,2))]
        for m in range(7):
            for _ in range(12):
                a=rng.choices(pa,k=m)
                ts=rng.choices((1,3,5,7),k=m)
                q,d,s=one_case(a,rng.choice(pa),ts,n,rng,n<=2 and m<=5)
                cases+=1
                checks+=q
                rules+=d
                sets+=s
    n=8
    m=6
    a=[(1,1,1)] + [(2,1 | (1<<(j+2)),0) if j%2==0
                    else (0,3 | (1<<(j+2)),0) for j in range(m)]
    o=(1,0,0)
    assert all(comm(p,o) for p in a)
    assert len(elim(G(a)))==m
    assert formulation(a,n)[0]==m-2
    end,_=all_endpoints(a,o,n)
    assert list(end)==[(0,)] and formulation([a[0]],n)[0]==0
    assert heis([a[0]],[1],o)==(-1,0)
    print("PASS: %d exact circuits, %d complete dressing minima, %d reachable erasure states,"
          " %d eligibility invariance tests, tagged witness"
          %(cases,checks,sets,rules))


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("run in normal Python mode, without -O")
    main()
