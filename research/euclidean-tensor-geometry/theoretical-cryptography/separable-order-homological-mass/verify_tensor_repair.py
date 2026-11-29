#!/usr/bin/env python3
"""Literal normalized Hochschild matrices and tensor-defect corrections."""
from itertools import product, permutations
from random import Random

I=(1,0,0,1)
Z=(0,0,0,0)
E11=(1,0,0,0)
E12=(0,1,0,0)
E21=(0,0,1,0)
STD=(E11,E12,E21,(0,0,0,1))


def mm(A,B):
    a,b,c,d=A; e,f,g,h=B
    return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h


def madd(A,B,scale=1):
    return tuple(a+scale*b for a,b in zip(A,B))


def mtimes(A,y):
    return tuple(y*a for a in A)


def mmod(A,m):
    return tuple(a%m for a in A)


def ei(n,i):
    return tuple(int(j==i) for j in range(n))


def basis_linear(coeff,values):
    R=Z
    for c,X in zip(coeff,values):
        if c:
            R=madd(R,X,c)
    return R


def C2():
    return [[ei(2,(i+j)%2) for j in range(2)] for i in range(2)]


def eichler(p,c):
    P=p**c
    # Basis 1,e,a,b with e^2=e, ea=a, be=b, ab=P e, ba=P(1-e).
    n=4
    zero=(0,)*n; basis=[ei(n,i) for i in range(n)]
    T=[[zero for _ in range(n)] for _ in range(n)]
    for i in range(n):
        T[0][i]=T[i][0]=basis[i]
    T[1][1]=basis[1]
    T[1][2]=basis[2]
    T[3][1]=basis[3]
    T[2][3]=(0,P,0,0)
    T[3][2]=(P,-P,0,0)
    return T


def s3():
    G=list(permutations(range(3))); n=len(G)
    assert G[0]==(0,1,2)
    T=[[ei(n,G.index(tuple(g[h[i]] for i in range(3)))) for h in G] for g in G]
    standard=[]; signs=[]
    for g in G:
        C=[tuple(int(g[j]==k)-int(g[2]==k) for k in range(2)) for j in range(2)]
        standard.append((C[0][0],C[1][0],C[0][1],C[1][1]))
        signs.append(sum(g[i]>g[j] for i in range(3) for j in range(i+1,3))%2)
    return T,G,standard,signs


def differential(table,tau,r):
    u=len(tau)-1
    inp=list(product(range(1,u+1),repeat=r))
    ids={t:i for i,t in enumerate(inp)}
    out=list(product(range(1,u+1),repeat=r+1))
    A=[[0]*(4*len(inp)) for _ in range(4*len(out))]
    for i,pat in enumerate(out):
        left,right=ids[pat[1:]],ids[pat[:-1]]
        for b,E in enumerate(STD):
            for c,v in enumerate(mm(tau[pat[0]],E)):
                A[4*i+c][4*left+b]+=v
            for c,v in enumerate(mm(E,tau[pat[-1]])):
                A[4*i+c][4*right+b]+=(-1)**(r+1)*v
        for j in range(r):
            for k,v in enumerate(table[pat[j]][pat[j+1]]):
                if k and v:
                    col=ids[pat[:j]+(k,)+pat[j+2:]]
                    for b in range(4):
                        A[4*i+b][4*col+b]+=(-1)**(j+1)*v
    return A


def val(x,p,cap):
    a=0
    if x==0:
        return cap
    while a<cap and x%p==0:
        x//=p
        a+=1
    return a


