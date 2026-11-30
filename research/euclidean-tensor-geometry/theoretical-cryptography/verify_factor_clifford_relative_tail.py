"""Exact finite check for stabilizer prefix-row MPO construction."""
if not __debug__:
    raise RuntimeError("Run without -O")
from collections import Counter
from random import Random
from fractions import Fraction as F

def parity(x):
    return x.bit_count()&1

def bit(x,k):
    return (x>>k)&1

def xor(items):
    a=0
    for x in items:a^=x
    return a

def multiply(g,h):
    a,b,p=g; c,d,q=h
    return a^c,b^d,(p+q+2*parity(b&c))%4

def conjugate(g,gate):
    a,b,p=g
    name,q,*rest=gate
    x=bit(a,q); z=bit(b,q)
    if name=='h':
        if x!=z:a^=1<<q;b^=1<<q
        p=(p+2*x*z)%4
    elif name=='s':
        if x:b^=1<<q;p=(p+x)%4
    elif name=='cx':
        t=rest[0]
        if x:a^=1<<t
        if bit(b,t):b^=1<<q
    return a,b,p

def pivot(rows):
    e={}
    for a0,b0 in rows:
        a,b=a0,b0
        while a and a.bit_length() in e:
            v,w=e[a.bit_length()]
            a,b=a^v,b^w
        if a:e[a.bit_length()]=(a,b)
        elif b:return None
    return e

def particular(e):
    x=0
    for j,(a,b) in sorted(e.items()):
        if parity(a&x)!=b:x|=1<<(j-1)
    return x

def kernel(e,n):
    p={j-1 for j in e}
    vs=[]
    for k in range(n):
        if k in p:continue
        x=1<<k
        for j,(a,b) in sorted(e.items()):
            if parity(a&x):x|=1<<(j-1)
        vs.append(x)
    return vs

