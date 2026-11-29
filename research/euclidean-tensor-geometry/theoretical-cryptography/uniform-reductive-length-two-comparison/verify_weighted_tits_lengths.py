# Root/coroot arithmetic and exact weighted Tits reductions.
# Cartan convention A[i][j] = <alpha_j, alpha_i^vee>.
from collections import deque
from itertools import product
from random import Random

CARTANS={
 "A1":((2,),),
 "A3":((2,-1,0),(-1,2,-1),(0,-1,2)),
 "C2":((2,-2),(-1,2)),
 "G2":((2,-3),(-1,2)),
 "D4":((2,-1,0,0),(-1,2,-1,-1),(0,-1,2,0),(0,-1,0,2)),
 "F4":((2,-1,0,0),(-1,2,-1,0),(0,-2,2,-1),(0,0,-1,2)),
 "E6":((2,-1,0,0,0,0),(-1,2,-1,0,0,0),(0,-1,2,-1,0,-1),
       (0,0,-1,2,-1,0),(0,0,0,-1,2,0),(0,0,-1,0,0,2)),
}
expected={"A1":(2,2),"A3":(12,24),"C2":(8,8),"G2":(12,12),
          "D4":(24,192),"F4":(48,1152),"E6":(72,51840)}
rng=Random(331)
def adj(A):
    n=len(A)
    E=[tuple(int(i==j) for i in range(n)) for j in range(n)]
    def refl(x,i,dual=False):
        c=sum(x[j]*(A[j][i] if dual else A[i][j]) for j in range(n))
        z=list(x);z[i]-=c
        return tuple(z)
    roots={r:r for r in E}; todo=deque(roots)
    while todo:
        r=todo.popleft()
        for i in range(n):
            x,y=refl(r,i),refl(roots[r],i,True)
            if x in roots:assert roots[x]==y
            else:roots[x]=y;todo.append(x)
    RR=sorted(roots);Ridx={r:i for i,r in enumerate(RR)}
    Rpos=[all(x>=0 for x in r) for r in RR]
    assert all(p or all(x<=0 for x in r) for r,p in zip(RR,Rpos))
    SI=[Ridx[v] for v in E]
    gens=[tuple(Ridx[refl(r,i)] for r in RR) for i in range(n)]
    neg=[Ridx[tuple(-x for x in r)] for r in RR]
    Id=tuple(range(len(RR)))
    def mul(A,B):return tuple(A[j] for j in B)
    words={Id:()}; todo=deque(words)
    while todo:
        w=todo.popleft()
        for i,s in enumerate(gens):
            nxt=mul(w,s)
            if nxt not in words:
                words[nxt]=words[w]+(i,);todo.append(nxt)
    def length(w,m):
        return sum(m[w[i]] for i in range(len(RR)) if not Rpos[i] and Rpos[w[i]])
    checks=active=closures=0
    for xi in product((0,1),repeat=n):
        m=[sum(a*b for a,b in zip(xi,roots[r]))%2 for r in RR]
        stabilizer=[w for w in words if all(m[w[i]]==m[i] for i in SI)]
        assert all(m[w[i]]==m[i] for w in stabilizer for i in range(len(RR)))
        P={i for i in range(len(RR)) if Rpos[i] and m[i]==0}
        C=set(P)
        while True:
            D=C|{Ridx[x] for i in C for j in C
                 if (x:=tuple(a+b for a,b in zip(RR[i],RR[j]))) in Ridx}
            if D==C:break
            C=D
        assert all(Rpos[i] for i in C)
        if C!=P:
            for w in stabilizer:
                if {w[i] for i in P}==P:
                    assert {w[i] for i in C}==C;closures+=1
        if not any(m):continue
        sz=len(stabilizer)
        pairs=list(product(stabilizer,repeat=2)) if sz<=20 else [(rng.choice(stabilizer),rng.choice(stabilizer)) for _ in range(224)]
        for w,v in pairs:
            x=w;ar=0;ct=0
            for it in words[v]:
                step=x[SI[it]]
                if not Rpos[step]:
                    ar^=m[step];ct+=m[step]
                x=mul(x,gens[it])
            assert x==mul(w,v)
            L=length(w,m)+length(v,m)-length(x,m)
            assert L==2*ct and pow(1j,L)==(-1)**ar
            checks+=1;active+=bool(ar)
    return len(RR),len(words),checks,active,closures
for lab,A in CARTANS.items():
    r,w,c,a,o=adj(A)
    assert (r,w)==expected[lab] and c>0
    print("ambient",lab,"roots / Weyl / weighted pairs / detected signs / nonclosed checks:",r,w,c,a,o)
