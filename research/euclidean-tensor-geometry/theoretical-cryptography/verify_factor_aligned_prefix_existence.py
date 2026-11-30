#!/usr/bin/env python3
"""Exact replay for doubled-CCZ NAE and prefix-existence reductions."""
from fractions import Fraction
from itertools import combinations
from random import Random
from verify_factor_uniform_aligned_compilation import (
    backwards, exact_circuit, get, physical_compiler, static_character,
)

if not __debug__:
    raise RuntimeError("Run without -O.")
def double_nae(m, clauses, padded=False):
    t=2*m+6*len(clauses)
    rev=[('H',t)]
    rev += [('Z',t,2*m+6*j+i) for j in range(len(clauses)) for i in (0,3)]
    rev += [('T',t,i,m+i) for i in range(m)] + [('H',i) for i in range(m)]
    for j, clause in enumerate(clauses):
        A=tuple(2*m+6*j+i for i in range(3))
        B=tuple(x+3 for x in A)
        fan=[('C',i,x) for i,x in zip(list(clause)*2,A+B)]
        rev += fan + [('T',*A),('T',*B)] + list(reversed(fan))
        # Input CSS state uniform on (x,x+lambda*111), from all-plus input.
        rev += list(reversed([('H',B[1]),('H',B[2]),('C',B[0],B[1]),('C',B[0],B[2])]
                             + [('C',a,b) for a,b in zip(A,B)]))
    if not padded:
        return t+1,list(reversed(rev)),t,None
    p,q=t+1,t+2
    full_rev=[('H',p),('T',p,t,q),('H',t),('H',t)]+rev+[('H',q)]
    return t+3,list(reversed(full_rev)),p,t

def check_nae(m, clauses, padded):
    n,circuit,p,t=double_nae(m,clauses,padded)
    comp=physical_compiler(n,circuit)
    d=backwards(comp,p)
    ms=1<<comp[1][p]
    assert all(static_character(comp,a,ms)==z for a,z in d.items())
    num=sum(all(get(x,e) not in (0,7) for e in clauses) for x in range(1<<m))
    paths=num*(1<<len(clauses))
    active=m+2*len(clauses)
    if padded:
        hads=[(u,v) for (op,*args) in reversed(comp[-1])
              if op=='H' and args[0]==t for _,u,v in [args]]
        # Two explicit HH gates are the first t-Hs in reverse order;
        # a of the predecessor of the first equals incoming Z_t=s.
        tag=hads[0][0]
        assert len(d)==2+2*paths
        assert sum(a>>tag&1 for a in d)==2*paths
        assert all(r==(active+1 if a>>tag&1 else 1) for a,(s,r) in d.items())
        val=Fraction(1)
    else:
        assert len(d)==paths
        assert all((s,r)==(1,active) for s,r in d.values())
        val=Fraction(paths,1<<active)
    assert sum((Fraction(s,1<<r) for s,r in d.values()),Fraction(0))==val
    if n<=16:
        assert exact_circuit(n,circuit,p)==val
    return len(d),not num

def main():
    total=unsat=tries=0
    rng=Random(330)
    for m in range(3,6):
        es=list(combinations(range(m),3))
        for code in (range(1<<len(es)) if m<5 else rng.sample(range(1<<len(es)),25)):
            sel=[e for j,e in enumerate(es) if code>>j&1]
            for opt in (False,True):
                k,z=check_nae(m,sel,opt)
                total+=k
                unsat+=z
                tries+=1
    fano=[(0,1,2),(0,3,4),(0,5,6),(1,3,5),(1,4,6),(2,3,6),(2,4,5)]
    assert check_nae(7,fano,False)==(0,True)
    assert check_nae(7,fano,True)==(2,True)
    assert not check_nae(7,fano[1:],False)[1]
    print("PASS",tries+3,"circuits,",unsat+2,"unsatisfiable,",total+2,"checked keys plus punctured Fano")

if __name__=="__main__":
    main()
