"""Exact exclusion of all 42-axis selections at station rank 42 (stdlib only)."""
from itertools import product,combinations_with_replacement
from math import isqrt
from pathlib import Path
from collections import Counter
import json
if not __debug__:
    raise RuntimeError("Assertions must be enabled")

C=((1,0,2,2),(0,1,2,-2),(2,2,1,0),(2,-2,0,1))
I=range(4)

def det(B):
    if not B: return 1
    return sum((-1)**j * w * det([r[:j]+r[j+1:] for r in B[1:]])
               for j,w in enumerate(B[0]) if w)

def matrix(n):
    return [[7*(i==j)+C[i][j]*n[j] for j in I] for i in I]

def cases():
    # Equivalent bucket orders: signed coordinate permutations of the square.
    ans=set()
    for a in range(32):
        for b in range(min(31,a)+1):
            for c in range(a+1):
                d=42-a-b-c
                if not (0<=d<=c and (a,b)>=(c,d)): continue
                n=(a,b,c,d)
                B=matrix(n)
                m=[]
                for k in range(1,16):
                    J=[i for i in I if k>>i&1]
                    m.append(det([[B[i][j] for j in J] for i in J]))
                if min(m)<0: continue
                assert m[-1]>0
                ans.add(n)
    return ans

def dot(u,v): return sum(a*b for a,b in zip(u,v))
def mul(A,v): return tuple(dot(row,v) for row in A)

def rows(n):
    B=matrix(n); D=det(B)
    adj=[[(-1)**(i+j)*det([r[:i]+r[i+1:] for k,r in enumerate(B) if k!=j])
          for j in I] for i in I]
    R=[mul(C,row) for row in adj]
    assert R==list(zip(*R))
    for i in I: assert mul(B,R[i])==tuple(D*w for w in C[i])
    V=[]
    for s in product(*(range(-b,b+1) for b in n)):
        p=mul(R,s)
        lo=sum(map(abs,s)); hi=sum(b-((b-k)%2) for b,k in zip(n,s))
        for m in range(lo,hi+1,2):
            z=(56-9*m)*D+9*dot(s,p)
            if z<0:break
            V.append((s,m,z,p))
    return D,V

def allowed(D,x,y,a):
    s,m,z,p=x
    r,l,w,q=y
    k,res=divmod(2*D+9*dot(s,q)-a,9*D)
    if res or not -min(m,l)<=k<=min(m,l)+2: return False
    delta=z*w-a*a
    if delta<0:return False
    f=isqrt(D*delta)
    return f*f==D*delta and 3*(2**20)*f%(7*D)==0

def lift(D,x,V,both):
    s,m,z,p=x
    for y in V:
        r,l,w,q=y
        if 0<w<z: continue
        u=2*D+9*dot(p,r)
        h=isqrt(z*w)
        # Arithmetic progression for a in [-h,h].
        for a in range(-h+(u+h)%(9*D),h+1,9*D):
            if not allowed(D,x,y,a): continue
            f=isqrt(D*(z*w-a*a))
            yield y,a,f
            if both and f:yield y,a,-f

def compatible(D,x,U):
    J=[];w=x[2]*D
    for j,(u,a,f) in enumerate(U):
        ne=0
        for i,(v,b,g) in enumerate(U[:j]):
            c,res=divmod(D*a*b+f*g,w)
            if res==0 and allowed(D,u,v,c):
                J[i]|=1<<j;ne|=1<<i
        J.append(ne)
    return J

def verify(n,D,x,V,cert,stats):
    both=isinstance(cert,dict)
    U=list(lift(D,x,V,both))
    ix=[i for i in I if n[i]]+([4,5] if both else [4])
    pairs=list(combinations_with_replacement(ix,2))
    def col(y,a,f):
        s,m,_,_=y
        v=s+(a,f)
        return [1,m]+[v[i] for i in ix]+[v[i]*v[j] for i,j in pairs]
    fixed=col(x,x[2],0)
    target=[99,16*42]+[0]*len(ix)
    for i,j in pairs:
        if j<4:target.append(2*C[i][j]*n[i]*n[j]+14*n[i]*(i==j))
        elif i!=j:target.append(0)
        else:target.append(126*x[2]*D**(j-3))
    b=[v-w for v,w in zip(target,fixed)]
    cols=[col(y,a,f)for y,a,f in U]
    def price(t):
        assert all(type(i)==type(j)==int and 0<=i<len(b)for i,j in t)
        def val(c): return sum(c[i]*j for i,j in t)
        assert val(b)<0
        return sum(1<<i for i,c in enumerate(cols)if val(c)>=0)
    full=(1<<len(cols))-1
    if not both:
        assert price(cert)==full
        stats['simple']+=1
        return
    assert set(cert)=={'cover'}
    adj=compatible(D,x,U)
    tests=[price(c)for c in cert['cover']]
    seen=set()
    def prove(S):
        if S==0 or S in seen:return
        seen.add(S)
        if any(S & ~k==0 for k in tests):return
        j=min((i for i in range(len(U))if S>>i&1),key=lambda i:(adj[i]&S).bit_count())
        with_j=S&(adj[j]|(1<<j))
        assert with_j!=S
        prove(with_j)
        prove(S^(1<<j))
    prove(full)
    stats['signed']+=1
    stats['prices']+=len(tests)
    stats['sets']+=len(seen)

def run():
    stats=Counter()
    packet=json.loads(Path(__file__).with_name('prices.json').read_text())
    caseset=cases()
    assert len(caseset)==len(packet)==34 and caseset=={tuple(n)for n,bank in packet}
    for n,bank in packet:
        D,V=rows(n)
        Z=[s for s,m,z,p in V if not z]
        bound=99
        if Z:
            assert n==[29,13,0,0]
            assert all(abs(s[0])>=8 for s in Z)
            bound-= (2*n[0]**2+14*n[0])//64
            assert bound==67
        choices=[x for x in V if 0<bound*x[2]<=252*D and x[0]>=tuple(-i for i in x[0])]
        assert len(choices)==len(bank)
        for v,c in zip(choices,bank):verify(n,D,v,V,c,stats)
        stats['cases']+=1
        print(n,len(choices),flush=True)
    print('PASS: rank 42, no 42 ordinary axes.',dict(stats))
if __name__=='__main__':run()

