"""Independent integer checks for the square Bell spectrum separation."""
from itertools import combinations


def require(test):
    if not test:
        raise RuntimeError("certificate failed")


def rr(A):
    span={}
    for x in A:
        while x:
            key=x.bit_length()
            if key not in span:
                span[key]=x
                break
            x^=span[key]
    return len(span)


def act(C,u):
    return sum(((w&u).bit_count()&1)<<j for j,w in enumerate(C))


def cyclic(C):
    remaining=(1<<len(C))-1
    while remaining:
        no_in=[j for j,B in enumerate(C) if remaining>>j&1 and not(B&remaining)]
        if not no_in:
            return True
        remaining ^= sum(1<<j for j in no_in)
    return False


def square_checks():
    tests=0
    for n in range(1,4):
        mask=(1<<n)-1
        for u in range(1<<(n*n)):
            C=[(u>>(n*j))&mask for j in range(n)]
            bad_word=any(not (S&~act(C,S)) for S in range(1,1<<n))
            rank_loss=any(rr([(1<<i) ^ (C[i] if r>>i&1 else 0) for i in range(n)])<n
                          for r in range(1<<n))
            require(cyclic(C)==bad_word==rank_loss)
            tests+=1
    return tests


def code(v,E):
    # Column masks of C; u^T C gives the second label at each pair.
    return ([1<<((i-1)%v) for i in range(v)] + [1<<i for i in range(v)] +
            [(1<<i)|(1<<(v+i))|(1<<(v+j)) for i,j in E])


def independent_probabilities(C):
    m=len(C)
    P=[0]*(1<<m)
    P[0]=1
    for j,z in enumerate(C):
        a=1<<j
        P=[P[u]+2*P[u^a]+P[u^z] for u in range(1<<m)]
    require(sum(P)==4**m)
    return P


def sure_affine(C,E,v,b):
    b_cut=(b>>v)&((1<<v)-1)
    b_tag=b&((1<<v)-1)
    Y=0
    for x in range(1<<v):
        if any(not ((b>>(2*v+j)&1) or ((x>>i^x>>h)&1))
               for j,(i,h) in enumerate(E)):
            continue
        a=((1<<v)-1)^b_cut
        Y += (-1 if (a&x).bit_count()&1 else 1)
    if (v+b_tag.bit_count())&1:
        Y=-Y
    return Y


def check(v,E,full=False):
    C=code(v,E)
    m=len(C)
    require(cyclic(C))
    U=[sum((x>>i&1)==(x>>j&1) for i,j in E) for x in range(1<<v)]
    q=0
    weight2=0
    biggest=0
    for u in range(1,1<<m):
        z=act(C,u)
        if u&~z:
            continue
        require(u&((1<<v)-1)==(1<<v)-1)
        x=(u>>v)&((1<<v)-1)
        w=(u|z).bit_count()
        require(w==2*v+U[x])
        require((u&z).bit_count()%2==u.bit_count()%2)
        f=1<<(m-w)
        q+=f
        weight2+=f*f
        biggest=max(biggest,f)
    require(q==1<<(m-v))
    require(weight2==sum(1<<(2*len(E)-u) for u in U))
    require(biggest==1<<(len(E)-min(U)))
    if full:
        P=independent_probabilities(C)
        scale=4**m
        opt=0
        for b,a in enumerate(P):
            A=(a<<m)-scale
            B=sure_affine(C,E,v,b)
            require((A<<(2*v))==B*scale and a>0)
            opt=max(opt,abs(B))
        require(opt==1<<v)
        require((P[-1]<<m)-scale==scale>>v)
    return 1<<m




# Arithmetic in Z[zeta_8]: common denominator 2 per local kernel.
ONE=(1,0,0,0)
ZERO=(0,0,0,0)
SQ2=(0,1,0,-1)
I=(0,0,1,0)
PHI=[ONE,SQ2,I,ZERO]  # twice the Bell amplitudes in packed order


def qa(a,b):
    return tuple(x+y for x,y in zip(a,b))


def qs(a,c):
    return tuple(c*x for x in a)


def qm(a,b):
    acc=[0]*4
    for j,x in enumerate(a):
        for k,y in enumerate(b):
            h=j+k
            acc[h%4]+=x*y*(-1 if h>=4 else 1)
    return tuple(acc)


def qc(a):
    return a[0],-a[3],-a[2],-a[1]


def qsum(values):
    r=ZERO
    for a in values:
        r=qa(r,a)
    return r


def sign(u):
    return -1 if u&1 else 1


