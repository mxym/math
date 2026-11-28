#!/usr/bin/env python3
"""First-order lifts of seven-dimensional test triples, checked entrywise."""
from collections import Counter
from itertools import combinations
from random import Random

rng=Random(88833911)

def zero(n):
    return [[0]*n for _ in range(n)]

def mm(a,b,m):
    n=len(a)
    return [[sum(a[i][k]*b[k][j] for k in range(n))%m for j in range(n)] for i in range(n)]

def inv(a,p):
    n=len(a)
    aa=[list(row)+[int(i==j) for j in range(n)] for i,row in enumerate(a)]
    for j in range(n):
        i=next((k for k in range(j,n) if aa[k][j]%p),None)
        if i is None:
            return None
        aa[j],aa[i]=aa[i],aa[j]
        aa[j]=[q*pow(aa[j][j],-1,p)%p for q in aa[j]]
        for i in range(n):
            if i!=j:
                w=aa[i][j]
                aa[i]=[(q-w*h)%p for q,h in zip(aa[i],aa[j])]
    return [row[n:] for row in aa]

def conjugate(P,p):
    n=len(P[0])
    while True:
        u=[[rng.randrange(p) for _ in range(n)] for _ in range(n)]
        v=inv(u,p)
        if v is not None:
            return [mm(mm(u,a,p),v,p) for a in P]

def accum(row,k,z,p):
    z=(row.get(k,0)+z)%p
    if z:
        row[k]=z
    else:
        row.pop(k,None)

def solve(R,p):
    piv={}
    for a,b in R:
        while a:
            k=max(a)
            if k not in piv:
                y=pow(a[k],-1,p)
                piv[k]=({j:y*v%p for j,v in a.items()},y*b%p)
                break
            c,d=piv[k]
            x=a[k]
            for j,v in c.items():
                accum(a,j,-x*v,p)
            b=(b-x*d)%p
        else:
            assert b==0
    x={}
    for j,(a,b) in sorted(piv.items()):
        x[j]=(b-sum(v*x.get(k,0) for k,v in a.items() if k!=j))%p
    return x

