# Exact nonnegative schedule realization of signed path-polynomial perturbations.
from collections import defaultdict
from fractions import Fraction as F
import random

def selected(J,A):
    n=1
    E=[]
    for w,x in J.items():
        i=0
        for a in w:
            E.append((i,n,a,F(1)))
            i=n
            n+=1
        E.append((i,-1,"",x))
    return E,n+1

def matrices(edges,n,A):
    rows={a:[[F(0) for _ in range(n)] for _ in range(n)] for a in A+""}
    E=[[F(0) for _ in range(n)] for _ in range(n)]
    for i,j,a,f in edges:
        (rows[a] if a else E)[i][j]+=f
    C=[[F(i==j) for j in range(n)] for i in range(n)]
    for i in range(n-2,-1,-1):
        for j in range(i+1,n):
            if E[i][j]:
                for k in range(n):
                    C[i][k]+=E[i][j]*C[j][k]
    out={}
    for a,V in rows.items():
        B=[{} for _ in range(n)]
        for i in range(n):
            for j in range(n):
                if V[i][j]:
                    for k,x in enumerate(C[j]):
                        if x:
                            B[i][k]=B[i].get(k,F(0))+V[i][j]*x
        out[a]=B
    return C[0],out,n-1

def audit(H,A,dep):
    J=defaultdict(F)
    X,Y=A[:2]
    for w,x in H.items():
        J[X+Y+w]+=x
        J[X+Y+X+w]-=x
    J={k:x for k,x in J.items() if x}
    assert sum(J.values())==0
    m=max(map(len,H),default=0)+3
    E,n=selected(J,A)
    alpha,M,last=matrices(E,n,A)
    a0=max(F(1),sum(abs(x) for x in alpha))
    s=max([F(1)]+[sum(abs(x) for x in row.values()) for V in M.values() for row in V])
    eps=1/(2*a0*s**m)
    init={(i,1 if x>0 else -1):abs(x)/a0 for i,x in enumerate(alpha) if x}
    init[(-1,0)]=1-sum(init.values())
    assert all(x>=0 for x in init.values())
    D={"":init}
    transitions=0
    def dist(w):
        nonlocal transitions
        if w not in D:
            old=dist(w[:-1])
            V=M[w[-1]]
            Y=defaultdict(F)
            for (i,sign),mass in old.items():
                if i==-1:
                    Y[i,sign]+=mass
                    continue
                used=0
                for j,x in V[i].items():
                    if x:
                        a=abs(x)/s
                        Y[j,sign if x>0 else -sign]+=mass*a
                        used+=a
                assert 0<=used<=1
                Y[-1,0]+=mass*(1-used)
            assert sum(Y.values())==1 and all(x>=0 for x in Y.values())
            D[w]={k:x for k,x in Y.items() if x}
            transitions+=1
        return D[w]
    old=defaultdict(int)
    seen=defaultdict(int)
    new=defaultdict(F)
    masks=[(j,"".join(a for i,a in enumerate(A) if (j>>i)&1))
           for j in range(1<<len(A))]
    sizes=dict((w,len(w)) for j,w in masks)
    slots=1<<(len(A)*m)
    mask=(1<<len(A))-1
    p=0
    for state in range(slots):
        code=state
        w=""
        valid=True
        closed=False
        count=0
        for block in range(m):
            u=masks[code&mask][1]
            code>>=len(A)
            if sizes[u]==0:
                closed=True
            elif closed or sizes[u]>1:
                valid=False
            else:
                count+=1
            w+=u
        old[w]+=1
        if valid:
            assert count==len(w)
            seen[w]+=1
            prob=dist(w)
            f=F(0)
            for (i,sign),mass in prob.items():
                weight=1+eps*a0*s**count*(sign if i==last else 0)
                assert F(1,2)<=weight<=F(3,2)
                f+=mass*weight
            assert f-1==eps*J.get(w,0)
            new[w]+=f
            p+=1
        else:
            new[w]+=1
    assert p==sum(len(A)**i for i in range(m+1))
    assert max(seen.values())==1
    assert sum(new.values())==slots
    assert all(new[w]-old[w]==eps*J.get(w,0) for w in old)
    assert set(J)<=set(seen) and all(new[w]>0 for w in new)
    def tr(w):
        return tuple(w.count(a) for a in A),tuple("".join(a for a in w if a in e) for e in dep)
    S=defaultdict(int)
    T=defaultdict(F)
    K=defaultdict(F)
    for w,v in old.items():
        S[tr(w)]+=v
        T[tr(w)]+=new[w]
    for w,v in H.items():
        K[tr(w)]+=v
    assert (S==T)==(not any(K.values()))
    return slots,p,transitions,not any(K.values())

R=random.Random(40805335)
P=[0,0,0,0]
n=0
fixed=[({"ab":F(1),"ba":F(-1)},"ab",()),
       ({"ab":F(1),"ba":F(-1)},"ab",("ab",)),
       ({"a":F(1),"b":F(-1),"":F(2,3)},"abc",("ac",)),
       ({"":F(0)},"ab",())]
for k in range(12):
    A="ab"
    H=defaultdict(F)
    for _ in range(4):
        w="".join(R.choice(A) for _ in range(R.randint(0,2)))
        H[w]+=F(R.randint(-4,4),R.randint(1,6))
    fixed.append((H,A,("ab",) if k%2 else ()))
for H,A,dep in fixed:
    for j,v in enumerate(audit(H,A,dep)):
        P[j]+=v
    n+=1
print("signed path panels / bit schedules / canonical words / stochastic steps / trace zero:",n,*P)
print("PASS nonnegative signed perturbation and trace quotient controls")