def K2(a,z,f,g):
    A=a^(g&1)
    Z=z^(g>>1)
    if f==0:
        return qs(ONE,sign(A) if Z else (0 if A else 2))
    if f==1:
        return ZERO if A else SQ2
    if f==2:
        return qs(I,-Z)
    return qs(qm(I,SQ2),sign(Z)) if A^Z else ZERO


def local_checks():
    for f in range(4):
        for g in range(4):
            for a in (0,1):
                for z in (0,1):
                    r=qsum(qs(qm(qc(PHI[y^f]),PHI[y]),
                                sign(((a^(g&1)|((z^(g>>1))<<1))&y).bit_count()))
                           for y in range(4))
                    require(r==qs(K2(a,z,f,g),2))
    return 64


def A_apply(C,labels):
    v=0
    for j,y in enumerate(labels):
        if y&1:
            v^=1<<j
        if y&2:
            v^=C[j]
    return v


def brute_numerator(v,E,b,f,g,K):
    C=code(v,E)
    m=len(C)
    full=ZERO;ret=ZERO
    lin=[a for j,a in enumerate(E) if f[2*v+j]==2 or
          (not f[2*v+j] and not (b>>(2*v+j)&1))]
    noniso={x for x,y in lin}|{y for x,y in lin}
    for u in range(1<<m):
        h=act(C,u)
        value=qs(ONE,sign((b&u).bit_count()))
        for j in range(m):
            value=qm(value,K2(u>>j&1,h>>j&1,f[j],g[j]))
            if value==ZERO:
                break
        if value==ZERO:
            continue
        full=qa(full,value)
        free=sum(f[v+i]==2 or (f[v+i]==0 and
                    ((u>>i&1)^(g[v+i]>>1))) for i in noniso)
        if free<=2*K:
            ret=qa(ret,value)
    return full,ret


def direct_amplitude(C,b,f,g):
    out=ZERO
    def go(j,s,prod0):
        nonlocal out
        if j==len(C):
            if s==b:
                out=qa(out,prod0)
            return
        for y in range(3):
            if y^f[j]==3:
                continue
            s1=s^((1<<j) if y&1 else 0)^(C[j] if y&2 else 0)
            term=qs(qm(qc(PHI[y^f[j]]),PHI[y]),sign((g[j]&y).bit_count()))
            go(j+1,s1,qm(prod0,term))
    go(0,0,ONE)
    return out


def signed_affine(n,eq,lin):
    B={}
    for j,b in eq:
        while j:
            h=j.bit_length()
            if h not in B:
                break
            u,v=B[h]
            j^=u;b^=v
        if not j:
            if b:
                return 0
        else:
            B[j.bit_length()]=(j,b)
    s=0
    while lin:
        h=lin.bit_length()
        if h not in B:
            return 0
        u,v=B[h]
        lin^=u;s^=v
    return sign(s)*(1<<(n-len(B)))


def trace_tags(v,b,f,g,tag_phase,iso,known,isol_factors):
    A=[[ONE,ZERO],[ZERO,ONE]]
    for j in range(v):
        B=[[ZERO,ZERO],[ZERO,ZERO]]
        for i in (0,1):
            for u in (0,1):
                for z in (0,1):
                    if j not in iso and z!=known[j]:
                        continue
                    k=qs(K2(z,u,f[j],g[j]),sign((((b^tag_phase)>>j)&1)*z))
                    if j in iso:
                        k=qm(k,isol_factors[j][z])
                    B[i][z]=qa(B[i][z],qm(A[i][u],k))
        A=B
    return qa(A[0][0],A[1][1])


