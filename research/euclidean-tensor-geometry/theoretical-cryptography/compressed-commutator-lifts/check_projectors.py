#!/usr/bin/env python3
"""Exact finite differences over Z/4 and independent geometric projector tests."""
from itertools import product
from random import Random

def mat(a,r,c):
    return [list(a[i*c:(i+1)*c]) for i in range(r)]

def flat(A):
    return [x for row in A for x in row]

def eye(n):
    return [[int(i==j) for j in range(n)] for i in range(n)]

def plus(A,B,z=4,sgn=1):
    return [[(x+sgn*y)%z for x,y in zip(a,b)] for a,b in zip(A,B)]

def mul(A,B,z=4):
    return [[sum(x*y for x,y in zip(a,b))%z for b in zip(*B)] for a in A]

def inv(A):
    (a,b),(c,d)=A
    det=(a*d-b*c)%4
    assert det&1
    return [[det*d%4,-det*b%4],[-det*c%4,det*a%4]]

def C(A,B):
    return mul(mul(mul(A,B),inv(A)),inv(B))

def gf(x,y):
    z=(x if y&1 else 0)^((x<<1) if y&2 else 0)
    return z^7 if z&4 else z

def fm(A,B):
    return [[xor(gf(x,y) for x,y in zip(a,b)) for b in zip(*B)] for a in A]

def xor(a):
    out=0
    for x in a:out^=x
    return out

def fr(A):
    if not any(flat(A)):return 0
    if len(A)==1:return 1
    return 2 if gf(A[0][0],A[1][1])^gf(A[0][1],A[1][0]) else 1

def compatible(L,R):
    # The decomposition is precisely the image/kernel of such an idempotent.
    p,q=len(R[0]),len(L)
    for x in product(range(4),repeat=p*q):
        W=fm(fm(R,mat(x,p,q)),L)
        if fm(W,W)==W:
            yield W,fr(W)

