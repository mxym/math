#!/usr/bin/env python3
"""Exact decision-gap and support certificate for the signed pivot example."""
from fractions import Fraction as F
from itertools import combinations
import verify_factor_transparent_fault_frames as V
import verify_factor_transfer_mask_sampler as T
import verify_factor_signed_clifford_fourier as W

if not __debug__: raise RuntimeError("Run without -O")

def possible_quadratic(rows,n):
    terms=[0]+[1<<i for i in range(n)]+[(1<<i)|(1<<j) for i,j in combinations(range(n),2)]
    B={}
    for x,v in rows:
        t=sum((x&m==m)<<i for i,m in enumerate(terms))
        while t and t.bit_length()-1 in B:
            s,w=B[t.bit_length()-1]
            t^=s;v^=w
        if not t:
            if v:return False
        else:B[t.bit_length()-1]=t,v
    return True

def planes():
    A={W.label(a,b):W.exp_sign(a,b) for a in range(8) for b in range(8)}
    for l in range(1,8):
        R=[(a,v) for a,v in A.items() if (a&l).bit_count()%2]
        S=[(a,v) for a,v in A.items() if not (a&l).bit_count()%2]
        assert possible_quadratic(R,6) and not possible_quadratic(S,6)

def example():
    S=[("H",i) for i in range(3)]+[("D",0,1,2)]+[
            ("H",i) for i in range(3)]+[("D",0,1,2),("H",0)]
    C,h,P=W.compile_plan(S,4)
    assert h==15 and P==[[3,4,5,6],[10,11,12,13]]
    def view(w,deleted):
        a=W.ket(C,w,{0:1},deleted)
        return W.obs(a,a,0,1)
    D=T.fwht([view(w,True) for w in range(1<<h)])
    expected={}
    for b,c in ((1,0),(0,1),(1,1)):
        for a in range(16):
            s,r,A,B=[a>>j&1 for j in range(4)]
            d=(b<<1)|(c<<2)|(s*b<<3)|(s*c<<4)|(r<<5)|(1<<7)|(A<<10)|(B<<11)|(1<<13)
            assert d and d not in expected
            expected[d]=(V.sgn(s^A*b^B*c),s*r^A*B)
    assert len(expected)==48 and set(expected)=={i for i,n in enumerate(D) if n}
    for d,(v,w) in expected.items():
        assert D[d]*16==(1<<(h+7))*v
        assert W.sign(P,d)==V.sgn(w)
    assert not possible_quadratic([(d,v[1]) for d,v in expected.items()],h)
    assert F(view(0,False),128)==F(1,4)
    return S,expected

def boost(S,old):
    C,h,P=W.compile_plan([("H",1),("H",2),("D",1,0,2),("H",2)],4)
    assert h==7
    for u in (0,1):
        for v in (0,1):
            S1=0
            for w in range(1<<h):
                a=W.ket(C,w,{u:1},True)
                b=W.ket(C,w,{v:1},True)
                S1+=W.obs(a,b,0,4)*V.sgn((w>>1)&1)
            assert F(S1,1<<(h+3))==F((1+V.sgn(u))*int(u==v),4)
    B=S+[("H",3),("H",4),("D",3,0,4),("H",4)]
    C,h,P=W.compile_plan(B,4)
    a=W.ket(C,0,{0:1},False)
    assert F(W.obs(a,a,0,16),1<<10)==F(5,8)
    assert len(old)==48
    assert all(W.sign(P,d|(1<<16))==V.sgn(s) for d,(v,s) in old.items())

if __name__=="__main__":
    planes()
    S,D=example()
    boost(S,D)
    print("PASS seven affine/linear pivot pairs; 48 exact characters; restricted quadratic obstruction at 5/8 ideal gap")
