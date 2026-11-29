#!/usr/bin/env python3
"""Verify short-code frozen-axis rotations and recycled H-resource identities."""
from itertools import product
from verify_factor_coherent_uniform_local_views import (
    Code, dot, bits, powerset_span, reroute, walks, xor_many,
)
from verify_factor_stabilizer_seeded_uniform_local_views import change_basis

if not __debug__:
    raise RuntimeError("run without -O")


def fixed_trace_basis(F,e):
    U=[e]
    # Skip dependent residual generators; rank is small in this test.
    residual=[]
    for b in [1<<i for i in range(F.a)]:
        b^=e if F.pair(e,b) else 0
        if b not in powerset_span(residual):
            residual.append(b)
    while residual:
        z=next((r for r in residual if F.pair(r,r)),0)
        if z:
            residual.remove(z)
            residual=[r^(z if F.pair(z,r) else 0) for r in residual]
            U.append(z)
        else:
            z=residual.pop()
            w=next(r for r in residual if F.pair(z,r))
            residual.remove(w)
            residual=[r^(z if F.pair(w,r) else 0)^(w if F.pair(z,r) else 0)
                      for r in residual]
            v=U.pop()
            U += [v^z,v^w,v^z^w]
    assert U[0]==e and len(U)==F.a
    assert all(F.pair(x,y)==(i==j) for i,x in enumerate(U) for j,y in enumerate(U))
    return U


def make(mod, special):
    X,Z=Code(mod),Code(mod)
    F=X.F
    if special:
        e=8
        assert e!=1 and F.tr[e]==F.tr[F.M[F.M[e][e]][e]]==1
        U=fixed_trace_basis(F,e)
    else:
        U=F.orthobasis()
    L=X.q-1
    b=(L-1)//3
    d=b+1
    k=(d-1)//2
    change_basis(X,U,U,b+1,k)
    change_basis(Z,U,U,L-b,k)
    assert X.constant==Z.constant
    return X,Z,d


class ExcludeCenter:
    def __init__(self,Z,r):
        self.code=Z
        self.r=r
        self.k=Z.k

    def center(self,s,t):
        P=self.code.decode(s|t,self.k-1)
        if P is None:
            return None
        v=self.code.eval(P)
        if v==self.r or not v&t:
            return None
        c=v^t
        return c if (s^c).bit_count()<self.k else None


def phases(X):
    F=X.F
    q=X.q
    phases=0
    for u,v,xx,yy in product(range(min(q,8)),repeat=4):
        # All-axis H following X^u Z^v, then X^v and Z^u.
        out=yy^v
        actual=dot(v,xx)^dot(xx^u,yy)^dot(u,out)
        assert actual==dot(xx,out)^dot(u,v)
        phases+=1
    sig=0
    for x,y in product(range(q),repeat=2):
        xx,yy=X.dec[x],X.dec[y]
        assert F.tr[F.M[xx][yy]]==dot(x,y)
        sig+=1
    mono=0
    for i,j in product(range(X.h),repeat=2):
        assert xor_many(F.M[p[i]][p[j]] for p in X.pows)==(i==j==0)
        mono+=1
    return phases,sig,mono


def route_proofs(X,Z,d):
    counted=detours=stabs=0
    for j,r in enumerate(X.constant):
        t=r&-r
        mask=r^t
        D=ExcludeCenter(Z,r)
        assert D.center(mask,t) is None
        assert Z.eval(Z.decode(mask|t,Z.k-1))==r  # this center really is omitted
        c=next(v for v in Z.G if v&t)^t
        path,rs=reroute(D,t,walks(0,c)+walks(c,mask)[1:])
        assert rs>0 and path[0]==0 and path[-1]==mask
        assert all((s^u).bit_count()==1 for s,u in zip(path,path[1:]))
        assert all(D.center(s,t) is None for s in path)
        counted+=len(path)
        detours+=rs
        if X.q!=8:
            continue
        # Exhaust actual normalizer labels at the small size. Keep one
        # other axis arbitrary data, and fix the third axis in |+>.
        free=(j+1)%X.a
        plus=(j+2)%X.a
        for after in (False,True):
            Xlabels=powerset_span(X.G+[X.constant[free],X.constant[plus]]+([r] if after else []))
            Zlabels=powerset_span(Z.G+[Z.constant[free]]+([] if after else [r]))
            for s in path:
                for z in Zlabels:
                    z1=z^(s if z&t else 0)
                    stabs+=len(Xlabels)
                    if z1.bit_count()>X.k:
                        continue
                    for x in Xlabels:
                        if x==z==0:
                            continue
                        x1=x^(r&z)
                        x1^=t if dot(x1,s) else 0
                        assert (x1|z1).bit_count()>X.k
    return counted,detours,stabs


if __name__=="__main__":
    for mod,special in ((11,False),(37,True)):
        X,Z,d=make(mod,special)
        print("q=%d d=%d k=%d phase=%s verified routes=%s"
              %(X.q,d,X.k,phases(X),route_proofs(X,Z,d)))
    print("PASS")