def image_code(x):
    assert all(t%2==0 for t in x)
    return sum((t//2%2)<<i for i,t in enumerate(x))

def span_insert(piv,w):
    while w:
        j=w.bit_length()-1
        if j not in piv:
            piv[j]=w
            return w
        w^=piv[j]
    return 0

def finite_diff(fn, mats):
    slots=[(i,j,k) for i,A in enumerate(mats) for j,a in enumerate(A)
           for k in range(len(a))]
    y=fn(mats)
    if any(t%2 for t in y): return None
    piv={}
    for i,j,k in slots:
        a=mats[i][j][k];mats[i][j][k]=(a+2)%4
        z=fn(mats)
        mats[i][j][k]=a
        span_insert(piv,image_code([u-v for u,v in zip(z,y)]))
    r=len(piv)
    ok=not span_insert(piv,image_code(y))
    return ok,r,bool(image_code(y)),len(slots)

def eval_A(n,arrows,G,LR,lamb):
    M=[[[0]*d for _ in range(d)] for d in n]
    for i,(u,v) in enumerate(arrows):
        A,B=G[2*i:2*i+2]
        M[v]=plus(M[v],mul(A,B))
        M[u]=plus(M[u],mul(B,A),sgn=-1)
    out=[]
    for v,(L,R) in enumerate(LR):
        D=plus(M[v],[[lamb[v]*x for x in row] for row in eye(n[v])],sgn=-1)
        out.extend(flat(mul(mul(L,D),R)))
    return out

def eval_G(G,LR,lam):
    P=eye(2)
    for j in range(0,len(G),2):P=mul(P,C(G[j],G[j+1]))
    D=plus(P,[[lam*x for x in row] for row in eye(2)],sgn=-1)
    return flat(mul(mul(LR[0][0],D),LR[0][1]))

def flags(z,L,R,fixed):
    L=[row.copy() for row in L];R=[row.copy() for row in R]
    if fixed and len(L)==1 and len(R[0])==1 and not mul(L,R,2)[0][0] and mul(L,R)[0][0]:
        # Lift the orthogonal residue flags in the same relative position.
        j=next(i for i,x in enumerate(L[0]) if x)
        R[j][0]^=2
    return L,R

def check(n,arcs,G,LR,lamb,fixed,group=False):
    G=[[row.copy() for row in A] for A in G]
    k=len(G)
    F0=[(mat([x&1 for x in flat(L)],len(L),len(L[0])),
         mat([x&1 for x in flat(R)],len(R),len(R[0]))) for L,R in LR]
    def fn(M):
        actual=LR if fixed else [(M[k+2*i],M[k+2*i+1]) for i in range(len(n))]
        return eval_G(M[:k],actual,lamb[0]) if group else eval_A(n,arcs,M[:k],actual,lamb)
    ans=finite_diff(fn,G if fixed else G+[A for F in LR for A in F])
    if ans is None:return None
    geom=set()
    for Wd in product(*(list(compatible(L,R)) for L,R in F0)):
        W=[x for x,r in Wd];d=tuple(r for x,r in Wd)
        if group:
            if any(fm(W[0],A)!=fm(A,W[0]) for A in G):continue
        else:
            if any(fm(W[v],G[2*i])!=fm(G[2*i],W[u]) or
                   fm(W[u],G[2*i+1])!=fm(G[2*i+1],W[v])
                   for i,(u,v) in enumerate(arcs)):continue
        geom.add(d)
    assert tuple(0 for _ in n) in geom
    ok=(all(pow(lamb[0],d[0],4)==1 for d in geom) if group else
        all(sum(x*y for x,y in zip(lamb,d))%4==0 for d in geom))
    assert ans[0]==ok,(n,arcs,G,LR,lamb,fixed,group,geom,ans)
    return ans,len(geom)

def run():
    rng=Random(498615)
    invertible=[mat(x,2,2) for x in product(range(2),repeat=4)
                if (x[0]*x[3]-x[1]*x[2])%2]
    def randmat(a,b):return mat([rng.randrange(2) for _ in range(a*b)],a,b)
    def pair(d,fixed):
        if d==1 or rng.randrange(5)==0:L=eye(d)
        else:L=[list(rng.choice(((0,1),(1,0),(1,1))))]
        if d==1 or rng.randrange(5)==0:R=eye(d)
        else:R=[[x] for x in rng.choice(((0,1),(1,0),(1,1)))]
        return flags(d,L,R,fixed)
    for group in (False,True):
        for fixed in (False,True):
            M=[0]*5
            for t in range(700):
                if group:
                    n=(2,);arcs=()
                    G=[rng.choice(invertible) for _ in range(2+2*(t%2))]
                    lamb=(rng.choice((1,3)),)
                else:
                    n=(2,) if t%3 else (1,2)
                    arcs=(((0,0),)*(1+t%2) if len(n)==1 else ((0,1),(1,1)))
                    G=[A for u,v in arcs for A in (randmat(n[v],n[u]),randmat(n[u],n[v]))]
                    lamb=tuple(0 if t%4==0 else rng.randrange(4) for _ in n)
                LR=[pair(d,fixed) for d in n]
                z=check(n,arcs,G,LR,lamb,fixed,group)
                if z is None:continue
                (yes,rank,defect,_),profiles=z
                for j,x in enumerate((1,yes,not yes,defect,profiles)):
                    M[j]+=x
            assert all(M[:4])
            print("group / fixed / residue cases / yes / no / nonzero initial / profiles:",
                  int(group),int(fixed),*M)

    I=eye(2);Z=[[0,0],[0,0]];U=[[0,1],[1,1]]
    a=check((2,),((0,0),),[U,Z],[(I,I)],(2,),True)
    b=check((2,),((0,0),),[[[0,0],[0,1]],Z],[([[1,1]],[[1],[0]])],(2,),True)
    c=check((2,),(),[],[([[1,1]],[[1],[0]])],(3,),True,True)
    d=check((2,),(),[U,I],[(I,I)],(3,),True,True)
    # An absolutely simple pair, repeated with its reverse, admits a scalar -1 lift.
    V=[[0,1],[1,0]]
    e=check((2,),(),[U,V,V,U],[(I,I)],(3,),True,True)
    assert [z[0][0] for z in (a,b,c,d,e)]==[False,True,False,False,True]
    print("geometric / stronger complement / empty word / split group / simple group:",
           *(int(z[0][0]) for z in (a,b,c,d,e)))
    print("PASS geometric projector criteria and exact finite differences")
if __name__=="__main__":run()
