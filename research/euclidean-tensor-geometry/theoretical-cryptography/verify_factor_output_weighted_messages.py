"""Output-weighted signed contraction via exact nonnegative support adjoints."""
if not __debug__:
    raise RuntimeError("Run in normal Python mode.")
from fractions import Fraction as F
from math import prod
from random import Random
from time import monotonic
from verify_factor_support_normalized_buckets import planner, alt_prep
from verify_factor_constrained_signed_scaling import family
from verify_factor_regular_echo_stress import exact_circuit
from verify_factor_fixed_affine_guard_search import out

def adjoint(nodes,n0,live,Z):
    W=[[0]*len(r[3]) for r in nodes]
    for j in live:W[j][0]=prod(nodes[l][3][0] for l in live if l!=j)
    for j in range(len(nodes)-1,n0-1,-1):
        S,C,v,U,_,rows=nodes[j]
        for t,w in enumerate(W[j]):
            if not w:continue
            for eps in (0,1):
                pos=[arr[t]^(mask if eps else 0) for arr,mask in rows]
                ap=[nodes[i][3][a] for i,a in zip(C,pos)]
                B=[1]
                for a in ap:B.append(B[-1]*a)
                s=w
                for ii in range(len(C)-1,-1,-1):
                    W[C[ii]][pos[ii]]+=B[ii]*s
                    s*=ap[ii]
    assert all(sum(z*u for z,u in zip(w,r[3]))==Z for w,r in zip(W,nodes))
    return W
    
def nearest(num,den):
    if not den:return 0
    q,r=divmod(abs(num),den)
    if 2*r>=den:q+=1
    return q if num>=0 else -q

def weighted_approx(U,M,V,shift,b,limit,fac):
    # V denominator = 2^(shift+b); U,M are unsigned counts and support adjoints.
    scale=1<<shift
    N=len(U).bit_length()-1
    A=[u*m for u,m in zip(U,M)];B=[v*m for v,m in zip(V,M)]
    maxbit=1<<b
    assert len(U)==1<<N
    # Use low-index coordinate prefixes. Build weighted means bottom-up.
    layers=[(A,B)]
    for j in range(N,0,-1):
        t=1<<(j-1)
        A=[x+y for x,y in zip(A[:t],A[t:])]
        B=[x+y for x,y in zip(B[:t],B[t:])]
        layers.append((A,B))
    for k in range(N+1):
        a,d=layers[N-k]
        C=[nearest(y,x*scale) for x,y in zip(a,d)]
        assert all(abs(x)<=maxbit for x in C)
        mask=(1<<k)-1
        errN=0
        for i,(u,m,v) in enumerate(zip(U,M,V)):
            errN+=m*abs(u*C[i&mask]*scale-v)
        cert=fac*F(errN,1<<(shift+b))
        if cert<=limit:
            return k,tuple(C),cert
    raise AssertionError((N,cert,limit))

def weighted_round(V,C,P,order,e,eps):
    D,n0,live,Z=planner(V,C,P,order)
    if not Z:return F(0),F(0),(0,)*8
    U=adjoint(D,n0,live,Z)
    fac=F(2)**(e-len(V))
    total=fac*Z
    b=0
    while total*len(order)*F(2)**(-b-1)>eps:b+=1
    unit=1<<b
    S=[tuple(x*unit for x in node[4]) for node in D[:n0]]
    acc=F(0);depths=[];rows=0;size=0;l0=0
    for j,(X,children,v,E,_,T) in enumerate(D[n0:],n0):
        vv=[0]*len(E)
        sh=b*max(0,len(children)-1)
        for t,a in enumerate(E):
            if not a or not U[j][t]:continue
            plus=minus=1
            for k,(arr,m) in zip(children,T):
                h=arr[t]
                H=S[k];I=D[k][3];mask=len(H)-1
                plus*=H[h&mask]*I[h]
                minus*=H[(h^m)&mask]*I[h^m]
                if not plus and not minus:break
            vv[t]=plus+minus if children else (plus+minus)*unit
        left=len(D)-j
        k,F0,cost=weighted_approx(E,U[j],vv,sh,b,(eps-acc)/left,fac)
        assert cost<=(eps-acc)/left
        acc+=cost;depths.append((len(X),k));rows+=len(E);size+=len(F0)
        l0+=k<len(X)
        S.append(F0)
    approx=total*prod(F(S[j][0],unit) for j in live)
    assert acc<=eps
    return approx,acc,(b,Z,max([c for c,k in depths],default=0),
          max([k for c,k in depths],default=0),rows,size,l0,total)

