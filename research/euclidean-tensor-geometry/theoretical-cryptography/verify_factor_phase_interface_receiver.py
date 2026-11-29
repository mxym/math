#!/usr/bin/env python3
"""Independent dyadic checks of shared-angle interfaces and connectors."""
from fractions import Fraction as F
from itertools import product
from random import Random

if not __debug__:
    raise SystemExit("Run without -O.")


Z=(F(0),F(0))
I=[(F(1),F(0)),(F(0),F(1)),(F(-1),F(0)),(F(0),F(-1))]
ID=(0,0,0)


def add(a,b):
    return a[0]+b[0],a[1]+b[1]


def mul(a,b):
    return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]


def neg(a):
    return -a[0],-a[1]


def scale(a,c):
    return c*a[0],c*a[1]


def cj(a):
    return a[0],-a[1]


def par(a):
    return a.bit_count()&1


def anti(p,q):
    x,z,_=p
    a,b,_=q
    return par((x&b)^(z&a))


def p_mul(p,q):
    x,z,v=p
    a,b,w=q
    return x^a,z^b,(v+w+2*par(z&a))%4


def inv(p):
    x,z,w=p
    return x,z,(-w+2*par(x&z))%4


def bare(x,z,sign=0):
    return x,z,((x&z).bit_count()+2*sign)%4


def pauli(p,v):
    x,z,q=p
    return [mul(I[(q+2*par(z&(a^x)))%4],v[a^x]) for a in range(len(v))]


def coeff(z):
    return scale(add(I[0],z),F(1,2)),scale(add(z,I[2]),F(1,2))


def phase(p,v,z):
    a,b=coeff(z)
    return [add(mul(a,s),mul(b,t)) for s,t in zip(v,pauli(p,v))]


def bit_vec(q,a):
    return [I[0] if a==x else Z for x in range(1<<q)]


def exact_col(q,B,K,R,j,angles):
    v=bit_vec(q,j)
    for p,l in K:
        v=phase(p,v,I[angles[l]])
    v=pauli(R,v)
    for p,l in reversed(B):
        v=phase(p,v,cj(I[angles[l]]))
    return v


def local_labels(gates):
    return sorted({l for _,l in gates})


def direct(q,B,K,R):
    ls=local_labels(K)
    out=Z
    for c in product(range(4),repeat=len(ls)):
        out=add(out,exact_col(q,B,K,R,0,dict(zip(ls,c)))[0])
    return scale(out,F(1,4**len(ls)))


def spans(rows):
    s={0}
    for x in rows:
        s|={a^x for a in s}
    return s


def xor_all(v):
    r=0
    for x in v:
        r^=x
    return r


def quots(gates,indexes):
    return [tuple(gates[i] for i in group) for group in indexes]


def interface(q,B,K,R,blocks):
    if not blocks:
        return I[R[2]] if R[0]==0 else Z,0
    U=quots(K,blocks)
    V=quots(B,blocks)
    for i,G in enumerate(U):
        for G1 in U[:i]:
            assert not any(anti(a,b) for a,_ in G for b,_ in G1)
        assert all(a[:2]==b[:2] and l==k for (a,l),(b,k) in zip(G,V[i]))
    X=[spans(p[0] for p,_ in G) for G in U]
    Bcut=[{0}]
    for j in range(1,len(X)):
        u=spans(x for S in X[:j] for x in S)
        v=spans(x for S in X[j:] for x in S)
        Bcut.append(u&v)
    Bcut.append({0})
    offsets=next((p for p in product(*X) if xor_all(p)==R[0]),None)
    if offsets is None:
        return Z,max(len(T) for T in Bcut)
    fix=[]
    diag=R
    for x,G in zip(offsets,U):
        p=next(b for mask in range(1<<len(G))
               if (b:=pauli_word(G,mask))[0]==x)
        fix.append(p)
        diag=p_mul(p,diag)
    assert diag[0]==0
    bias_phase=I[diag[2]]
    v={0:I[0]}
    for j,(G,H,Q) in enumerate(zip(U,V,fix)):
        rhs=p_mul(inv(R),inv(Q))
        ws={x:Z for x in Bcut[j+1]}
        ls=local_labels(H)
        for a in Bcut[j]:
            # A_j = E[U_bra† R U_ket] * R† Q†.
            # First feed the basis state via the two fixed Paulis on the right.
            y=rhs[0]^a
            pref=mul(v[a],I[(rhs[2]+2*par(rhs[1]&a))%4])
            for c in product(range(4),repeat=len(ls)):
                vals=exact_col(q,H,G,R,y,dict(zip(ls,c)))
                for b in ws:
                    ws[b]=add(ws[b],scale(mul(pref,vals[b]),F(1,4**len(ls))))
        v=ws
    return mul(bias_phase,v[0]),max(len(T) for T in Bcut)


