#!/usr/bin/env python3
"""Exact finite checks for modular welded caps and regular single-return transfer."""
from fractions import Fraction as Q

if not __debug__:
    raise RuntimeError("run without -O")

ONE=(1,0,0,1)

def mm(x,y,mod):
    a,b,c,d=x
    e,f,g,h=y
    return ((a*e+b*g)%mod,(a*f+b*h)%mod,
            (c*e+d*g)%mod,(c*f+d*h)%mod)

def inv(x,mod):
    a,b,c,d=x
    assert (a*d-b*c)%mod==1
    return (d,-b%mod,-c%mod,a)

def colors(h,mod):
    gs=[]; U=(1,2,0,1); V=(1,0,2,1)
    B=ONE
    for i in range(1<<(h+1)):
        gs.append(mm(mm(B,V,mod),inv(B,mod),mod))
        B=mm(B,U,mod)
    assert all(gs[i]!=gs[i+1] for i in range(0,len(gs),2))
    return gs,[inv(a,mod) for a in gs]

def unpack(i,m):
    M=1<<(m-1); mask=M-1
    a=2*(i>>(2*(m-1)))+1
    b=2*((i>>(m-1))&mask)
    c=2*(i&mask)
    d=pow(a,-1,2*M)*(1+b*c)%(2*M)
    return a,b,c,d