def check_weighted():
    rng=Random(413);red=0
    for j in range(100):
        n=1+j%7
        P={a for a in range(1<<n) if a.bit_count()<=3 and rng.randrange(8)==0}
        C=[{a for a in range(1<<n) if a.bit_count()<=3 and rng.randrange(12)==0}
           for _ in range(j%4)]
        l=list(range(n));rng.shuffle(l)
        e=j%5
        true=F(2)**(e-n)*sum(1-2*out(P,a) for a in range(1<<n) if not any(out(g,a) for g in C))
        obs,err,Z=weighted_round(list(range(n)),C,P,l,e,F(1,20))
        assert abs(obs-true)<=err<=F(1,20)
        red+=bool(Z[6])
    return red

def hull_projection(points,n):
    if not points:return 0,[0]*(1<<n)
    piv={}
    a=points[0]
    for x in points[1:]:
        w=x^a
        while w and w.bit_length() in piv:w^=piv[w.bit_length()]
        if w:piv[w.bit_length()]=w
        if len(piv)==n:break
    cols=sorted(i-1 for i in piv)
    if len(cols)==n:return n,tuple(range(1<<n))
    base=[0]*(1<<n)
    coord={x:1<<i for i,x in enumerate(cols)}
    for v in range(1,1<<n):
        b=v&-v
        base[v]=base[v^b]^coord.get(b.bit_length()-1,0)
    assert len({base[p] for p in points})==len(points)
    return len(cols),base

def model_fit(U,W,V,scale,budget,fac,Z):
    points=[i for i,(a,b) in enumerate(zip(U,W)) if a and b]
    n=len(U).bit_length()-1
    d,map0=hull_projection(points,n)
    A0=[0]*(1<<d);B0=[0]*(1<<d)
    rec=[]
    for i in points:
        u,w,s=U[i],W[i],V[i]
        ix0=map0[i]
        A0[ix0]+=u*w;B0[ix0]+=s*w
        rec.append((ix0,u,w,s))
    assert sum(A0)==Z
    layers=[(A0,B0)]
    for j in range(d,0,-1):
        m=1<<(j-1)
        A0=[x+y for x,y in zip(A0[:m],A0[m:])]
        B0=[x+y for x,y in zip(B0[:m],B0[m:])]
        layers.append((A0,B0))
    bmax=0
    while fac*Z*F(2)**(-bmax-1)>budget:bmax+=1
    def make(k,b):
        H,T=layers[d-k]
        C=[nearest(s<<b,u<<scale) for u,s in zip(H,T)]
        assert all(abs(c)<=1<<b for c in C)
        limit=(1<<k)-1
        e=0
        for i,u,w,s in rec:e+=w*abs((u*C[i&limit]<<scale)-(s<<b))
        return tuple(C),fac*F(e,1<<(b+scale))
    for k in range(d+1):
        v,z=make(k,bmax)
        if z<=budget:break
    else:raise AssertionError((d,z,budget))
    for b in range(bmax):
        w,x=make(k,b)
        if x<=budget:
            v,z=w,x
            break
    else:b=bmax
    mask=(1<<k)-1
    return b,v,z,k,tuple(e&mask for e in map0),d

def model_round(V,C,P,seq,e,eps):
    D,n0,live,Z=planner(V,C,P,seq)
    if not Z:return F(0),F(0),(0,)*10
    W=adjoint(D,n0,live,Z)
    norm0=F(2)**(e-len(V));VOL=norm0*Z
    facs=[(0,leaf[4],tuple(range(len(leaf[4])))) for leaf in D[:n0]]
    cap=sum(len(a[3]) for a in D[n0:])
    acc=F(0);budget_acc=F(0);rows=0;bits=0;bmax=0;khull=0
    p1=0;p2=0;wide=0
    total=len(D)-n0
    for j,(X,C,v,U,_,positions) in enumerate(D[n0:],n0):
        sh=sum(facs[i][0] for i in C)
        v0=[0]*len(U)
        for t,u in enumerate(U):
            if not u or not W[j][t]:continue
            s=p=1
            for i,(arr,mask) in zip(C,positions):
                a=arr[t];h=a^mask
                _,coeff,maps=facs[i]
                u0=D[i][3]
                s*=u0[a]*coeff[maps[a]]
                p*=u0[h]*coeff[maps[h]]
                if not s and not p:break
            v0[t]=s+p
        # Predetermined sum of local budgets is eps; blend fair and wide buckets.
        budget=eps*(F(1,2*total)+F(len(U),2*cap))
        b,coeff,err,k,m,d=model_fit(U,W[j],v0,sh,budget,norm0,Z)
        budget_acc+=budget;acc+=err
        facs.append((b,coeff,m))
        rows+=len(coeff);bits+=(b+2)*len(coeff);bmax=max(b,bmax)
        wide=max(wide,k);khull=max(khull,d)
        p1+=d<len(X);p2+=k<d
    assert acc<=budget_acc==eps
    ans=VOL*prod(F(facs[j][1][facs[j][2][0]],1<<facs[j][0]) for j in live)
    return ans,acc,(Z,total,cap,rows,bits,wide,bmax,p1,p2,khull)