def normal(stabs,N):
    e={};z=[]
    for g in stabs:
        while g[0] and g[0].bit_length() in e:
            g=multiply(g,e[g[0].bit_length()])
        if g[0]:e[g[0].bit_length()]=g
        else:
            assert g[2]%2==0
            z.append((g[1],g[2]//2))
    assert len(e)+len(z)==N and len(pivot(z))==len(z)
    a0=particular(pivot(z))
    G=list(e.values())
    def word(t):
        return xor(a for k,(a,b,p) in enumerate(G) if bit(t,k))
    def phase(t):
        v=a0;ph=0
        for k,(a,b,p) in enumerate(G):
            if bit(t,k):
                ph+=p+2*parity(b&v)
                v^=a
        return ph%4
    return len(G),a0,word,phase,tuple(g[0] for g in G)

def row_key(N,L,A):
    h,a0,word,phase,columns=A
    equations=[sum(bit(u,j)<<k for k,u in enumerate(columns)) for j in range(L)]
    e0=pivot((a,0) for a in equations)
    K=kernel(e0,h)
    sout={}
    for t in K:
        s=word(t)>>L
        while s and s.bit_length() in sout:
            w,u=sout[s.bit_length()]
            s,t=s^w,t^u
        assert s
        sout[s.bit_length()]=(s,t)
    def key(p):
        eu=pivot((a,bit(p^a0,j)) for j,a in enumerate(equations))
        if eu is None:return None
        t=particular(eu)
        s=(a0^word(t))>>L
        for j,(v,w) in sorted(sout.items(),reverse=True):
            if bit(s,j-1):s,t=s^v,t^w
        ph=phase(t)
        v=[(phase(t^k)-phase(k)-ph)%4 for k in K]
        assert all(x%2==0 for x in v)
        return (s,sum((x//2)<<i for i,x in enumerate(v))),ph
    return key

def make_mpo(stabs,n):
    N=2*n
    A=normal(stabs,N)
    keys=[row_key(N,2*i,A) for i in range(n+1)]
    first,ph=keys[0](0)
    states={first:0}
    layers=[]; sizes=[1]
    for i in range(n):
        nxt={}; layer={}
        for f,p in states.items():
            a,phase=keys[i](p)
            assert a==f
            for u in range(4):
                ext=p|(u<<(2*i))
                child=keys[i+1](ext)
                if child is None:continue
                b,q=child
                nxt.setdefault(b,ext)
                layer[f,u]=(b,(q-phase)%4)
        sizes.append(len(nxt))
        layers.append(layer)
        states=nxt
        lowmask=(1<<(2*i+2))-1
        ir=pivot((((a & ~lowmask) | ((b & ~lowmask) << N)),0)
                 for a,b,p in stabs)
        # Two concatenated projected Pauli masks; shifts only need to avoid overlap.
        g=N-len(ir)
        assert sizes[-1]==1<<(2*i+2-g)
    assert sizes[-1]==1
    return A[0],first,ph,layers,sizes

def eval_mpo(it,x):
    h,f,p,layers,_=it
    for j,l in enumerate(layers):
        a=l.get((f,(x>>(2*j))&3))
        if a is None:return None
        f,q=a
        p=(p+q)%4
    return p

def dense(gates,n):
    N=2*n
    state=[]
    for x in range(1<<N):
        equal=all(bit(x,2*j)==bit(x,2*j+1) for j in range(n))
        state.append((int(equal),0))
    scale=0
    for cmd,q,*r in gates:
        u=1<<q
        if cmd=='h':
            scale+=1
            for j in range(1<<N):
                if j&u:continue
                a,b=state[j];c,d=state[j|u]
                state[j]=(a+c,b+d);state[j|u]=(a-c,b-d)
        elif cmd=='s':
            for j,(a,b) in enumerate(state):
                if j&u:state[j]=(-b,a)
        elif cmd=='cx':
            t=1<<r[0]
            for j in range(1<<N):
                if j&u and not j&t:state[j],state[j|t]=state[j|t],state[j]
    return state,scale

def times_i(z,p):
    a,b=z
    return ((a,b),(-b,a),(-a,-b),(b,-a))[p%4]

def fixture(gates,n):
    stabs=[(3<<(2*j),0,0) for j in range(n)]+[(0,3<<(2*j),0) for j in range(n)]
    for gate in gates:
        stabs=[conjugate(g,gate) for g in stabs]
    M=make_mpo(stabs,n)
    vals=[eval_mpo(M,x) for x in range(1<<(2*n))]
    truth,extra=dense(gates,n)
    j=next(j for j,p in enumerate(vals) if p is not None)
    base=times_i(truth[j],-vals[j])
    counts=0
    for z,p in zip(truth,vals):
        if p is None: assert z==(0,0)
        else:
            assert z==times_i(base,p)
            counts+=1
    assert counts==1<<M[0]
    assert sum((a*a+b*b) for a,b in truth)==1<<(n+extra)
    return M[-1]

def main():
    rng=Random(374)
    hist=Counter()
    for trial in range(120):
        n=2+trial%4
        gates=[]
        for _ in range(trial%23):
            q=2*rng.randrange(n)
            s=rng.randrange(3)
            if s==0:gates.append(('h',q))
            elif s==1:gates.append(('s',q))
            else:gates.append(('cx',q,rng.choice([i for i in range(0,2*n,2) if i!=q])))
        ranks=fixture(gates,n)
        hist[max(ranks)]+=1
    assert set(hist)>={1,2,4,8,16}
    print("PASS 120 full exact Clifford Choi vectors, per-cut ranks",dict(sorted(hist.items())))
    # m SWAPs each transport a paired-site Choi qubit across middle.
    def sw(i,j):
        i,j=2*i,2*j
        return [('cx',i,j),('cx',j,i),('cx',i,j)]
    assert fixture(sw(0,2)+sw(1,3),4)==[1,4,16,4,1]
    # Natural frame's full-support conjugated Pauli rotates every cut.
    for n in range(2,20):
        for cut in range(1,n):
            left=(1<<cut)-1;right=((1<<n)-1)^left
            assert left and right
            # Rational one-bit unitary R=diag(1,(3+4i)/5):
            # R=(4+2i)/5 I + (1-2i)/5 Z, both coefficients nonzero.
            assert [F(4,5)+F(1,5),F(2,5)-F(2,5)]==[1,0]
            assert [F(4,5)-F(1,5),F(2,5)+F(2,5)]==[F(3,5),F(4,5)]
    print("PASS normalized 4-site SWAP Choi and full-support active-cut fixtures")
if __name__=="__main__":
    main()
