"""Exact exclusion of all 43-axis selections at station rank 42 (stdlib only)."""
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
                d=43-a-b-c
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

def table(n):
    B=matrix(n); D=det(B)
    adj=[[(-1)**(i+j)*det([r[:i]+r[i+1:] for k,r in enumerate(B) if k!=j])
          for j in I] for i in I]
    R=[mul(C,row) for row in adj]
    assert R==list(zip(*R))
    for i in I:
        assert mul(B,R[i])==tuple(D*w for w in C[i])
    V=[]
    for s in product(*(range(-b,b+1) for b in n)):
        p=mul(R,s)
        first=sum(map(abs,s))
        last=sum(b-((b-k)%2) for b,k in zip(n,s))
        z=(56-9*first)*D+9*dot(s,p)
        for m in range(first,last+1,2):
            if z<0:break
            if z%49==0 and isqrt(z)**2==z:
                for t in sorted({isqrt(z),-isqrt(z)}):
                    V.append((s,m,t,p))
            z-=18*D
    adjmask=[]
    for j,(s,m,t,p) in enumerate(V):
        ne=0
        for k,(u,l,f,q) in enumerate(V):
            ok=(t*f-9*dot(s,q)-2*D)%(9*D)==0
            if j==k: assert ok
            elif ok:ne |= 1<<k
        adjmask.append(ne)
    return D,V,adjmask

def test(n,bank):
    D,V,E=table(n)
    J=[j for j in I if n[j]]+[4]
    pairs=list(combinations_with_replacement(J,2))
    rhs=[99,43*16]+[0]*len(J)
    for i,j in pairs:
        if j<4: rhs.append(2*C[i][j]*n[i]*n[j]+14*n[i]*(i==j))
        else: rhs.append(126*D if i==4 else 0)
    cols=[]
    for s,m,t,p in V:
        v=s+(t,)
        cols.append([1,m]+[v[i] for i in J]+[v[i]*v[j] for i,j in pairs])
    good=set()
    for coeff in bank:
        assert all(type(i)==type(k)==int and 0<=i<len(rhs) for i,k in coeff)
        def value(row):return sum(k*row[i] for i,k in coeff)
        assert value(rhs)<0
        good.add(sum(1<<i for i,v in enumerate(cols) if value(v)>=0))
    # Exhaustive binary cover; a subproblem is an allowed set of types.
    # Each node either passes one price on that entire set or splits on
    # membership of a type, excluding it or retaining only its neighbors.
    seen=set()
    def prove(S):
        if S in seen or not S:return
        seen.add(S)
        if any(not (S & ~g) for g in good): return
        v=min((i for i in range(len(E)) if S>>i&1), key=lambda i:(E[i]&S).bit_count())
        assert (S & ~(E[v]|1<<v)), ('unpriced clique',n,S)
        prove(S & ~(1<<v))
        prove(S & (E[v]|1<<v))
    prove((1<<len(V))-1)
    return len(V),len(good),len(seen)

def run():
    packet=json.loads(Path(__file__).with_name('prices.json').read_text())
    a=cases()
    assert len(a)==len(packet)==32 and a=={tuple(n) for n,b in packet}
    totals=Counter()
    for n,b in packet:
        v,g,w=test(tuple(n),b)
        totals.update(cases=1, nonempty=int(v>0), types=v, covers=g, nodes=w)
    print('PASS: rank 42, no 43 ordinary axes.',dict(totals))
if __name__=='__main__':run()