def pack(x,m):
    a,b,c,d=x
    assert a%2==d%2==1 and b%2==c%2==0
    out=((a//2)<<(2*(m-1)))|((b//2)<<(m-1))|(c//2)
    assert unpack(out,m)==x
    return out

def local_check(g):
    # A short loop is contained in an induced bottom forest. Left multiplication
    # on its blocks moves a chosen initial leaf to the identity block.
    m,h=4*g+2,(g+1)//2
    mod=1<<m
    table=colors(h,mod)
    count=0
    def nbr(v):
        side,x,k,j=v
        if k:
            yield (side,x,k-1,j>>1)
        if k<h:
            yield (side,x,k+1,j<<1)
            yield (side,x,k+1,j<<1|1)
        else:
            for b in (0,1):
                yield (1-side,mm(x,table[side][2*j+b],mod),k,j)
    for j in range(1<<h):
        origin=(0,ONE,h,j)
        stack=[(origin,None,0)]
        while stack:
            x,p,d=stack.pop()
            assert d==0 or x!=origin
            count+=1
            if d==g: continue
            for y in nbr(x):
                if y!=p: stack.append((y,x,d+1))
    return count

def phys_cap(m,h):
    mod=1<<m
    r=3*(m-1)+h
    size=(1<<(r+1))-1
    G=[set() for i in range(2*size)]
    def add(a,b):
        assert a!=b and b not in G[a]
        G[a].add(b); G[b].add(a)
    for s in (0,size):
        for a in range((1<<r)-1):
            add(s+a,s+2*a+1); add(s+a,s+2*a+2)
    table=colors(h,mod)[0]
    mask=(1<<h)-1
    for a in range(1<<r):
        x,j=unpack(a>>h,m),a&mask
        for b in (0,1):
            y=mm(x,table[2*j+b],mod)
            w=(pack(y,m)<<h)|j
            add((1<<r)-1+a,size+(1<<r)-1+w)
    assert all(len(row)==3-int(v in (0,size)) for v,row in enumerate(G))
    q=[0]; ds={0:0}
    for i in q:
        for j in G[i]:
            if j not in ds:
                ds[j]=ds[i]+1; q.append(j)
            assert (ds[i]^ds[j])&1
    assert len(q)==len(G) and ds[size]==2*r+1
    return G,size,r

def quotient(r):
    n=2*r+2
    F=[{} for i in range(n)]
    for i in range(n-1):
        if i<r: l,u=2,1
        elif i==r: l,u=2,2
        else: l,u=1,2
        F[i][i+1]=l; F[i+1][i]=u
    return F

def root_walk(G,src,ts,L):
    if G and isinstance(G[0],set):
        G=[{v:1 for v in row} for row in G]
    x=[int(i==src) for i in range(len(G))]
    out=[]
    for k in range(L+1):
        out.append(tuple(x[v] for v in ts))
        if k<L: x=[sum(c*x[v] for v,c in row.items()) for row in G]
    return out

def continuant(x,w2):
    q,p=Q(1),Q(x)
    dq,dp=Q(0),Q(1)
    for w in w2:
        q,p=p,x*p-w*q
        dq,dp=dp,q+x*dp-w*dq
    return p,dp

def ends(x,r):
    w2=[2]*r+[4]+[2]*r
    D,dp=continuant(x,w2)
    C,cp=continuant(x,w2[1:])
    u=Q(2**(r+1),1)
    return C/D,u/D,(cp*D-C*dp)/D**2,-u*dp/D**2

def central(r):
    w2=[2]*r+[4]+[2]*r
    # Squared entries of the inverse alternating-parity bidiagonal block.
    for j in range(r+1):
        z=Q(1,w2[2*j])
        assert z<=1
        for i in range(j+1,r+1):
            z*=Q(w2[2*i-1],w2[2*i])
            assert z<=1
    d,o,dp,op=ends(Q(0),r)
    assert not d and abs(o)==(1 if r%2 else Q(1,2)) and op==0
    eta=Q(1,4*(r+1))
    grid=[j*eta/8 for j in range(-8,9)]
    vals=[ends(l,r) for l in grid]
    for D,O,U,V in vals:
        assert O*o>0 and abs(O)>=abs(o)
    for a in (-eta,-eta/2,Q(0),eta/2,eta):
        arr=[l-3*d-a*o for l,(d,o,_,_) in zip(grid,vals)]
        assert arr[0]<=0<=arr[-1] and all(x<y for x,y in zip(arr,arr[1:]))
        assert all(1-3*dp-a*op>=1 for _,_,dp,op in vals)
    return len(vals)

def base(n,es):
    G=[set() for i in range(n)]
    for a,b in es:
        G[a].add(b); G[b].add(a)
    assert all(len(row)==3 for row in G)
    return G

def substitute(A,C,s):
    H=[set() for row in A]
    for i,row in enumerate(A):
        for j in row:
            if i>=j: continue
            off=len(H)
            H.extend([{off+w for w in rr} for rr in C])
            for u,v in ((i,off),(j,off+s)):
                H[u].add(v); H[v].add(u)
    assert all(len(row)==3 for row in H)
    return H

def transfer(A,C,s,r,L):
    B=quotient(r)
    actual=root_walk(C,0,[0,s],L)
    assert actual==root_walk(C,s,[s,0],L)==root_walk(B,0,[0,len(B)-1],L)
    H=substitute(A,C,s)
    got=[y[0] for y in root_walk(H,0,[0],L)]
    old=[y[0] for y in root_walk(A,0,[0],L)]
    # Exact time-domain Schur recurrence, with coefficient rows in powers of A.
    P=[[1]+[0]*L,[0]*(L+1)]
    for k in range(2,L+1):
        nxt=[0]*(L+1)
        for j,(d,o) in enumerate(actual[:k-1]):
            for i,v in enumerate(P[k-2-j]):
                if v:
                    assert i<L
                    nxt[i]+=3*d*v
                    nxt[i+1]+=o*v
        P.append(nxt)
    assert got==[sum(a*b for a,b in zip(row,old)) for row in P]
    assert all(x==0 for x in got[1::2])
    return len(H),len(got)

def quotient_solve(B,b):
    n=len(B)
    def trial(a):
        y=[Q(a), Q(b[0],B[0][1])]
        for i in range(1,n-1):
            y.append((b[i]-B[i][i-1]*y[i-1])/B[i][i+1])
        return y
    x,y=trial(0),trial(1)
    c=(b[-1]/Q(B[-1][n-2])-x[-2])/(y[-2]-x[-2])
    a=[u+c*(v-u) for u,v in zip(x,y)]
    assert [sum(k*a[j] for j,k in row.items()) for row in B]==b
    return a

def zero_lift(A,r):
    # A=K_{3,3}, with a zero eigenvector supported on two old vertices.
    n=2*r+2
    B=quotient(r)
    x=[1,-1,0,0,0,0]
    u=[0]*len(A)
    xx=sum(a*a for a in x)
    for i,row in enumerate(A):
        assert sum(x[j] for j in row)==0
        for j in row:
            if i>=j: continue
            z=quotient_solve(B,[-x[i]]+[0]*(n-2)+[-x[j]])
            u[i]+=z[0]; u[j]+=z[-1]
            xx+=sum(2**min(k,n-1-k)*a*a for k,a in enumerate(z))
    assert not any(u)
    dp=ends(Q(0),r)[2]
    assert xx==2*(1-3*dp)
    return xx

if __name__=="__main__":
    loops=[local_check(g) for g in range(2,11)]
    print("actual-parameter bottom-forest nonbacktracking states:",sum(loops),loops)
    c=sum(central(r) for r in range(1,49))
    A=base(6,((i,j) for i in range(3) for j in range(3,6)))
    A2=base(8,((i,i^j) for i in range(8) for j in (1,2,4) if i<i^j))
    C,s,r=phys_cap(3,1)
    P=transfer(A,C,s,r,55)
    C,s,r=phys_cap(3,2)
    Q0=transfer(A2,C,s,r,64)
    x=zero_lift(A,7); y=zero_lift(A,8)
    for g in range(8,501):
        r=3*(4*g+1)+(g+1)//2
        assert g+r+3<=16*g
    eta=Q(1,160)
    assert Q(1,54)-5*eta**2/54>Q(1,80)
    assert Q(1,80)-Q(4,10**5)>Q(1,100)
    assert Q(1,800)-Q(3,10**5)-Q(1,10**4)>Q(1,1000)
    assert Q(1,12*10**6)-Q(2,10**9)>Q(1,10**8)
    print("physical expanded order and moments:",P,Q0)
    print("exact central map checks and zero lifts:",c,x,y)
    print("PASS welded high-girth cubic single return")
