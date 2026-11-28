"""Exact finite replay for FactorRankDefectGaussReadout.md, standard Python."""
from itertools import combinations, product
import random

if not __debug__:
    raise RuntimeError("Use ordinary Python, not -O.")
R = random.Random(791327929)
pc = int.bit_count


def ident(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def trans(a, cols=None):
    if not a:
        return [[] for _ in range(cols or 0)]
    return [list(x) for x in zip(*a)]


def mm(a, b, cols=None, mod=2):
    return [[sum(x*y for x,y in zip(row,col)) % mod for col in trans(b,cols)]
            for row in a]


def mv(a,v,mod=2):
    return [sum(x*y for x,y in zip(row,v)) % mod for row in a]


def add(a,b):
    return [[x^y for x,y in zip(u,v)] for u,v in zip(a,b)]


def addv(a,b):
    return [x^y for x,y in zip(a,b)]


def dot(a,b):
    return sum(x*y for x,y in zip(a,b)) & 1


def rank(a, cols=None):
    rows = [sum((x&1)<<j for j,x in enumerate(row)) for row in a]
    piv = {}
    for r in rows:
        while r:
            i = r.bit_length()-1
            if i in piv:
                r ^= piv[i]
            else:
                piv[i] = r
                break
    return len(piv)


def choose_rows(a, k):
    if k == 0:
        return ()
    for rr in combinations(range(len(a)),k):
        if rank([a[i] for i in rr]) == k:
            return rr
    return None


def inv(a):
    n = len(a)
    A = [r+s for r,s in zip(a,ident(n))]
    for j in range(n):
        k = next((i for i in range(j,n) if A[i][j]),None)
        if k is None:
            return None
        A[k],A[j]=A[j],A[k]
        for i in range(n):
            if i != j and A[i][j]:
                A[i]=addv(A[i],A[j])
    return [row[n:] for row in A]


def random_cols(n,m):
    return [[R.getrandbits(1) for _ in range(m)] for __ in range(n)]


def random_alt(n):
    a = [[0]*n for _ in range(n)]
    for i in range(n):
        for j in range(i):
            a[i][j]=a[j][i]=R.getrandbits(1)
    return a


def bits(x,n):
    return [(x>>i)&1 for i in range(n)]


def fullq(a,l,x):
    return (dot(l,x) ^ (sum(a[i][j]*x[i]*x[j] for i in range(len(a))
                             for j in range(i))&1))


def norm_gauss_sign_using_chart(A, ell, J0, lifts_seed):
    """The chart expression is total, even if A or J0 is wrong at this input."""
    n=len(A)
    rg=random.Random(lifts_seed)
    # Test robustness on-chart under NONCANONICAL lifts, including negative ones.
    Alo=[[x+2*rg.randrange(-2,3) for x in row] for row in A]
    Jel=[[x+2*rg.randrange(-2,3) for x in row] for row in J0]
    L=[[0]*n for _ in range(n)]
    N=[[0]*n for _ in range(n)]
    for i in range(n):
        L[i][i]=ell[i]+2*rg.randrange(-2,3)
        for j in range(i):
            N[j][i]=L[i][j]=Alo[j][i]
            N[i][j]=-N[j][i]
    NJ=mm(N,Jel,mod=8)
    e1=[[(x-int(i==j))>>1 & 1 for j,x in enumerate(row)] for i,row in enumerate(NJ)]
    B=mm(Jel,[[int(i==j)-2*x for j,x in enumerate(r)] for i,r in enumerate(e1)],
         mod=4)
    U=mm(B,L,mod=4)
    tr=sum(U[i][i] for i in range(n))
    e2=sum(U[i][i]*U[j][j]-U[i][j]*U[j][i] for i in range(n) for j in range(i))
    return (((-1)**(n//2)*(1+2*tr+4*e2)) >>2) & 1


def chosen_chart(A,C,D,S,T,W0,k,real_delta):
    b=len(D)
    SD, DT=mm(S,D),mm(D,T)
    H=mm(S,DT)
    d=rank(H)
    if d>k:
        return None
    I=choose_rows(H,d)
    J=choose_rows(trans([H[i] for i in I],len(T[0])),d)
    E=[[row[j] for j in J] for row in DT]
    L=mm(inv([[H[i][j] for j in J] for i in I]),[SD[i] for i in I],b)
    T_Jt=trans([[row[j] for j in J] for row in T],d)
    if d==real_delta:
        assert mm(E,L,b)==D
        assert rank(mm(T_Jt,trans(D)))==d
    for r in range(min(b,d)+1):
        if (r+b)%2:
            continue
        for rc in combinations(range(len(W0[0])),r):
            W=[[row[j] for j in rc] for row in W0]
            WT=trans(W,r)
            AA=[p+q for p,q in zip(A,W)]+[p+[0]*r for p in WT]
            D_T=mm(T_Jt,trans(D),b)
            top=[p+q for p,q in zip(mm(T_Jt,mm(A,E,d),d),mm(D_T,W,r))]
            LC=mm(L,C,b)
            mid=[p+q for p,q in zip(add(ident(d),mm(L,E,d)),mm(LC,W,r))]
            WTC=mm(WT,C,b)
            bot=[p+q for p,q in zip(mm(WT,E,d),mm(WTC,W,r))]
            M=top+mid+bot
            I2=choose_rows(M,d+r)
            if d==real_delta:
                assert (I2 is not None)==(inv(AA) is not None)
            if I2 is None:
                continue
            invminor=inv([M[i] for i in I2])
            out=[]
            for i in range(b+r):
                a0,a1=bits(1<<i,b),bits((1<<i)>>b,r)
                rhs=mv(D_T,a0)+mv(LC,a0)+addv(a1,mv(WTC,a0))
                lh=mv(invminor,[rhs[j] for j in I2])
                l,h=lh[:d],lh[d:]
                sol=addv(addv(mv(C,a0),mv(E,l)),mv(mm(C,W,r),h))+h
                out.append(sol)
                if d==real_delta:
                    assert mv(M,lh)==rhs and mv(AA,sol)==a0+a1
            answer=trans(out,b+r)
            if d==real_delta:
                assert answer==inv(AA)
            return AA,answer,d,r
    return None


def fwht(a):
    a=a[:]
    d=1
    while d<len(a):
        for i in range(0,len(a),2*d):
            for j in range(i,i+d):
                a[j],a[j+d]=a[j]+a[j+d],a[j]-a[j+d]
        d*=2
    return a


def pure_replay():
    charts=good=bad=low_singular=high=0
    for b in range(1,7):
        cases=[]
        if b<=3:
            pairsets=list(combinations(range(b),2))
            def mk(mask):
                A=[[0]*b for _ in range(b)]
                for j,(x,y) in enumerate(pairsets):
                    A[x][y]=A[y][x]=mask>>j&1
                return A
            ab=[mk(i) for i in range(1<<len(pairsets))]
            cases=[(A,C) for A in ab for C in ab]
        for j in range(35):
            A = random_alt(b)
            if b%2 == 0 and j%3 == 0:
                while inv(A) is None:
                    A=random_alt(b)
                C=inv(A)
                if j%2:
                    C[0][1]^=1
                    C[1][0]^=1
            else:
                C=random_alt(b)
            cases.append((A,C))
        for A,C in cases:
            words=[bits(t,b) for t in range(1<<b)]
            u,v=[R.getrandbits(1) for _ in range(b)],[R.getrandbits(1) for _ in range(b)]
            D=add(ident(b),mm(C,A))
            delta=rank(D)
            P=[a+e for a,e in zip(C,ident(b))]+[e+a for e,a in zip(ident(b),A)]
            assert rank(P)==b+delta and b-rank(A)<=delta
            raw=sum((-1)**(fullq(C,u,s)^fullq(A,v,t)^dot(s,t))
                    for s in words for t in words)
            assert raw==0 or (b+delta)%2==0 and abs(raw)==1<<((3*b-delta)//2)
            for typ in range(3):
                cutoff = b if not typ else 2
                S = ident(b) if typ!=1 else random_cols(2,b)
                T = ident(b) if typ!=1 else random_cols(b,2)
                W = ident(b) if typ!=1 else random_cols(b,2)
                chart=chosen_chart(A,C,D,S,T,W,cutoff,delta)
                charts+=1
                if typ==0:
                    assert chart is not None
                if typ==2 and delta>cutoff:
                    assert chart is None
                    high+=1
                if chart is None:
                    continue
                AA,J,d,r=chart
                if d != delta:
                    assert all(norm_gauss_sign_using_chart(AA,[a]*(b+r),J,249) in (0,1)
                               for a in (0,1))
                    bad+=1
                    continue
                total=0
                walsh=fwht([(-1)**fullq(AA,[0]*(b+r),bits(j,b+r)) for j in range(1<<(b+r))])
                for s in words:
                    for mu in range(1<<r):
                        ell=addv(v,s)+bits(mu,r)
                        sig=norm_gauss_sign_using_chart(AA,ell,J,263)
                        gt=walsh[sum(vv<<ii for ii,vv in enumerate(ell))]
                        assert gt==(-1)**sig*(1<<((b+r)//2))
                        total+=(-1)**(sig^fullq(C,u,s))
                assert raw==(1<<((b-r)//2))*total
                good+=1
                if r or rank(A)<b:
                    low_singular+=1
    return charts,good,bad,low_singular,high


def anfdeg(f):
    f=f[:]
    for j in range((len(f)-1).bit_length()):
        for k in range(len(f)):
            if k>>j&1:
                f[k]^=f[k^(1<<j)]
    return max((pc(k) for k,v in enumerate(f) if v),default=-1)


def bit_extensions():
    for _ in range(50):
        c=R.randrange(-10,10)
        l=[R.randrange(-10,10) for _ in range(8)]
        vals=[c+sum(x*y for x,y in zip(l,bits(i,8))) for i in range(256)]
        for j in range(3):
            assert anfdeg([x>>j&1 for x in vals])<=1<<j
    return 150


def complex_check():
    # Use exact Gaussian integer pairs via Python complex (all small exact
    # integer multiples, no square root or floating approximation involved).
    n=3
    N=1<<n
    for z in range(16):
        # These two arbitrary quadratic phases have affine low bits.
        def p(y,left):
            t=(pc(y&(3 if left else 6))+pc(z&(5 if left else 10))+(pc(y&z&5)&1))%4
            return (t+2*(int(y&5==5)^int(z&9==9)))%4
        a=[(1,1j,-1,-1j)[p(y,True)] for y in range(N)]
        b=[(1,1j,-1,-1j)[p(y,False)] for y in range(N)]
        def creal(v):
            return [int(x.real) for x in v]+[int(x.imag) for x in v]
        def real_phase(y,h,left,j):
            e=p(y,left)
            return (-1)**((e>>1)^((int(bool(e&1))^h) if j else 0))
        la=[[real_phase(y,h,True,j) for h in (0,1) for y in range(N)] for j in (0,1)]
        rb=[[real_phase(y,h,False,j) for h in (0,1) for y in range(N)] for j in (0,1)]
        assert [x+y for x,y in zip(*la)]==[2*x for x in creal(a)]
        assert [x+y for x,y in zip(*rb)]==[2*x for x in creal(b)]
        # H on bit 0 (scaled by sqrt(2)), followed by CX 0->1 and S on bit1.
        g=lambda y:y^(2 if y&1 else 0)
        def Bc(v):
            out=[0]*N
            for y in range(N):
                out[g(y)]=(v[y&~1]+(-1 if y&1 else 1)*v[y|1])*(1j if g(y)&2 else 1)
            return out
        def Br(v):
            out=[0]*(2*N)
            for h in (0,1):
                for y in range(N):
                    gy=g(y)
                    d=v[(y&~1)+h*N]+(-1 if y&1 else 1)*v[(y|1)+h*N]
                    if gy&2:
                        out[gy+(1-h)*N]=d*(-1 if h else 1)
                    else:
                        out[gy+h*N]=d
            return out
        assert creal(Bc(b))==Br(creal(b))
        t=sum(x.conjugate()*y for x,y in zip(a,Bc(b)))
        c0,c1=0,0
        for X,Y in product(la,rb):
            Q=Br(Y)
            c0+=sum(x*y for x,y in zip(X,Q))
            c1+=sum(x*y for x,y in zip(X,Q[N:]+[-q for q in Q[:N]]))
        assert c0==4*t.real and c1==4*t.imag
    return 16



def span_basis(seq):
    sp={0}
    base=[]
    for v in seq:
        if v not in sp:
            base.append(v)
            sp |= {v^x for x in sp}
    return base,sp


def word(base,x):
    a=0
    for j,v in enumerate(base):
        if x>>j&1:
            a^=v
    return a


def affine_clipping():
    checks=bad=unequal=0
    n=4
    for trial in range(100):
        bh=R.randrange(n+1)
        nL,nR=R.randrange(n+1),R.randrange(n+1)
        lin=lambda k: span_basis(R.sample(range(1<<n),1<<n))[0][:k]
        pL,pR=lin(n),lin(n)
        basisL,basisR=lin(nL),lin(nR)
        oL,oR=R.randrange(1<<n),R.randrange(1<<n)
        T=lambda w,side:(word(pL,w)^oL) if side else (word(pR,w)^oR)
        amp_mask=(1<<bh)-1
        c0,c1=R.randrange(1<<n),R.randrange(1<<n)
        sL,sR=R.randrange(1<<n),R.randrange(1<<n)
        wL,wR=R.randrange(1<<n),R.randrange(1<<n)
        for z in range(4):
            aL=(sL if z&1 else 0)^(wL if z&2 else 0)
            aR=(sR if z&1 else 0)^(wR if z&2 else 0)
            phaseL=lambda w: ((pc(w&c0)*(pc(w&c0)-1)//2)&1)^(pc(w&(z+1))&1)
            phaseR=lambda w: ((pc(w&c1)*(pc(w&c1)-1)//2)&1)^(pc(w&(2*z+1))&1)
            def K(t):
                i,j=t&((1<<nL)-1),t>>nL
                a,b=T(aL^word(basisL,i),True),T(aR^word(basisR,j),False)
                if (a^b)>>bh:
                    return None
                return (pc(a&b&amp_mask)&1)^phaseL(i)^phaseR(j)^(a&3==3)^(b&12==12)
            pairs={i:K(i) for i in range(1<<(nL+nR)) if K(i) is not None}
            checks+=1
            # Independent row-relation consistency check on random shifts.
            dd=[(word(pL,t)>>bh) for t in basisL]+[(word(pR,t)>>bh) for t in basisR]
            _,im=span_basis(dd)
            residual=((T(aL,True)^T(aR,False))>>bh)
            assert bool(pairs)==(residual in im)
            # The character projector uses a coordinate representation of the
            # quotient; for testing, average over the annihilator instead.
            dual=[w for w in range(1<<(n-bh)) if all(not (pc(w&v)&1) for v in im)]
            assert sum((-1)**(pc(residual&w)&1) for w in dual)==len(dual)*bool(pairs)
            if not pairs:
                bad+=1
                continue
            q0=next(iter(pairs))
            H={q0^x for x in pairs}
            rb,_=span_basis(x for x in sorted(H) if x>>nL==0)
            cb,_=span_basis(x for x in sorted(H) if not x&((1<<nL)-1))
            fullb,sp=span_basis(rb+cb+sorted(H))
            assert sp==H and fullb[:len(rb)+len(cb)]==rb+cb
            common=fullb[len(rb)+len(cb):]
            a,b,c=len(rb),len(cb),len(common)
            assert c+a<=nL and c+b<=nR
            mat=[[K(q0^r^s)^K(q0^r)^K(q0^s)^K(q0) for s in cb] for r in rb]
            k=rank(mat)
            assert a+b-k<=bh and 2*(a+b+c)<=k+bh+nL+nR
            if a!=b:
                unequal+=1
            RR=choose_rows(mat,k)
            CC=choose_rows(trans([mat[i] for i in RR],b),k)
            M=inv([[mat[i][j] for j in CC] for i in RR])
            rp=[rb[i] for i in RR]
            cp0=[cb[j] for j in CC]
            cp=[word(cp0,sum(x<<j for j,x in enumerate(t))) for t in trans(M,k)]
            sr=[r^word(rp,sum((sum(mat[i][jj]*M[k0][j] for k0,jj in enumerate(CC))&1)<<j
                             for j in range(k))) for i,r in enumerate(rb) if i not in RR]
            sc=[u^word(cp,sum(mat[i][j]<<ii for ii,i in enumerate(RR)))
                 for j,u in enumerate(cb) if j not in CC]
            vals=[]
            for v in range(1<<(len(sr)+len(sc)+len(common))):
                x0=q0^word(sr+sc+common,v)
                for s in range(1<<k):
                    for t in range(1<<k):
                        x,y=x0^word(rp,s),x0^word(cp,t)
                        ans=K(x)^K(y)^K(x0)^(pc(s&t)&1)
                        assert K(x^y^x0)==ans
                        vals.append(ans)
            assert sorted(vals)==sorted(pairs.values())
    assert bad and unequal
    return checks,bad,unequal

if __name__=="__main__":
    nums=pure_replay()
    assert all(n>0 for n in nums)
    print("charts/correct/apparent-failure/augmented/high-rejections =",nums)
    print("bit-extensions, affine-clipping, complex-realification =",bit_extensions(),affine_clipping(),complex_check(),"PASS")
