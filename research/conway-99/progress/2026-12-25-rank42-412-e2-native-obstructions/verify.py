"""Replay board obstructions and opposite-edge counts. Python 3.10+, no dependencies."""
import hashlib,sys
from pathlib import Path
from collections import Counter
from itertools import combinations
src=Path(__file__).resolve().parent
inp=Path(sys.argv[1])
def load(n,h):
    b=(inp/n).read_bytes()
    assert hashlib.sha256(b).hexdigest()==h,(n,'input differs from pinned enumeration')
    return [list(map(int,s.split()))for s in b.splitlines()]
raw=load('block22.in','e1cf53c4c5aee4070642ecb77ebad759d277c51661a007b22410c0550baa7482')
assert raw[0]==[147]
part={i:a for i,*a in raw[1:]}
boards=load('boards.txt','e306f4096ca9bbc8aedca7fc68054c6162c98079baf6b24862884d3c3faa8801')
assert len(boards)==5196
def matrix(i):
    k,*d=boards[i];a=part[k];C=[[0]*23 for _ in range(23)]
    for j in [0,2,11,13]:C[j][j+1]=C[j+1][j]=1
    for r in range(11):
        for c in range(11):
            b=((a[c]>>r) if r<4 else (a[11+r-4]>>c) if c<4 else (d[r-4]>>(c-4)))&1
            C[r][c+11]=C[c+11][r]=b
    return C
def dot(a,b):return sum(i*j for i,j in zip(a,b))
q=([1]*11)+([-1]*11)+[0]
shells={(0,18),(1,25),(1,27),(2,26)}
out=Counter();killed=set()
for line in (src/'witnesses.txt').read_text().splitlines():
    tag,*r=line.split();i,j,a,t,*z=map(int,r)
    assert tag=='FAIL' and i not in killed and 0<=i<5196 and len(z)==23
    C=matrix(i);xs=[0]+z[1:];ac=sum(xs);sh=(ac+4)//9
    assert a==ac-9*sh and -4<=a<=4
    # Direct physical norm, no positive definiteness or search radii assumed.
    # d_i^2=23; distinct d_i.d_j=2-7Aij.
    # q.d_i=7*q_i, sum(d_i)=-11, sum(q)=0.
    dx=sum(xs[u]*xs[v]*(23 if u==v else 2-7*C[u][v]) for u in range(23) for v in range(23))
    assert t==22*z[0]**2+14*z[0]*dot(xs,q)+dx-22*sh*ac+99*sh**2
    g=[z[0]*q[u]+3*xs[u]-dot(C[u],xs)+sh for u in range(23)]
    if j>=100:
        j-=100;assert 0<=j<23;exc=[]
        for l in [-2,-1,1,2]:
            b=a+l;sh2=(b+4)//9
            tau=t+23*l*l+2*l*(7*g[j]+2*a)-22*b*sh2+99*sh2**2
            if (abs(b-9*sh2),tau) in shells:exc.append((abs(b-9*sh2),tau))
        assert exc,i
        out[tuple(exc)]+=1
    else:
        assert j==11 and abs(a)==1 and t==23
        if a<0:g=[-v for v in g]
        assert 1 in g # excludes every native station 123
        P=[j for j,v in enumerate(g)if v==1];Q=[j for j,v in enumerate(g)if v==-1]
        assert sum(C[u][v]for u,v in combinations(P,2))>0 or sum(C[u][v]for u,v in combinations(Q,2))>1
        out['extra123']+=1
    killed.add(i)
assert len(killed)==73 and out==Counter({((1,27),):39,((2,26),):22,((1,25),):6,((0,18),):3,'extra123':3}),out
elig=set()
for i in range(5196):
    C=matrix(i);pairs=[(p,m)for p in (0,2)for m in (11,13)if not any(C[a][b]for a in (p,p+1)for b in (m,m+1))]
    assert len(pairs)<=1
    if pairs:elig.add(i)
assert len(elig)==377 and len(elig-killed)==376
print('PASS 5196; excluded',len(killed),out,'remaining',5196-len(killed),'eligible boards',len(elig),len(elig-killed))