def lift_exact(P,p,fixed=()):
    n=len(P[0]); fixed=set(fixed)
    nvar=n*n
    rows=[]
    detects=False
    for i,j in combinations(range(len(P)),2):
        A,B=P[i],P[j]
        for a in range(n):
            for b in range(n):
                d=sum(A[a][k]*B[k][b]-B[a][k]*A[k][b] for k in range(n))
                assert d%p==0
                detects|=bool(d//p%p)
                r={}
                for k in range(n):
                    if i not in fixed:
                        accum(r,i*nvar+a*n+k,B[k][b],p)
                        accum(r,i*nvar+k*n+b,-B[a][k],p)
                    if j not in fixed:
                        accum(r,j*nvar+k*n+b,A[a][k],p)
                        accum(r,j*nvar+a*n+k,-A[k][b],p)
                rows.append((r,(-d//p)%p))
    x=solve(rows,p)
    Q=[[[P[i][a][b]+p*x.get(i*nvar+a*n+b,0) for b in range(n)] for a in range(n)] for i in range(len(P))]
    for i,j in combinations(range(len(P)),2):
        assert mm(Q[i],Q[j],p*p)==mm(Q[j],Q[i],p*p)
    return detects

def det(x,y):
    return x[0]*y[1]-x[1]*y[0]

def ladder(U,W,p):
    q=len(U[0]); n=4+q
    ans=[]
    for u,w in zip(U,W):
        a=zero(n)
        for j in range(q):
            for k in range(2):
                a[2+j][k]=u[j][k]%p
                a[2+q+k][2+j]=w[k][j]%p
        for j in range(2):
            for k in range(2):
                a[2+q+j][k]=rng.randrange(p)
        ans.append(a)
    return ans

def wedge_tests(p):
    out=Counter()
    target=18
    while sum(out.values())<target*5:
        b,c,e,f,g,x,y=[[rng.randrange(p) for i in range(2)] for j in range(7)]
        if det(e,f)%p:
            label="independent"
        elif any(f):
            label="parallel-b" if det(f,b)%p else "parallel-zero"
        elif any(e):
            label="f-zero"
        else:
            label="both-zero"
        if out[label]>=target: continue
        if any(v%p for v in (det(b,c)+det(g,e),det(x,b)+det(g,f),
                det(e,[x[i]+y[i] for i in range(2)])+det(f,c),det(e,b)+det(f,y))):
            continue
        d=[rng.randrange(p) for _ in range(2)]
        a=[(x[i]+d[i])%p for i in range(2)]
        h=[(d[i]-y[i])%p for i in range(2)]
        u=[[[1,0],[0,1],[0,0]]]+[[[a[i],b[i]],[c[i],d[i]],[e[i],f[i]]] for i in range(2)]
        w=[[[1,0,0],[0,0,1]]]+[[[a[i],b[i],g[i]],[e[i],f[i],h[i]]] for i in range(2)]
        A=ladder(u,w,p)
        lift_exact(A,p,(0,))
        out[label]+=1
    return sum(out.values()),len(out)

def frame_tests(p):
    out=0
    while out<84:
        # Some nilpotent/idempotent graders are chosen deliberately; the rest are unrestricted.
        mode=out%4
        if mode==0:
            A,B=([rng.choices(range(p),k=2) for _ in range(2)] for _ in range(2))
            a,b,c,d=(rng.choices(range(p),k=2) for _ in range(4))
        elif mode==1:
            A,B=([[u,0],[0,v]] for u,v in [rng.choices(range(p),k=2) for _ in range(2)])
            a,b,c,d=([0,rng.randrange(p)] for _ in range(4))
        elif mode==2:
            A,B=([[u,v],[0,u]] for u,v in [rng.choices(range(p),k=2) for _ in range(2)])
            a,c=([0,rng.randrange(p)] for _ in range(2))
            b,d=([rng.randrange(p),0] for _ in range(2))
        else:
            A=[[0,1],[0,0]]
            u,v=rng.choices(range(p),k=2)
            B=[[u,v],[0,u]]
            a=b=c=d=[0,0]
        t,s=mm(A,B,p),mm(B,A,p)
        if any((t[i][j]-s[i][j]+b[i]*c[j]-d[i]*a[j])%p for i in range(2) for j in range(2)):
            continue
        u=[[[1,0],[0,1],[0,0]],A+[a],B+[c]]
        w=[[[1,0,0],[0,1,0]],[A[i]+[b[i]] for i in range(2)],[B[i]+[d[i]] for i in range(2)]]
        Q=ladder(u,w,p)
        lift_exact(Q,p,(0,))
        out+=1
    return out

def long421(p):
    out=Counter()
    target=16
    while sum(out.values())<5*target:
        b1,c1=rng.randrange(p),rng.randrange(p)
        labels=lambda u1: "both" if b1 and c1 else "b-u" if b1 and u1 else "b-zero" if b1 else "c" if c1 else "zero"
        a,u,v,w,X,Y,Z=[rng.choices(range(p),k=2) for _ in range(7)]
        b,c=[b1,0],[c1,0]
        label=labels(u[0])
        if out[label]>=target:continue
        if any(q%p for q in (det(u,a)+det(w,c),det(u,b),det(a,X)+det(b,Z),
            det(c,X),det(u,X),det(u,Y)+det(v,X)+det(w,Z))):
            continue
        A,B,C=zero(7),zero(7),zero(7)
        for j in (0,1,2,4):
            A[j+1][j]=1
        for i,M in enumerate((B,C)):
            M[5][4]=a[i]
            M[6][4]=c[i]
            M[5][6]=b[i]
            M[2][4]=u[i]
            M[3][4]=v[i]
            M[3][5]=u[i]
            M[3][6]=w[i]
            M[4][0]=X[i]
            M[5][0]=Y[i]
            M[6][0]=Z[i]
            M[5][1]=X[i]
        lift_exact((A,B,C),p,(0,))
        out[label]+=1
    return sum(out.values()),len(out)

def long31(p):
    target=21
    out=Counter()
    while sum(out.values())<target*3:
        n=3
        D,E=zero(n),zero(n)
        mode=rng.randrange(3)
        if out[mode]>=target:continue
        if mode==0:
            D[1][0]=D[2][1]=1
            E[1][0]=E[2][1]=rng.randrange(p)
            E[2][0]=rng.randrange(p)
        elif mode==1:
            for i in range(2):
                D[i][2]=rng.randrange(p)
                E[i][2]=rng.randrange(p)
        b,e,c,f=[rng.choices(range(p),k=3) for _ in range(4)]
        if any(sum(b[j]*E[j][i]-e[j]*D[j][i] for j in range(3))%p for i in range(3)):continue
        if any(sum(D[i][j]*f[j]-E[i][j]*c[j] for j in range(3))%p for i in range(3)):continue
        if sum(b[j]*f[j]-e[j]*c[j] for j in range(3))%p:continue
        A,B,C=zero(7),zero(7),zero(7)
        for j in range(3):A[j+1][j]=1
        for M,X,Y,Z in ((B,D,b,c),(C,E,e,f)):
            for j in range(3):
                M[3][4+j]=Y[j]
                M[4+j][0]=Z[j]
                for i in range(3):M[4+i][4+j]=X[i][j]
        lift_exact((A,B,C),p,(0,))
        out[mode]+=1
    return sum(out.values()),len(out)

def char_three():
    p=3
    bad=0
    for i in range(96):
        aa,bb,cc=zero(7),zero(7),zero(7)
        # Basis 1,x,x^2,y,xy,s, extra z or module vector.
        aa[1][0]=aa[2][1]=aa[4][3]=aa[5][4]=1
        bb[3][0]=bb[4][1]=bb[5][2]=1
        bb[5][3]=rng.randrange(p)
        if i%2:
            cc[6][0]=1
        else:
            u,v=0,1
            while True:
                u,v=rng.choices(range(p),k=6),rng.choices(range(p),k=6)
                if u[3]==0 and all(sum(aa[j][k]*v[k]-bb[j][k]*u[k] for k in range(6))%p==0 for j in range(6)):break
            for j in range(6):
                aa[j][6]=u[j]
                bb[j][6]=v[j]
        cc[5][6]=rng.randrange(p)
        Q=conjugate((aa,bb,cc),p)
        assert not any(any(row) for m in Q for row in mm(mm(m,m,p),m,p))
        bad+=lift_exact(Q,p)
    return 96,bad


def vadd(a,b,p):
    return [(x+y)%p for x,y in zip(a,b)]

def vm(c,a,p):
    return [c*x%p for x in a]

def image(v,s,t,p):
    return vadd(vm(v[0],s,p),vm(v[1],t,p),p)

def fixdot(a,v,p):
    pivot=next((i for i,x in enumerate(a) if x%p),None)
    if pivot is not None:
        v[pivot]=(v[pivot]-sum(x*y for x,y in zip(a,v))*pow(a[pivot],-1,p))%p
    return v

def vlist(p,m):
    return rng.choices(range(p),k=m)

def lift_frame_many(p,m,j):
    n=m-1
    q,r=[1]+vlist(p,n-1),[0,1]+vlist(p,n-2)
    if j==0:
        y,z=q,r
        fixed=[]
        for detval in (-1,1):
            s=[1,rng.randrange(p)]
            u=[rng.randrange(p),0]
            u[1]=(detval+s[1]*u[0])%p
            fixed.append((s,u))
        (s,u),(t,v)=fixed
        x=image([det(t,u),det(s,v)],q,r,p)
        s,t,u,v=(image(a,q,r,p) for a in (s,t,u,v))
    elif j==1:
        x,y=q,r
        sg=[1,rng.randrange(p)]
        vg=[rng.randrange(p),0]
        vg[1]=(-1+sg[1]*vg[0])%p
        s,v=image(sg,q,r,p),image(vg,q,r,p)
        c,d=vlist(p,2)
        z,u,t=vm(c*d,y,p),vm(c,s,p),vm(d,v,p)
    else:
        x,y,z=(vm(rng.randrange(p),q,p) for _ in range(3))
        s,t,u,v=(vm(rng.randrange(p),r,p) for _ in range(4))
    d=vlist(p,n)
    aa=[[[((x[i]+d[i])%p),y[i]],[z[i],d[i]],[u[i],v[i]]] for i in range(n)]
    bb=[[[((x[i]+d[i])%p),y[i],s[i]],[z[i],d[i],t[i]]] for i in range(n)]
    Q=ladder([[[1,0],[0,1],[0,0]]]+aa,[[[1,0,0],[0,1,0]]]+bb,p)
    lift_exact(Q,p,(0,))

def lift_wedge_many(p,m,j):
    n=m-1
    q,r=[1]+vlist(p,n-1),[0,1]+vlist(p,n-2)
    if j==0:
        eg,fg=[1,0],[0,1]
        bg,xg=vlist(p,2),vlist(p,2)
        yg=[bg[1],rng.randrange(p)]
        cg=[(xg[1]+yg[1])%p,rng.randrange(p)]
        gg=[-det(xg,bg),det(bg,cg)]
        b,c,e,f,g,x,y=(image(v,q,r,p) for v in (bg,cg,eg,fg,gg,xg,yg))
    elif j in (1,2):
        f=[1]+[0]*(n-1)
        l=rng.randrange(p)
        e=vm(l,f,p)
        b=vlist(p,n) if j==1 else [rng.randrange(p)]+[0]*(n-1)
        x=[rng.randrange(p)]+(vm(rng.randrange(p),b[1:],p) if j==1 else vlist(p,n-1))
        y=[rng.randrange(p)]+vm(-l,b[1:],p)
        g=[rng.randrange(p)]+vadd(vm(x[0],b[1:],p),vm(-b[0],x[1:],p),p)
        c=[(l*l*b[0]-l*x[0])%p]+vm(-l,vadd(x[1:],y[1:],p),p)
    else:
        e,f=q,[0]*n
        mu,nu,v,w=vlist(p,4)
        b,x=vm(mu,e,p),vm(v,e,p) if mu else r
        y=vadd(vm(nu,e,p),vm(-1,x,p),p)
        c=vlist(p,n)
        g=vadd(vm(mu,c,p),vm(w,e,p),p)
    d=vlist(p,n)
    a,h=vadd(x,d,p),vadd(d,vm(-1,y,p),p)
    Q=ladder(
        [[[1,0],[0,1],[0,0]]]+[[[a[i],b[i]],[c[i],d[i]],[e[i],f[i]]] for i in range(n)],
        [[[1,0,0],[0,0,1]]]+[[[a[i],b[i],g[i]],[e[i],f[i],h[i]]] for i in range(n)],p)
    lift_exact(Q,p,(0,))

def lift421_many(p,m,j):
    n=m-1
    one=[1]+[0]*(n-1)
    q,r=[1]+vlist(p,n-1),[0,1]+vlist(p,n-2)
    a,u,v,w,X,Y,Z=[vlist(p,n) for _ in range(7)]
    b,c=one,[0]*n
    if j==0:
        c=one
        u=u[:1]+[0]*(n-1)
        X=X[:1]+[0]*(n-1)
        w=w[:1]+vm(u[0],a[1:],p)
        Z=Z[:1]+vm(X[0],a[1:],p)
        for i in range(1,n):
            Y[i]=(a[i]*Z[0]+X[0]*w[0]*(-a[i]))%p
            v[i]=0
        if u[0] or X[0]:
            for i in range(1,n):
                V=fixdot([u[0],-X[0]],[(Y[i]-a[i]*Z[0])%p,(v[i]-a[i]*w[0])%p],p)
                Y[i]=(V[0]+a[i]*Z[0])%p
                v[i]=(V[1]+a[i]*w[0])%p
    elif j in (1,2):
        u=[0]*n
        X[1:]=[1]+vlist(p,n-2)
        l,nu=vlist(p,2)
        a[1:]=vm(l,X[1:],p)
        mu=(l*X[0]-a[0])%p
        Z[1:]=vm(mu,X[1:],p)
        if j==1:
            Z[0]=(mu*X[0]+1)%p
            w[1:]=vm(v[0]+w[0]*mu-nu*X[0],X[1:],p)
        else:
            Z[0]=mu*X[0]%p
            v[0]=(nu*X[0]-w[0]*mu)%p
        v[1:]=vadd(vm(nu,X[1:],p),vm(-mu,w[1:],p),p)
    elif j==3:
        u=[0]*n
        X=one
        Z[1:]=a[1:]
        w[1:]=vm(rng.randrange(p),a[1:],p)
        v[1:]=vadd(vm(w[0],a[1:],p),vm(-Z[0],w[1:],p),p)
    else:
        b,c=[0]*n,[0]*n
        a,u,X=vm(rng.randrange(p),q,p),q,vm(rng.randrange(p),q,p)
        w,Z=q,r
        Y=vadd(vm(X[0],v,p),vm(-1,r,p),p)
    A=zero(7)
    for i in (0,1,2,4):A[i+1][i]=1
    Q=[A]
    for i in range(n):
        M=zero(7);Q.append(M)
        M[5][4],M[6][4],M[5][6]=a[i],c[i],b[i]
        M[2][4],M[3][4],M[3][5],M[3][6]=u[i],v[i],u[i],w[i]
        M[4][0],M[5][0],M[6][0],M[5][1]=X[i],Y[i],Z[i],X[i]
    lift_exact(Q,p,(0,))

def lift4111_many(p,m,j):
    n=m-1
    D=[zero(3) for _ in range(n)]
    b,c=[vlist(p,3) for _ in range(n)],[vlist(p,3) for _ in range(n)]
    if j==0:
        D[0][1][0]=D[0][2][1]=D[1][2][0]=1
        b[1][1:]=[b[0][2],0]
        c[1][:2]=[0,c[0][0]]
        uv=fixdot([c[0][0],b[0][2]],[(b[0][1]-b[1][0])%p,(c[1][2]-c[0][1])%p],p)
        b[1][0]=(b[0][1]-uv[0])%p
        c[1][2]=(c[0][1]+uv[1])%p
        for i in range(2,n):
            beta,gamma=fixdot([-c[0][0],b[0][2]],[b[i][0],c[i][2]],p)
            b[i]=[beta,0,0];c[i]=[0,0,gamma]
    else:
        D[0][0][1]=D[1][0][2]=1
        for i in range(n):b[i][0]=0
        c[1][1]=c[0][2]
        for i in range(2,n):
            c[i][1:]=[0,0]
            while any(sum(x*y for x,y in zip(b[i][1:],c[j][1:]))%p for j in (0,1)):
                b[i][1:]=vlist(p,2)
        v=fixdot([c[1][1],c[1][2],-c[0][1],-c[0][2]],b[0][1:]+b[1][1:],p)
        b[0][1:],b[1][1:]=v[:2],v[2:]
    A=zero(7)
    for i in range(3):A[i+1][i]=1
    Q=[A]
    for i in range(n):
        M=zero(7);Q.append(M)
        for k in range(3):
            M[3][4+k],M[4+k][0]=b[i][k],c[i][k]
            for h in range(3):M[4+h][4+k]=D[i][h][k]
    lift_exact(Q,p,(0,))

def many_families():
    tests=[(lift_frame_many,3),(lift_wedge_many,4),(lift421_many,5),(lift4111_many,2)]
    counts=[]
    for fun,branches in tests:
        tally=0
        for p in (2,3,5):
            for m in (4,5,6):
                for j in range(branches):
                    for _ in range(7):
                        fun(p,m,j);tally+=1
        counts.append(tally)
    return counts


def cube(x,p):
    return mm(mm(x,x,p),x,p)

def zeros(a):
    return not any(map(any,a))

def small_field_exact():
    mod=64
    counts=[0,0]
    for m in (4,5,6):
        for mode in (0,1):
            for _ in range(9):
                U=[[[1,0],[0,1],[0,0]],[[0,0],[0,1],[0,0]]]
                W=[[[mode,1,0],[0,0,0]],[[0,1,0],[0,0,1]]]
                for i in range(m-2):
                    p,r,s,x,h=vlist(mod,5)
                    if mode:r=0
                    h=(h-h%2+(p+s)%2)%mod
                    U.append([[p,r],[0,s],[0,0]])
                    W.append([[mode*p,s,x],[0,0,h]])
                Q=ladder(U,W,mod)
                for i,j in combinations(range(m),2): assert mm(Q[i],Q[j],mod)==mm(Q[j],Q[i],mod)
                # The input span includes two full ranks, but never both in one combination.
                for bits in range(1<<m):
                    U0=[[sum(U[i][a][b] for i in range(m) if bits>>i&1)%2 for b in range(2)] for a in range(3)]
                    W0=[[sum(W[i][a][b] for i in range(m) if bits>>i&1)%2 for b in range(3)] for a in range(2)]
                    dU=any(det([U0[i][0],U0[i][1]],[U0[j][0],U0[j][1]])%2 for i,j in combinations(range(3),2))
                    dW=any(det([W0[0][i],W0[1][i]],[W0[0][j],W0[1][j]])%2 for i,j in combinations(range(3),2))
                    assert not (dU and dW)
                counts[0]+=1
                X,Y,Z=zero(7),zero(7),zero(7)
                a,b,c,d=vlist(mod,4)
                X[1][0]=X[2][1]=X[4][3]=X[5][4]=1
                Y[3][0]=Y[4][1]=Y[5][2]=Y[2][3]=Y[4][3]=Y[5][4]=1
                Y[5][3]=a
                if mode:
                    Z[6][0]=1
                else:
                    X[1][6],X[2][6],X[4][6],X[5][6]=b,c,d,a
                    Y[2][6],Y[3][6],Y[4][6],Y[5][6]=0,b,(c+d)%mod,d
                Z[5][6]=rng.randrange(mod)
                R=[X,Y,Z]
                for i,j in combinations(range(3),2):assert mm(R[i],R[j],mod)==mm(R[j],R[i],mod)
                for bits in range(8):
                    T=[[sum(R[i][a][b] for i in range(3) if bits>>i&1)%2 for b in range(7)] for a in range(7)]
                    assert zeros(cube(T,2))
                assert not zeros(mm(mm(X,X,2),Y,2))
                counts[1]+=1
    return counts

if __name__=="__main__":
    for p in (2,3):
        print("residue prime / wedge / frame / long (4,2,1) / long (4,1,1,1):",p,wedge_tests(p),frame_tests(p),long421(p),long31(p),flush=True)
    print("cubic characteristic-three exceptional triples / nonzero naive defects:",*char_three())
    print("higher-arity frame / wedge / long (4,2,1) / long (4,1,1,1):",*many_families())
    print("binary no-common-rank and cubic fixtures / exact modulus 64:",*small_field_exact())
    print("PASS direct seven-dimensional lift replay")