def pauli_word(G,mask):
    p=ID
    for i,(q,_) in enumerate(G):
        if mask>>i&1:
            p=p_mul(q,p)
    return p


def sign_twist():
    rng=Random(230418)
    cnt=0
    for _ in range(120):
        n=2
        P=bare(rng.randrange(4),rng.randrange(4),rng.randrange(2))
        R=(rng.randrange(4),rng.randrange(4),rng.randrange(4))
        for a,b,j in product((0,1),repeat=3):
            root=(j+1)%4
            B=(P[0],P[1],(P[2]+2*b)%4)
            K=(P[0],P[1],(P[2]+2*a)%4)
            actu=exact_col(n,[(B,0)],[(K,0)],R,0,{0:root})
            once=pauli(R,bit_vec(n,0))
            if anti(P,R)^(a^b):
                c=F(I[root][0])
                s=F(I[root][1])
                twice=pauli(P,once)
                predicted=[add(scale(u,c),scale(mul(I[3 if not b else 1],v),s))
                           for u,v in zip(once,twice)]
            else:
                predicted=once
            assert actu==predicted
            cnt+=1
    print("signed-side active rows:",cnt)


def connector_expanded(q,source,R,connector,cluster):
    hit=[i for i,(_p,l) in enumerate(source) if l in connector]
    remain=[i for i in range(len(source)) if i not in hit]
    mapped={a:b for b,a in enumerate(remain)}
    blocks=[[mapped[i] for i in group] for group in cluster]
    s=len(hit)
    H={j:i for i,j in enumerate(hit)}
    def fix(mask):
        p=ID
        result=[]
        for j,(axis,l) in enumerate(source):
            if j in H:
                if mask>>H[j]&1:
                    p=p_mul(axis,p)
            else:
                result.append(((axis[0],axis[1],(axis[2]+2*anti(axis,p))%4),l))
        return p,result
    out=Z
    terms=0
    for x,y in product(range(1<<s),repeat=2):
        co=Z
        s_labels=sorted(connector)
        for z in product(range(4),repeat=len(s_labels)):
            gp=dict(zip(s_labels,z))
            v=I[0]
            for t,j in enumerate(hit):
                c=coeff(I[gp[source[j][1]]])
                v=mul(v,mul(c[x>>t&1],cj(c[y>>t&1])))
            co=add(co,v)
        co=scale(co,F(1,4**len(s_labels)))
        if co==Z:
            continue
        p,K=fix(x)
        r,B=fix(y)
        R1=p_mul(p_mul(inv(r),R),p)
        got,_=interface(q,B,K,R1,blocks)
        assert got==direct(q,B,K,R1)
        out=add(out,mul(co,got))
        terms+=1
    return out,terms



def tree_interface(q,B,K,R,blocks,shape):
    U=quots(K,blocks)
    V=quots(B,blocks)
    X=[spans(p[0] for p,_ in G) for G in U]
    offsets=next((p for p in product(*X) if xor_all(p)==R[0]),None)
    if offsets is None:
        return Z,0
    Qs=[]
    diag=R
    for x,G in zip(offsets,U):
        p=next(b for mask in range(1<<len(G))
               if (b:=pauli_word(G,mask))[0]==x)
        Qs.append(p)
        diag=p_mul(p,diag)
    assert diag[0]==0
    n=1<<q
    full=[]
    for G,H,Q in zip(U,V,Qs):
        # Exact A_j matrix, independent of tree compression.
        M={(a,b):Z for a,b in product(range(n),repeat=2)}
        right=p_mul(inv(R),inv(Q))
        ls=local_labels(G)
        for b in range(n):
            pref=I[(right[2]+2*par(right[1]&b))%4]
            for c in product(range(4),repeat=len(ls)):
                val=exact_col(q,H,G,R,b^right[0],dict(zip(ls,c)))
                for a,z in enumerate(val):
                    M[a,b]=add(M[a,b],scale(mul(pref,z),F(1,4**len(ls))))
        full.append(M)

    def MM(A,B,Y,U,V):
        M={}
        for a,b in product(U,V):
            out=Z
            for y in Y:
                out=add(out,mul(A[a,y],B[y,b]))
            M[a,b]=out
        return M

    whole=set(range(len(X)))
    joins=0

    def interface_set(children):
        w=spans(v for k in children for v in X[k])
        v=spans(x for k in whole-children for x in X[k])
        return w&v

    def solve_tree(tree):
        nonlocal joins
        if isinstance(tree,int):
            child={tree}
            allowed=interface_set(child)
            return child,allowed,{(x,y):full[tree][x,y] for x,y in product(allowed,repeat=2)},full[tree]
        LL,BL,AL,XL=solve_tree(tree[0])
        RR,BR,AR,XR=solve_tree(tree[1])
        assert not LL&RR
        S=LL|RR
        ES=interface_set(S)
        W=spans(BL|BR|ES)
        def extend(Xi,bi,M):
            outside=[p for ix in whole-Xi for p in U[ix]]
            H={}
            zone={x:min(x^z for z in bi) for x in W}
            for r in set(zone.values()):
                P=next(b for mask in range(1<<len(outside))
                       if (b:=pauli_word(outside,mask))[0]==r)
                H[r]=P[1]
            ret={}
            for a,b in product(W,repeat=2):
                r=zone[a]
                ret[a,b]=(scale(M[a^r,b^r],(-1)**par(H[r]&(a^b)))
                          if r==zone[b] else Z)
            return ret
        ALx=extend(LL,BL,AL)
        ARx=extend(RR,BR,AR)
        got=MM(ARx,ALx,W,ES,ES)
        ref=MM(XR,XL,range(n),range(n),range(n))
        assert got=={(a,b):ref[a,b] for a,b in product(ES,repeat=2)}
        joins+=1
        return S,ES,got,ref

    dom,ES,T,Xfull=solve_tree(shape)
    assert ES=={0} and dom==whole
    return mul(T[0,0],I[diag[2]]),joins