def smith(A,p,J):
    modulus=p**J
    m,n=len(A),len(A[0])
    A=[list(x%modulus for x in row) for row in A]
    ret=[]
    for k in range(min(m,n)):
        v,i,j=min((val(A[i][j],p,J),i,j)
                   for i in range(k,m) for j in range(k,n))
        if v==J:
            break
        ret.append(v)
        A[i],A[k]=A[k],A[i]
        if j!=k:
            for row in A:
                row[k],row[j]=row[j],row[k]
        q=p**v
        scale=pow(A[k][k]//q,-1,modulus)
        A[k]=[(x*scale)%modulus for x in A[k]]
        assert A[k][k]==q
        for i in range(k+1,m):
            assert A[i][k]%q==0
            if A[i][k]:
                w=A[i][k]//q
                A[i]=[(x-w*y)%modulus for x,y in zip(A[i],A[k])]
        for j in range(k+1,n):
            assert A[k][j]%q==0
            if A[k][j]:
                # Use the clearing column, which is zero in all remaining rows.
                A[k][j]=0
    return ret


def defects(table,rho,m):
    return [[mmod(madd(mm(X,Y),basis_linear(table[i][j],rho),-1),m)
             for j,Y in enumerate(rho)] for i,X in enumerate(rho)]


def depth(D,p,J):
    return min(val(v,p,J) for row in D for E in row for v in E)


def correction_trials(table,p,D,terms,approx,J):
    trials=rounds=nonzero=0
    for rho in approx:
        rho=list(rho)
        j=J
        for _ in range(8):
            M=p**j
            error=defects(table,rho,M)
            r=depth(error,p,j)
            if r==j:
                break
            assert r>2*D
            denom=p**D
            pred=[]
            for a in range(len(rho)):
                x=Z
                for i,k,c in terms:
                    coeff=c[0]*pow(c[1],-1,M)%M
                    x=madd(x,mm(rho[i],error[k][a]),coeff)
                x=mmod(x,M)
                assert all(t%denom==0 for t in x)
                pred.append(tuple(t//denom for t in x))
            # Directly verify the approximate-cobounding identity before taking
            # the next step, without dividing either side modulo M.
            for a in range(len(rho)):
                for b in range(len(rho)):
                    lhs=madd(madd(mm(rho[a],pred[b]),mm(pred[a],rho[b])),
                              basis_linear(table[a][b],pred),-1)
                    rhs=mtimes(error[a][b],denom)
                    for i,k,c in terms:
                        coeff=c[0]*pow(c[1],-1,M)%M
                        rhs=madd(rhs,mm(error[i][k],error[a][b]),coeff)
                        rhs=madd(rhs,mm(error[a][i],error[k][b]),coeff)
                    assert mmod(madd(mtimes(lhs,denom),rhs,-1),M)==Z
            assert pred[0]==Z
            assert all(val(t,p,j)>=r-D for x in pred for t in x)
            rho=[mmod(madd(x,y,-1),M//denom) for x,y in zip(rho,pred)]
            j-=D
            new=depth(defects(table,rho,p**j),p,j)
            assert new>=min(j,2*(r-D)) and (new>r or new==j)
            rounds+=1
            nonzero+=new<j
        assert depth(defects(table,rho,p**j),p,j)==j
        trials+=1
    return trials,rounds,nonzero


def main():
    rng=Random(2345771)
    cases=[]
    ctable=C2()
    cases.extend((ctable,2,1,[I,T],s1,s2) for T,s1,s2 in [
        (I,[],[1]*4),((-1,0,0,-1),[],[1]*4),((1,0,0,-1),[1,1],[1,1]),
        ((1,1,0,-1),[],[])])
    for p in (2,3):
        for c in (1,2,4):
            etable=eichler(p,c)
            for a in range(c+1):
                m=min(a,c-a)
                expect=[m] if m else []
                cases.append((etable,p,c,[I,E11,mtimes(E12,p**a),mtimes(E21,p**(c-a))],
                              expect,expect))
    stab,G,standard,signs=s3()
    cases.extend([(stab,2,1,standard,[],[]),(stab,2,1,[I]*6,[],[1]*4)])
    count1=count2=large=0
    for T,p,D,tau,s1,s2 in cases:
        assert depth(defects(T,tau,p**(D+4)),p,D+4)==D+4
        R=[smith(differential(T,tau,r),p,D+1) for r in (0,1,2)]
        assert len(R[0])+len(R[1])==4*(len(T)-1)
        assert len(R[1])+len(R[2])==4*(len(T)-1)**2
        assert list(filter(None,R[0]))==s1
        assert list(filter(None,R[1]))==s2
        count1+=sum(s1)
        count2+=sum(s2)
        large=max(large,sum(map(len,R)))
    print(f"Exact cochain Smith cases / summed HH1 / summed HH2 / largest rank sum: "
          f"{len(cases)} {count1} {count2} {large}")

    def noise(H):
        return tuple(H*rng.randrange(-10,11) for _ in range(4))

    def hoist(R,L,p):
        return [I]+[madd(T,noise(p**L)) for T in R[1:]]

    c2=[hoist([I,madd(I,noise(2**2))],3,2) for _ in range(35)]
    f1=correction_trials(ctable,2,1,[(0,0,(1,1)),(1,1,(1,1))],c2,25)
    c=2
    ec=[]
    for _ in range(35):
        a=rng.randrange(c+1); L=5
        R=[I,E11,mtimes(E12,2**a),mtimes(E21,2**(c-a)+2**(L-a)*rng.randrange(4))]
        ec.append(hoist(R,L,2))
    f2=correction_trials(eichler(2,c),2,c,[(1,1,(2**c,1)),(3,2,(1,1))],ec,25)
    inverse=lambda g:G.index(tuple(g.index(j) for j in range(3)))
    tens=[(i,inverse(g),(1,3)) for i,g in enumerate(G)]
    sr=[]
    for _ in range(35):
        A=madd(I,noise(2**2))
        sr.append(hoist([A if z else I for z in signs],3,2))
    f3=correction_trials(stab,2,1,tens,sr,25)
    print(f"Tensor repairs (cases / correction rounds / intermediate nonzero): {f1} {f2} {f3}")


if __name__=="__main__":
    main()
