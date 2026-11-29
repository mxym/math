# Exact probability tensors, longest-word cuts, and end-to-end finite runs.
from collections import defaultdict
from fractions import Fraction as Q
import random
def add(x,y,c=1):
    out=defaultdict(Q,x)
    for w,v in y.items():
        out[w]+=c*v
    return {w:v for w,v in out.items() if v}
def mul(x,y):
    out=defaultdict(Q)
    for a,u in x.items():
        for b,v in y.items():
            out[a+b]+=u*v
    return dict(out)
def norm(x):
    c=sum(x.values())
    return {w:a/c for w,a in x.items()}
def power(x,r):
    v={"":Q(1)}
    for _ in range(r):
        v=mul(v,x)
    return v
def split(U,s):
    rows=defaultdict(dict)
    for w,c in U.items():
        rows[w[:s]][w[s:]]=c
    row=next(iter(rows.values()))
    Y=norm(row)
    X={w:sum(a.values()) for w,a in rows.items()}
    for w,a in rows.items():
        if norm(a)!=Y:
            return None
    return norm(X),Y
def primitive(U):
    s=len(next(iter(U)))
    for d in range(1,s):
        if s%d==0:
            test=split(U,d)
            if test is not None and power(test[0],s//d)==U:
                return test[0],s//d
    return U,1
def trim(p):
    p=list(p)
    while p and not p[-1]:
        p.pop()
    return p
def pgcd(a,b):
    a,b=trim(a),trim(b)
    while b:
        while len(a)>=len(b):
            d=len(a)-len(b)
            c=a[-1]/b[-1]
            for i,x in enumerate(b):
                a[i+d]-=c*x
            a=trim(a)
        a,b=b,a
    return [t/a[0] for t in a] if a else []
def gcdu(P,U,L):
    w=next(iter(U))
    b=U[w]
    s=len(w)
    p=P
    polys=defaultdict(lambda:[Q(0)]*(L//s+1))
    for j in range(L//s+1):
        q={v[s:]:a/b for v,a in p.items() if v.startswith(w)}
        t=add(p,mul(U,q),-1)
        for z,c in t.items():
            polys[z][j]=c
        p=q
    R=polys.pop("")
    for A in polys.values():
        R=pgcd(R,A)
        if len(R)==1:
            break
    return trim(R)
def scalar_in(U,F):
    X={"":Q(1)}
    S={}
    for q in F:
        S=add(S,X,q)
        X=mul(X,U)
    return S
def divide(P,F,L):
    A=add(F,{"":Q(1)},-1)
    rem=P
    out={}
    for i in range(L+1):
        H={w:q for w,q in rem.items() if len(w)==i}
        out.update(H)
        rem=add(add(rem,H,-1),mul(A,H),-1)
    assert not rem
    assert mul(F,out)==P
    return out
def extract(P):
    L=max(map(len,P))
    T={w:q for w,q in P.items() if len(w)==L}
    W=next(iter(T))
    C=[s for s in range(L+1) if split(T,s) is not None]
    intervals={}
    def slice(l,r):
        if (l,r) not in intervals:
            B={w[l:r]:a for w,a in T.items() if w[:l]==W[:l] and w[r:]==W[r:]}
            intervals[l,r]=norm(B)
        return intervals[l,r]
    J=0
    results=[]
    choices=0
    while P!={"":Q(1)}:
        options=[]
        for r in C:
            if r<=J:
                continue
            X=slice(J,r)
            U,s=primitive(X)
            if s!=1:
                continue
            G=gcdu(P,U,L-J)
            choices+=1
            if len(G)>1:
                options.append((U,G,r-J))
        assert len(options)<=1
        if not options:
            return None,choices
        U,F,s=options[0]
        if any(v<0 for v in F):
            return None,choices
        P=divide(P,scalar_in(U,F),L-J)
        J+=(len(F)-1)*s
        assert J in C
        results.append((U,F))
    assert J==L
    return results,choices
def poly_mul(F,G):
    H=[Q(0)]*(len(F)+len(G)-1)
    for i,x in enumerate(F):
        for j,y in enumerate(G):
            H[i+j]+=x*y
    return H
D=[norm({"a":Q(1),"b":Q(1)}), norm({"a":Q(1),"b":Q(2)}),
   norm({"aa":Q(1),"bb":Q(1)}), norm({"ab":Q(1),"ba":Q(2)}),
   norm({"aaa":Q(2),"abb":Q(1),"baa":Q(3)})]
assert all(primitive(v)[1]==1 for v in D)
assert split(D[2],1) is None
assert primitive(power(D[2],2))==(D[2],2)
R=random.Random(55832)
tests=runs=choices=mass=0
for j in range(72):
    P={"":Q(1)}
    want=[]
    for v in range(R.randrange(1,5)):
        u=R.choice(D)
        s=R.choice((1,1,2))
        a=Q(R.randrange(1,5),R.randrange(1,5))
        F=[Q(1)]+[Q(0)]*(s-1)+[a]
        P=mul(P,scalar_in(u,F))
        if want and want[-1][0]==u:
            want[-1]=(u,poly_mul(want[-1][1],F))
        else:
            want.append((u,F))
    actual,c=extract(P)
    assert actual==want,(actual,want)
    tests+=1
    runs+=len(want)
    choices+=c
    mass+=len(P)
for P in [{"":Q(1),"a":Q(1),"ab":Q(1),"bb":Q(2)},
          {"":Q(1),"a":Q(1),"bba":Q(1),"aab":Q(1)}]:
    assert extract(P)[0] is None
print("probability panels / canonical runs / primitive candidate checks / support terms:",tests,runs,choices,mass)
print("correlated primitive controls / nonrepresentable controls:",3,2)
print("PASS exact highest tensor cuts and full run recognition")
