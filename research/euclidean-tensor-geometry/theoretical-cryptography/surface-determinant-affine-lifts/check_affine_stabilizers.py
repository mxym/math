#!/usr/bin/env python3
"""Independent finite-difference systems over Z/9 and W2(F4)."""
from itertools import product
from random import Random

def make(p,q,plus,times,ip,im,res,lift,inc,proj):
    o=object.__new__(type("AR",(),{}))
    o.p=p;o.q=q;o.q2=q*q
    o.add=plus;o.mul=times;o.fa=ip;o.fm=im
    o.res=res;o.lift=lift;o.inc=inc;o.proj=proj
    o.neg=[next(y for y in range(q*q) if plus(x,y)==0) for x in range(q*q)]
    o.rad=[next(y for y in range(q) if ip(x,y)==0) for x in range(q)]
    o.ri={x:next(y for y in range(q*q) if times(x,y)==1) for x in range(q*q) if res(x)}
    o.fi={x:next(y for y in range(q) if im(x,y)==1) for x in range(1,q)}
    return o
def prime3():
    return make(3,3,lambda x,y:(x+y)%9,lambda x,y:x*y%9,lambda x,y:(x+y)%3,
                lambda x,y:x*y%3,lambda x:x%3,lambda x:x,lambda x:3*x,lambda x:(x%9)//3)
def f4():
    def rm(x,y):
        a,b=x%4,x//4;c,d=y%4,y//4
        return ((a*c-b*d)%4)+4*((a*d+b*c-b*d)%4)
    def sm(x,y):
        return ((x%4+y%4)%4)+4*((x//4+y//4)%4)
    def fm(x,y):
        z=(x if y&1 else 0)^((x<<1) if y&2 else 0)
        return z^7 if z&4 else z
    return make(2,4,sm,rm,lambda x,y:x^y,fm,
                lambda x:(x&1)|((x//4&1)<<1),lambda x:(x&1)+4*(x>>1),
                lambda x:2*(x&1)+8*(x>>1),lambda x:(x//2&1)|((x//8&1)<<1))
def exp(x,k,m):
    z=1
    while k:
        if k&1:z=m(z,x)
        x=m(x,x);k>>=1
    return z
def eye(n):
    return tuple(int(a==b) for a in range(n) for b in range(n))
def matmul(n,A,B,add,mul):
    out=[]
    for a in range(n):
        for b in range(n):
            v=0
            for c in range(n):v=add(v,mul(A[a*n+c],B[c*n+b]))
            out.append(v)
    return tuple(out)
def factor(R,n,A):
    B=[list(A[i*n:(i+1)*n])+[int(i==j) for j in range(n)] for i in range(n)]
    D=1
    for i in range(n):
        r=next((k for k in range(i,n) if R.res(B[k][i])),None)
        if r is None:return 0,()
        if r!=i:B[r],B[i]=B[i],B[r];D=R.neg[D]
        a=B[i][i];D=R.mul(D,a)
        B[i]=[R.mul(x,R.ri[a]) for x in B[i]]
        for k in range(n):
            if k==i:continue
            a=B[k][i]
            if a:B[k]=[R.add(x,R.neg[R.mul(a,y)]) for x,y in zip(B[k],B[i])]
    return D,tuple(x for b in B for x in b[n:])
def image_reduce(R,piv,row):
    row=list(row)
    for j,w in sorted(piv.items()):
        a=row[j]
        if a:row=[R.fa(x,R.rad[R.fm(a,y)]) for x,y in zip(row,w)]
    return row
def insert(R,piv,row):
    row=image_reduce(R,piv,row)
    j=next((i for i,r in enumerate(row) if r),None)
    if j is not None:piv[j]=[R.fm(a,R.fi[row[j]]) for a in row]
def nullspace(R,piv,n):
    for j in range(n):
        if j in piv:continue
        x=[0]*n;x[j]=1
        for i,w in sorted(piv.items(),reverse=True):
            t=0
            for a,b in zip(w,x):t=R.fa(t,R.fm(a,b))
            x[i]=R.rad[t]
        yield x
def projector_shifts(R,n,G,squares=0):
    N=n*n;M=len(G);piv={}
    us=[tuple(int(i==j) for i in range(N)) for j in range(N)]
    for j,X in enumerate(G):
        Cs=[]
        for W in us:
            A=matmul(n,X,W,R.fa,R.fm);B=matmul(n,W,X,R.fa,R.fm)
            Cs.append(tuple(R.fa(x,y if j>=M-squares else R.rad[y]) for x,y in zip(A,B)))
        for i in range(N):
            insert(R,piv,[c[i] for c in Cs]+[X[i] if k==j else 0 for k in range(M)])
    out=[]
    for s in nullspace(R,piv,N+M):
        tr=0
        for i in range(n):tr=R.fa(tr,s[i*n+i])
        out.append((tr,s[N:]))
    return out
def word(R,n,G,squares=0):
    det=[];inv=[]
    for X in G:
        d,Y=factor(R,n,X);assert d
        det.append(d);inv.append(Y)
    mm=lambda A,B:matmul(n,A,B,R.add,R.mul)
    P=eye(n)
    g=len(G)-squares
    for j in range(0,g,2):
        P=mm(mm(mm(mm(P,G[j]),G[j+1]),inv[j]),inv[j+1])
    for j in range(g,len(G)):P=mm(mm(P,G[j]),G[j])
    return P+tuple(det)
def cycle(t,n=None):
    if n is None:n=len(t)
    return tuple(int(i==t[j]) for i in range(n) for j in range(n))
def test(R,n,G,sequences,squares=0):
    N=n*n;M=len(G)
    G=[tuple(X) for X in G]
    H=[tuple(R.lift(v) for v in X) for X in G]
    Y=word(R,n,H,squares)
    residue=tuple(map(R.res,Y))
    mu=residue[0]
    assert mu and residue[:N]==tuple(mu*v for v in eye(n))
    # Obtain the arithmetic derivative by actual finite differences on the ring.
    piv={}
    for i,A in enumerate(H):
        for j,x in enumerate(A):
            G1=H.copy();a=list(A);a[j]=R.add(x,R.inc(1));G1[i]=tuple(a)
            Z=tuple(R.add(v,R.neg[w]) for v,w in zip(word(R,n,G1,squares),Y))
            assert not any(map(R.res,Z))
            insert(R,piv,[R.proj(z) for z in Z])
    B=projector_shifts(R,n,G,squares)
    assert len(piv)+len(B)==N+M
    Q={}
    for a,s in B:insert(R,Q,s)
    shift_rank=len(Q)
    # Teich lift via repeated squaring of a residue root. The checker does not
    # choose any special lifts of the matrices to test solvability.
    def teich(x):
        z=exp(x,R.q//R.p,R.fm)
        return exp(R.lift(z),R.p,R.mul)
    successes=total=0
    for vals in sequences:
        ell=vals[0];eta=vals[1:];assert len(eta)==M
        rhs=[R.mul(teich(mu),R.add(1,R.inc(ell)))*v for v in eye(n)]
        rhs += [R.mul(teich(r),R.add(1,R.inc(e))) for r,e in zip(residue[N:],eta)]
        D=[R.add(v,R.neg[w]) for v,w in zip(rhs,Y)]
        assert not any(map(R.res,D))
        yes=not any(image_reduce(R,piv,[R.proj(v) for v in D]))
        want=True
        for tr,s in B:
            t=R.fm(tr,ell)
            for j in range(0,M-squares,2):
                t=R.fa(t,R.fm(s[j+1],eta[j]))
                t=R.fa(t,R.rad[R.fm(s[j],eta[j+1])])
            sigma=R.proj(R.add(1,1)) if R.p==2 and n%4==2 else 0
            for j in range(M-squares,M):t=R.fa(t,R.fm(s[j],R.fa(eta[j],sigma)))
            if t:want=False;break
        assert yes==want,(R.p,n,G,vals,yes,want,B)
        successes+=yes;total+=1
    assert (shift_rank>0) if n in (4,6) else True
    return shift_rank,total,successes

def main():
    r=prime3()
    U=cycle([1,2,0]);I=eye(3)
    vals=list(product(range(3),repeat=3))
    x=test(r,3,[U,I],vals)
    assert x==(1,27,9)
    print("odd cycle (shift rank / parameters / feasible):",*x)
    rng=Random(845915)
    ys=[0]*3
    for t in range(12):
        G=[]
        for g in range(2):
            while True:
                X=tuple(rng.randrange(3) for _ in range(9))
                if factor(r,3,X)[0]:
                    G.append(X);break
        if t%3==0:G[0]=U
        if t%4==0:G[1]=I
        G+=G[::-1]
        p=[tuple(rng.randrange(3) for _ in range(5)) for _ in range(50)]
        p+=[(0,)*5]
        a=test(r,3,G,p)
        ys=[x+y for x,y in zip(ys,a)]
    print("paired-word panels Z/9 (summed shift ranks / parameters / feasible):",*ys)
    s=f4();I4=eye(4);I6=eye(6)
    A=cycle([i^1 for i in range(4)]);B=cycle([i^2 for i in range(4)])
    x=test(s,4,[A,I4,B,I4],list(product(range(4),repeat=5)))
    assert x==(2,1024,64)
    print("rank-two translations W2(F4):",*x)
    # A swaps two primary spaces whose common nilpotent shape is (2,1).
    # Use a nontrivial block intertwiner on the way out and identity back.
    J=(1,1,0,0,1,0,0,0,1)
    A=tuple(J[(i-3)*3+j] if i>=3 and j<3 else int(j==i+3)
            for i in range(6) for j in range(6))
    x=test(s,6,[A,I6],list(product(range(4),repeat=3)))
    assert x==(1,64,16)
    print("weighted Jordan (2,1) translation W2(F4):",*x)
    print("PASS odd, quartic and Jordan finite-difference witnesses")

def translation_quotient():
    R=f4();n=4
    W=tuple(i if i==j else 0 for i in range(4) for j in range(4))
    out=set()
    for a in range(4):
        P=cycle([i^a for i in range(4)])
        assert factor(R,n,P)[0]==1
        # In characteristic two both signs coincide for the shift; determinant
        # 1 above is the actual W2 determinant of the pure permutation.
        Y=matmul(n,P,W,R.fa,R.fm)
        C=matmul(n,W,P,R.fa,R.fm)
        assert Y==tuple(R.fa(x,R.fm(a,z)) for x,z in zip(C,P))
        out.add(a)
    assert len(out)==4
    assert all(R.fa(a,a)==0 for a in out)
    return len(out)

def congruence_characters(h,mixed):
    from functools import lru_cache
    from collections import defaultdict
    Q=1<<(h+1)
    def add(x,y):
        return (((x&3)+(y&3))&3)|((x^y)&~3) if mixed else x^y
    def mul(x,y):
        if not mixed:return ((x*y)&1)^((y&1)*(x&~1))^((x&1)*(y&~1))
        return (((x&3)*(y&3))&3)^((y&1)*(x&~3))^((x&1)*(y&~3))
    P=[[add(x,y) for y in range(Q)] for x in range(Q)]
    M=[[mul(x,y) for y in range(Q)] for x in range(Q)]
    N=[P[x].index(0) for x in range(Q)]
    def mm(X,Y):
        a,b,c,d=X;e,f,g,h=Y
        return (P[M[a][e]][M[b][g]],P[M[a][f]][M[b][h]],
                P[M[c][e]][M[d][g]],P[M[c][f]][M[d][h]])
    def deta(X):
        a,b,c,d=X;return P[M[a][d]][N[M[b][c]]]
    def fmul(X,Y):
        return tuple(x&1 for x in mm(X,Y))
    def red(X):
        return tuple(x&1 for x in X)
    I=eye(2);fibers=defaultdict(list)
    for X in product(range(Q),repeat=4):
        if deta(X)==1:fibers[red(X)].append(X)
    assert len(fibers)==6 and len({len(xs) for xs in fibers.values()})==1
    def aff(W,X):
        A=fmul(X,W);B=fmul(W,X)
        D=tuple(x^y for x,y in zip(A,B))
        return not any(D) or D==X
    def tr_coeff(W,Z,i):
        a,b,c,d=W
        return ((a*((Z[0]>>(i+1))&1))^(b*((Z[2]>>(i+1))&1))^
                (c*((Z[1]>>(i+1))&1))^(d*((Z[3]>>(i+1))&1)))
    @lru_cache(None)
    def derived(S):
        H=[x for y in S for x in fibers[y]]
        inv={X:(X[3],N[X[1]],N[X[2]],X[0]) for X in H}
        CG={I}
        CG.update(mm(mm(mm(x,y),inv[x]),inv[y]) for x in H for y in H)
        seed=[I];sg={I}
        for z in CG:
            if z in sg:continue
            seed.append(z)
            todo=list(sg)
            for y in todo:
                for g in seed:
                    v=mm(y,g)
                    if v not in sg:sg.add(v);todo.append(v)
        return tuple(x for x in sg if red(x)==I)
    W0=[tuple(w)+(0,) for w in product(range(2),repeat=3)]
    chars=trace_tests=0
    for Wi in product(W0,repeat=h):
        S=tuple(x for x in sorted(fibers) if all(aff(W,x) for W in Wi))
        Xs=derived(S)
        for x in Xs:
            Z=tuple(P[a][N[b]] for a,b in zip(x,I))
            for W in Wi:
                assert all(tr_coeff(W,Z,i)==0 for i in range(h))
                trace_tests+=h
        chars+=1
    return chars,derived.cache_info().currsize,trace_tests



def square_cases():
    R=f4();I=eye(4);J=cycle([1,0]);X=cycle([i^1 for i in range(4)]);Y=cycle([i^2 for i in range(4)])
    x=test(R,2,[J],list(product(range(4),repeat=2)),1)
    y=test(R,4,[X,Y],list(product(range(4),repeat=3)),2)
    assert x==(1,16,4) and y==(2,64,4)
    print("F4 exact square sign n2 / n4 (rank, levels, feasible):",x,y)
    S=prime3();I=eye(3);U=cycle([1,2,0]);C=cycle([0,2,1]);D=cycle([1,0,2])
    r=test(S,3,[U,I,C,D],list(product(range(3),repeat=5)),2)
    a=test(S,2,[(0,2,1,0),eye(2)],list(product(range(3),repeat=3)),2)
    b=test(S,3,[(2,0,0,0,1,0,0,0,1)],list(product(range(3),repeat=2)),1)
    assert r==(2,243,27) and a==(1,27,9) and b==(1,9,3)
    print("odd mixed reflection / nonidentity residue level / anti-Jordan:",r,a,b)
    print("PASS odd reflection and dyadic square criteria independently")

if __name__=="__main__":
    main()
    square_cases()
    print("noncyclic SL4(F4) translation quotient size:",translation_quotient())
    for h in (1,2):
        for mixed in (False,True):
            print("ideal dimension / mixed / characters / stabilizers / exact trace tests:",
                  h,int(mixed),*congruence_characters(h,mixed))
    print("PASS noncyclic shift quotient and finite stabilizer-extension controls")