def verify_model():
    rng=Random(4131);red=0
    for j in range(100):
        n=1+j%7
        P={a for a in range(1<<n) if a.bit_count()<=3 and rng.randrange(8)==0}
        C=[{a for a in range(1<<n) if a.bit_count()<=3 and rng.randrange(12)==0}
           for _ in range(j%4)]
        l=list(range(n));rng.shuffle(l)
        e=j%5
        true=F(2)**(e-n)*sum(1-2*out(P,a) for a in range(1<<n) if not any(out(g,a) for g in C))
        obs,err,Z=model_round(list(range(n)),C,P,l,e,F(1,20))
        assert abs(obs-true)<=err<=F(1,20)
        red+=bool(Z[7]+Z[8])
    return red

def rare_physical():
    rng=Random(227)
    tests=0
    for m,r in ((1,6),(2,6),(3,6),(4,6),(5,6),(6,6),(7,7),(8,8)):
        N=1<<m;Z=1<<(m+r);M=N-1
        W=[1]*N
        W[0]+=((1<<r)-1)*N
        P={1}|{a for a in range(2,N) if a.bit_count()<=4 and rng.randrange(7)==0}
        S=[1-2*out(P,v) for v in range(N)]
        assert S[0]==1 and S[1]==-1
        b,C,err,k,L,d=model_fit([1]*N,W,S,0,F(1,20),F(1,Z),Z)
        true=F(sum(w*s for w,s in zip(W,S)),Z)
        approx=F(C[0],1<<b)
        assert k==0 and d==m and min(W)>0 and approx==1
        assert abs(true-approx)==err<=F(2)**(1-r)<=F(1,20)
        if m<=3:
            # Direct raw H4 sum after fusing the two leaves u=x+w.
            z=0
            G=(1<<r)-1
            for a in range(1<<r):
                for t in range(N):
                    f=t if a==G else 0
                    for v in range(N):
                        h=S[v]
                        for u in range(N):
                            z+=h*(1-2*((u&(v^f)).bit_count()&1))
            literal=F(z,1<<(r+2*m)) # raw 2^m / 2^(r+3m)
            assert literal==true
        tests+=1
    return tests

EXPECTED={
  6:((F(12603,262144),F(145956777,34359738368),(13,16804,8,8,1855,1855,0,F(4201,256))),
     (F(105025,2097152),F(2801793,134217728),(16804,31,1855,1855,19233,8,13,0,0,8)),
     F(25,512)),
  9:((F(207,512),F(32679828257,4398046511104),(15,2097152,10,10,11663,11123,5,F(64))),
     (F(413,1024),F(46968552915,2199023255552),(2097152,45,11663,11123,157524,10,16,0,5,10)),
     F(3309,8192)),
 12:((F(66583433,268435456),F(369553340599434723,36893488147419103232),
          (16,16776928,15,15,215103,213637,8,F(524279,8192))),
     (F(66583433,268435456),F(180204440444821,9007199254740992),
          (16776928,52,215103,213638,2890577,15,16,0,7,15)),
     F(16259,65536)),
 15:((F(1706716479,8589934592),F(34421513558017,9007199254740992),
          (17,247126368,16,16,378631,368237,9,F(7722699,65536))),
     (F(424748445,2147483648),F(12731118123215,562949953421312),
          (247126368,59,378631,368237,5305045,16,17,0,9,16)),
     F(6509,32768)),
}
if __name__=="__main__":
    import sys
    assert all(a=="--quick" for a in sys.argv[1:])
    assert check_weighted()==35
    assert verify_model()==33
    assert rare_physical()==8
    print("200 weighted model truth cases and eight true-scale rare tails: PASS",flush=True)
    for n in ((6,9) if "--quick" in sys.argv else (6,9,12,15)):
        M,t,U=family(n)
        a,v,s,V,C,R,seq,e,b,w,piv=alt_prep(n,M,t)
        start=monotonic()
        x,y,Q=weighted_round(V,C,R,seq,e,F(1,20))
        mid=monotonic()
        p,q,S=model_round(V,C,R,seq,e,F(1,20))
        stop=monotonic()
        B=exact_circuit(n,U,t)
        assert abs(x-B)<=y<=F(1,20) and abs(p-B)<=q<=F(1,20)
        assert ((x,y,Q),(p,q,S),B)==EXPECTED[n]
        print("echo",n,"fixed grid",(x,y,Q),"variable grid",(p,q,S),
              "solve seconds",round(mid-start,5),round(stop-mid,5),flush=True)
    print("output-weighted physical compression: exact PASS")
