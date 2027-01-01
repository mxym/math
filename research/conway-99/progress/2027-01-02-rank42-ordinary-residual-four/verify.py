"""Exact exclusion of all 40-axis selections at station rank 42 (stdlib only)."""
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
                d=40-a-b-c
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

def lifts(D,x,y):
    s,m,z,p=x
    t,l,w,q=y
    bound=isqrt(z*w)
    k=min(m,l)
    c=2*D+9*dot(s,q)
    # T entry indexed by k' = row dot + twice the edge indicator.
    for j in range(min(k+2,(c+bound)//(9*D)),max(-k,-((bound-c)//(9*D)))-1,-1):
        v=c-9*D*j
        assert -bound<=v<=bound
        yield v

def price(pr,anchors,cands,n,D,stat):
    m=len(anchors)
    J=[i for i in I if n[i]]+list(range(4,4+m))
    pairs=list(combinations_with_replacement(J,2))
    def col(row):
        r,*vs=row
        u=r[0]+tuple(vs)
        return [1,r[1]]+[u[i] for i in J]+[u[i]*u[j] for i,j in pairs]
    rhs=[99,16*40]+[0]*len(J)
    for i,j in pairs:
        if j<4: rhs.append(2*C[i][j]*n[i]*n[j]+14*n[i]*(i==j))
        elif i<4: rhs.append(0)
        else: rhs.append(126*D*anchors[i-4][1+j-4])
    for a in anchors: rhs=[i-j for i,j in zip(rhs,col(a))]
    assert pr and all(type(i)==type(j)==int and 0<=i<len(rhs) for i,j in pr)
    def val(row): return sum(row[i]*v for i,v in pr)
    assert val(rhs)<0
    for t in cands:
        assert val(col(t))>=0
        stat['columns'+str(m)]+=1
    stat['terms']+=len(pr)
    stat['prices'+str(m)]+=1

def verify(n,D,x,V,cert,stat):
    z=x[2]
    pairs=[(y,a) for y in V if not y[2] or y[2]>=z for a in lifts(D,x,y)]
    alive=dict(enumerate(pairs))
    sub,end=cert
    if sub:stat['second']+=1
    for j,(children,last) in sub:
        assert type(j)==int and j in alive
        y,a=alive[j]
        w=y[2]
        opts=[]
        for t,b in alive.values():
            u=t[2]
            for c in lifts(D,y,t):
                delta=z*w*u+2*a*b*c-z*c*c-w*b*b-u*a*a
                if delta>=0:opts.append((t,b,c))
        live2=dict(enumerate(opts))
        if children:stat['third']+=1
        for k,pr in children:
            assert type(k)==int and k in live2
            t,b,c=live2[k]
            u=t[2]
            fixed=[(x,z,a,b),(y,a,w,c),(t,b,c,u)]
            # Expansion against the adjugate of the fixed 3 by 3 block.
            aa=w*u-c*c; bb=z*u-b*b; cc=z*w-a*a
            ab=b*c-a*u; ac=a*c-b*w; bc=a*b-z*c
            dd=z*aa+a*ab+b*ac
            assert dd>=0
            def choices():
                for p,e,f in live2.values():
                    base=dd*p[2]-aa*e*e-bb*f*f-2*ab*e*f
                    cross=2*(ac*e+bc*f)
                    for g in lifts(D,t,p):
                        det4=base-g*(cross+g*cc)
                        if det4<0:continue
                        volume=isqrt(D*det4)
                        if volume*volume==D*det4 and 27*2**18*volume%(7*D*D)==0:
                            yield (p,e,f,g)
            price(pr,fixed,choices(),n,D,stat)
            del live2[k]
        price(last,[(x,z,a),(y,a,w)],live2.values(),n,D,stat)
        del alive[j]
    price(end,[(x,z)],alive.values(),n,D,stat)

def check_case(n,bank,stat):
    D,V=rows(n)
    zero=[s for s,m,z,p in V if not z]
    bound=99
    if zero:
        assert tuple(n)==(29,11,0,0) and all(abs(s[0])>=8 for s in zero)
        bound-=(2*n[0]**2+14*n[0])//64
        assert bound==67
    choices=[x for x in V if 0<bound*x[2]<=504*D
             and x[0]>=tuple(-i for i in x[0]) and (n[2] or x[0][1]>=0)]
    assert len(choices)==len(bank)
    for v,c in zip(choices,bank):verify(n,D,v,V,c,stat)
    stat['cases']+=1
    print(n,len(choices),flush=True)

def run():
    import hashlib,gzip,base64
    stat=Counter()
    blob=''.join(f.read_text().strip()for f in sorted(Path(__file__).parent.glob('p-*.b64')))
    packed=base64.b64decode(blob,validate=True)
    assert hashlib.sha256(packed).hexdigest()=='82b5d5a1f73c5e2179571ae8c90ed0625256c0f91c5f070bf58106bb26fe03b8'
    packet=json.loads(gzip.decompress(packed))
    case_set=cases()
    assert len(case_set)==len(packet)==37 and case_set=={tuple(n)for n,bank in packet}
    for n,bank in packet:check_case(n,bank,stat)
    print("PASS: rank 42, no 40 ordinary axes.",dict(stat))
if __name__=='__main__':run()