def fast_retained(v,E,b,f,g,K):
    cst=ONE
    lin=[]
    cut_phase=tag_phase=0
    for e,(i,j) in enumerate(E):
        h=e+2*v
        Q=[qa(K2(0,z,f[h],g[h]),qs(K2(1,z,f[h],g[h]),sign(b>>h)))
           for z in (0,1)]
        if Q[0]==ZERO and Q[1]==ZERO:
            return ZERO
        if Q[0]==ZERO or Q[1]==ZERO:
            a=1 if Q[0]==ZERO else 0
            lin.append((i,j,a))
            cst=qm(cst,Q[a])
        else:
            cst=qm(cst,Q[0])
            require(Q[1] in (Q[0],qs(Q[0],-1)))
            if Q[1]!=Q[0]:
                tag_phase^=1<<i
                cut_phase^=(1<<i)^(1<<j)
    U={x for i,j,a in lin for x in (i,j)}
    I=set(range(v))-U
    s=((b>>v)&((1<<v)-1))^cut_phase
    def cut(i,t,x):
        return qs(K2(x,t,f[v+i],g[v+i]),sign((s>>i&1)*x))
    factors={i:[qa(cut(i,t,0),cut(i,t,1)) for t in (0,1)] for i in I}
    total=ZERO
    for j in range(min(len(U),2*K)+1):
        for F in combinations(sorted(U),j):
            F=set(F)
            known={}
            amb=[]
            feasible=True
            for i in U:
                opts=[]
                for t in (0,1):
                    K0,K1=cut(i,t,0),cut(i,t,1)
                    if K0==ZERO and K1==ZERO:
                        continue
                    free=(K0!=ZERO and K1!=ZERO)
                    if free==(i in F):
                        opts.append(t)
                if not opts:
                    feasible=False
                    break
                if len(opts)==1:
                    known[i]=opts[0]
                else:
                    require(f[v+i] in (1,3))
                    amb.append(i)
            if not feasible:
                continue
            for mask in range(1<<len(amb)):
                T=dict(known)
                T.update({i:(mask>>j&1) for j,i in enumerate(amb)})
                eq=[((1<<i)^(1<<j),a^T[i]) for i,j,a in lin]
                eq.extend((1<<j,0) for j in I)
                a0=ONE
                char=0
                for i in U:
                    q0,q1=cut(i,T[i],0),cut(i,T[i],1)
                    if q0==ZERO or q1==ZERO:
                        t=0 if q1==ZERO else 1
                        eq.append((1<<i,t))
                        a0=qm(a0,q0 if not t else q1)
                    else:
                        require(q1 in (q0,qs(q0,-1)))
                        a0=qm(a0,q0)
                        if q1!=q0:
                            char|=1<<i
                z=signed_affine(v,eq,char)
                if z:
                    w=trace_tags(v,b,f,g,tag_phase,I,T,factors)
                    total=qa(total,qs(qm(a0,w),z))
    return qm(cst,total)


def real_nonnegative(a):
    require(a==qc(a))
    x,y=a[0],a[1]
    if x>=0 and y>=0:
        return True
    if x<0 and y<=0:
        return False
    if x<0:
        return 2*y*y>=x*x
    return x*x>=2*y*y


def verify_norm_bound(vec, squares):
    w=qm(qc(vec),vec)
    require(real_nonnegative(qa(qs(ONE,squares),qs(w,-1))))


def positive_algorithm():
    from random import Random
    r=Random(263)
    total=0;nonzero=0;tail=0
    for v,E in [(1,[]),(2,[(0,1)]),(3,[(0,1),(1,2)]),(3,[(0,1),(0,2),(1,2)])]:
        C=code(v,E)
        m=len(C)
        for i in range(50):
            b=r.randrange(1<<m)
            g=[r.randrange(4) for _ in range(m)]
            f=[2*r.randrange(2) if i%3 else 0 for _ in range(m)]
            fX=A_apply(C,f)
            f=[a|(fX>>j&1) for j,a in enumerate(f)]
            require(A_apply(C,f)==0)
            K=r.randrange(3)
            full,prefix=brute_numerator(v,E,b,f,g,K)
            require(full==direct_amplitude(C,b,f,g))
            require(prefix==fast_retained(v,E,b,f,g,K))
            require(full==fast_retained(v,E,b,f,g,v))
            phase=(ONE,I,qs(ONE,-1),qs(I,-1))[sum((x&y).bit_count() for x,y in zip(f,g))%4]
            exact=qm(full,phase)
            require(exact==qc(exact))
            verify_norm_bound(qa(full,qs(prefix,-1)),1<<(2*(m+1-K)))
            verify_norm_bound(full,1<<(2*m+2-sum(x in (1,3) for x in f)))
            if full!=ZERO:
                nonzero+=1
            tail+=int(full!=prefix)
            total+=1
    return total,nonzero,tail


def main():
    print("all square binary matrices through dimension 3:",square_checks())
    tests=0;graphs=0
    for v in range(1,5):
        H=list(combinations(range(v),2))
        for E in range(1<<len(H)):
            tests+=check(v,[p for i,p in enumerate(H) if E>>i&1])
            graphs+=1
    extra=0
    for v,E in [(1,[]),(2,[(0,1)]),(3,[(0,1),(1,2),(0,2)]),
                (4,[(0,1),(1,2),(2,3),(0,3)]),(3,[(0,1),(1,2)]*3)]:
        extra+=check(v,E,True)
    print("simple graphs, explicit Fourier word tests:",graphs,tests)
    print("syndrome convolutions and independent affine sums, including repeated slots:",extra)
    print("local complex kernels:",local_checks())
    print("general Pauli numerator (tested/nonzero/strict pruning):",positive_algorithm())
    print("square Bell spectrum separation: exact checks pass")


if __name__=="__main__":
    main()
