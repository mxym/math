"""Exact low-payload scalar with dense rank-one label seams and ordered control flags."""
from fractions import Fraction

PI=((0,1),(1,1),(2,1),(3,1))
def perms(V,P):
    W=[0]*4
    for i,(j,s) in enumerate(P):W[j]+=s*V[i]
    return W
def doub(V,A,B):
    W=[0]*16
    for i,(x,s) in enumerate(A):
        for j,(y,t) in enumerate(B):W[4*x+y]+=s*t*V[4*i+j]
    return W
def add_into(A,B,s):
    for i,v in enumerate(B):A[i]+=s*v

def transfer(tables, left_endpoints, right_endpoints, u, q, r, matrix=False):
    # Sum unsigned-norm label values with signed unary and nearest-neighbor
    # phase factors. Both chronological payload words are kept in order.
    a,b=left_endpoints
    c,d=right_endpoints
    k=len(tables);q0,q1=q;r0,r1=r
    lin,edge=q0^r0,q1^r1
    v=[u[:],u[:]];m=len(u)
    for i,T in enumerate(tables):
        w=[[0]*m for _ in range(2)]
        for s in range(2):
            for t in range(1 if i+1==k else 2):
                sg=(-1)**((s*(lin>>i&1))^(s*t*(edge>>i&1)))
                U=T[2*s+t] if a<=i<b else PI
                if matrix:
                    V=T[2*s+t] if c<=i<d else PI
                    z=doub(v[s],U,V)
                else:z=perms(v[s],U)
                add_into(w[t],z,sg)
        v=w
    return v[0]

def simulator(tables,stops,phases,proj,initial):
    k=len(tables);m=len(stops)-1
    inj=[initial];shift=[0];calls=[0,0]
    for j in range(1,m+1):
        z=max(shift)+k;acc=[0]*4
        for i in range(j):
            v=transfer(tables,(stops[i],stops[j]),(-1,-1),
                       inj[i],phases[i],phases[j]);calls[0]+=1
            h=z-shift[i]-k
            for a,t in enumerate(v):acc[a]+=t<<h
        # -2 times projection onto (|a>+|b>)/sqrt(2).
        a,b=proj[j-1]
        u=[0]*4;u[a]=u[b]=-(acc[a]+acc[b])
        inj.append(u);shift.append(z)
    z=2*max(shift)+k;out=0
    for j in range(m+1):
        for i in range(j+1):
            X=[u*v for u in inj[i] for v in inj[j]]
            W=transfer(tables,(stops[i],k),(stops[j],k),
                       X,phases[i],phases[j],True);calls[1]+=1
            g=sum((-1)**(a&1)*W[a*5] for a in range(4))
            out+=(g*(1 if i==j else 2))<<(z-shift[i]-shift[j]-k)
    return Fraction(out,1<<z),calls

def phase(x,p):
    return (-1)**(((x&p[0]).bit_count()+((x&(x>>1))&p[1]).bit_count())&1)
def full(tables,stops,phases,proj,initial):
    k=len(tables);N=1<<k;q=0
    V=[[phase(x,phases[0])*v for v in initial] for x in range(N)]
    for i,T in enumerate(tables):
        for x in range(N):
            u=(x>>i)&1;v=(x>>(i+1))&1;V[x]=perms(V[x],T[2*u+v])
        if i+1 not in stops:continue
        j=stops.index(i+1)
        a,b=proj[j-1]
        s=sum(phase(x,phases[j])*(V[x][a]+V[x][b]) for x in range(N))
        for x in range(N):
            v=[t<<k for t in V[x]]
            v[a]-=phase(x,phases[j])*s;v[b]-=phase(x,phases[j])*s
            V[x]=v
        q+=k
    norm=sum(t*t for v in V for t in v)
    assert norm==1<<(k+2*q)
    return Fraction(sum((-1)**(i&1)*v[i]*v[i] for v in V for i in range(4)),norm)