def tests():
    rng=Random(5884982)
    fixed=[[(1,0),(3,1)],[(2,0),(1,2)],[(4,0),(0,4)]]
    nonzero=connectors=joins=0
    width=0
    for trial in range(32):
        n=3
        q=tuple(rng.randrange(8) for _ in range(2))+(rng.randrange(4),)
        on=[]
        for j,g in enumerate(fixed):
            reps=rng.randrange(1,4)
            on += [(bare(*rng.choice(g),rng.randrange(2)),j) for _ in range(reps)]
        rng.shuffle(on)
        blocks=[[i for i,(_p,l) in enumerate(on) if l==j] for j in range(len(fixed))]
        got,b=interface(n,on,on,q,blocks)
        truth=direct(n,on,on,q)
        assert got==truth
        width=max(width,b)
        nonzero+=got!=Z
        if trial<9:
            for tree in ((0,(1,2)),((2,0),1)):
                u,r=tree_interface(n,on,on,q,blocks,tree)
                assert u==truth
                joins+=r
        if trial<9:
            total=[*(v for v in on if v[1]!=2)]
            for _ in range(1+(trial%2)):
                total.append((bare(rng.randrange(8),rng.randrange(8),rng.randrange(2)),2))
            rng.shuffle(total)
            blocks2=[[i for i,(_p,l) in enumerate(total) if l==j] for j in range(2)]
            attempt,terms=connector_expanded(n,total,q,{2},blocks2)
            truth=direct(n,total,total,q)
            assert attempt==truth
            connectors+=terms
    assert width>=4 and connectors and nonzero
    # Here every term comes back via the nonzero shared X shift 2.
    R=bare(0,3)
    S=[(bare(3,1),0),(bare(1,0),0),(bare(3,2),1),(bare(1,2),1)]
    ans,d=interface(3,S,S,R,[[0,1],[2,3]])
    assert ans==direct(3,S,S,R) and abs(ans[0])==F(1,4) and ans[1]==0 and d==4
    u,b=tree_interface(3,S,S,R,[[0,1],[2,3]],(1,0))
    assert u==ans and b==1
    joins+=b
    # Separately exercise a nonzero target X-part and its fixed offset.
    R=bare(2,3)
    S=S[:2]
    ans,d=interface(3,S,S,R,[[0,1]])
    assert ans==direct(3,S,S,R) and abs(ans[0])==F(1,2) and ans[1]==0 and d==1
    print("cross-block circuits, max interface size, nonzero results, connector terms:",
          34,width,nonzero+2,connectors)
    print("direct full-matrix versus compressed tree joins:",joins)


def activity():
    P=[bare(1,0),bare(0,1),bare(0,1,1),bare(1,0,1)]
    L=[0,1,1,0]
    R=bare(0,1)
    sums={}
    for y in range(16):
        bits=[y>>j&1 for j in range(4)]
        u=R
        h=[]
        for j,p in enumerate(P):
            h.append(anti(p,u))
            if bits[j]:
                pp=p[0],p[1],(p[2]-1)%4
                u=p_mul(pp,u)
        if any(x and not a for x,a in zip(bits,h)) or u[0]:
            continue
        w=F(1)
        for s in range(2):
            a=sum(b for b,l in zip(h,L) if l==s)
            b=sum(q for q,l in zip(bits,L) if l==s)
            if (a|b)&1:
                w=0
                break
            if a==2:
                w/=2
        if w:
            assert u[2]%2==0
            f=sum(h[j]<<j for j in range(4))
            sums[f]=sums.get(f,F(0))+w*(-1)**(u[2]//2)
    assert sums=={9:F(1,2),15:F(1,2)}
    print("identity mask check:",sums)


if __name__=="__main__":
    sign_twist()
    tests()
    activity()
    print("PASS")