def controls():
    from random import Random
    r=Random(2026120110)
    for k in (3,5,7):
        for j in range(16):
            T=[]
            for _ in range(k):
                P=[]
                for _ in range(4):
                    q=list(range(4));r.shuffle(q)
                    P.append(tuple((t,r.choice([-1,1])) for t in q))
                T.append(P)
            stops=[0]+sorted(r.sample(list(range(1,k+1)),3))
            ph=[(r.randrange(1<<k),r.randrange(1<<(k-1))) for _ in stops]
            P=[tuple(r.sample(range(4),2)) for _ in stops[1:]]
            initial=[int(i==j%4) for i in range(4)]
            out,_=simulator(T,stops,ph,P,initial)
            assert out==full(T,stops,ph,P,initial)
    print("48 exact small full-sector comparisons",flush=True)


def planted(k,gap):
    table=[PI,PI,tuple((i^2,1) for i in range(4)),PI]
    T=[table[:] for _ in range(k)]
    S=[0]+list(range(gap,k+1,gap))
    ph=[(0,0)]+[(0,1<<(3*j)) for j in range(len(S)-1)]
    P=[(0,1)]*(len(S)-1)
    assert all(a[1]<(1<<(k-1)) for a in ph)
    return (T,S,ph,P,[1,0,0,0])

def frozen_tables(n):
    from random import Random
    from itertools import combinations
    r=Random(2026113000+n)
    for _ in range(200000):
        M=[];seen=set()
        for _ in range(3):
            p=list(range(n));r.shuffle(p);B=[tuple(p[i:i+3]) for i in range(0,n,3)]
            t={tuple(sorted(a)) for g in B for a in combinations(g,2)}
            if seen&t:break
            seen|=t;M.append(B)
        if len(M)==3:return M
    raise ValueError("fixture")
def rank(A):
    A=[list(map(Fraction,x)) for x in A];r=0
    for j in range(len(A[0])):
        q=next((i for i in range(r,len(A)) if A[i][j]),None)
        if q is None:continue
        A[r],A[q]=A[q],A[r]
        for i in range(r+1,len(A)):
            a=A[i][j]/A[r][j]
            for v in range(j,len(A[i])):A[i][v]-=a*A[r][v]
        r+=1
    return r
def frozen_screen():
    from itertools import combinations
    from math import prod
    for n in (15,18):
        # Use the uniformly X-reflected chart of one real complete bank.
        T=frozen_tables(n)
        ranks=[]
        for B in T:
            for u in combinations(range(n),2):
                p=set(u);g=next(t for t in B if not (p&set(t)))
                v=[]
                for t in B:
                    if t==g:continue
                    k=len(p&set(t));d=1<<(3-k)
                    v.append(d-int(k==1))
                ranks.append(prod(v))
        assert min(ranks)==(576 if n==15 else 4608)
        print("frozen",n,"raw complete reflected-bank off-sector rank minimum",min(ranks),flush=True)
    for p in range(3):
        # Direct literal three-wire Walsh matrix with the same payload label
        # fixed on both sides. Use integer sums, not the projector formula.
        D=1<<(3-p)
        A=[[sum((-1)**((int(z==7)+((a^b)&z).bit_count())&1) for z in range(8))
            for a in range(D)] for b in range(D)]
        assert rank(A)==D-int(p==1)

def verify():
    assert __debug__
    controls()
    run=planted(96,4);T,S,ph,P,v=run
    b,work=simulator(*run)
    zero,_=simulator(T,[0],[ph[0]],[],v)
    assert zero==1 and work==[300,325]
    assert b==Fraction(2718575411811398133353949600718975497724467,
                       5575186299632655785383929568162090376495104)
    assert len(set(j for m,z in ph for j in range(95) if z>>j&1))==24
    print("actual 98-wire, 24-seam bias",b,"vs",zero,"transfer calls",work,flush=True)
    frozen_screen()
if __name__=="__main__":verify()
