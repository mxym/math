"""An exterior label beside two disjoint matched octads. Exact Schur and integer prices."""
from itertools import combinations,product
from pathlib import Path
from math import lcm
from fractions import Fraction as F
from collections import Counter
import sys,hashlib,json
assert __debug__
base=Path(__file__).resolve().parent
D=Path(sys.argv[1]) if len(sys.argv)>1 else base.parent/'2026-12-31-native-disjoint-matched-cross'
assert hashlib.sha256((D/'verify.py').read_bytes()).hexdigest()=='1c743826a6451c09c08bb7d023be0b6515f2098d0a93f5806fa820906dbba455'
sys.path.insert(0,str(D.resolve()))
from verify import q,perms,pair,signs,rank
R=(195,165,90,60,60,90,165,195)
I=range(17)
def at(m,i):return (m>>i)&1
def move(m,p):return sum(at(m,j)<<i for i,j in enumerate(p))
def automorphisms():
    for p,r in product(perms,repeat=2):
        if all(at(R[i],j)==at(R[p[i]],r[j]) for i,j in product(range(8),repeat=2)):
            yield p+tuple(8+j for j in r)
            yield tuple(8+j for j in p)+r
def size(u,i,j):
    if i>j:return size(u,j,i)
    if i==j:return 22
    if j==16:return 1 if at(u,i) else 8
    return pair(R,i,j)
def test_matrix(H):
    # Use a full independent principal submatrix.
    G=[list(map(F,r))for r in H]
    idx=[]
    for i in I:
        assert G[i][i]>=0
        if G[i][i]==0:
            assert not any(G[i][i:])
            continue
        idx.append(i)
        for j in range(i+1,17):
            f=G[j][i]/G[i][i]
            for k in range(i+1,17):G[j][k]-=f*G[i][k]
    n=len(idx)
    G=[[F(H[i][j]) for j in idx]+[F(i==j) for j in idx] for i in idx]
    for i in range(n):
        a=G[i][i];assert a>0
        G[i]=[v/a for v in G[i]]
        for j,row in enumerate(G):
            if i!=j:G[j]=[x-row[i]*y for x,y in zip(row,G[i])]
    den=lcm(*(v.denominator for row in G for v in row[n:]))
    Z=[[int(v*den) for v in row[n:]] for row in G]
    assert all(sum(row[t]*H[k][j] for t,k in enumerate(idx))==den*(i==j)
               for i,row in zip(idx,Z) for j in idx)
    others=[i for i in I if i not in idx]
    def allowed(m):
        y=[9*at(m,k)-2 for k in idx]
        c=[sum(a*b for a,b in zip(y,row)) for row in Z]
        for i in others:
            if sum(H[i][k]*v for k,v in zip(idx,c))!=den*(9*at(m,i)-2):return False
        return sum(a*b for a,b in zip(c,y))<=28*den
    return allowed

def check(u,U,H,pack):
    ok=test_matrix(H)
    X=[m for a,b,c in product(q,q,(0,1)) if ok(m:=a|(b<<8)|(c<<16))]
    def flag(*indices):
        w=sum(1<<i for i in indices)
        return [int((z&w)==w)for z in X]
    rows=[([int(((z>>i)&255)==a)for z in X],n) for i in (0,8) for a,n in q.items()]
    rows.append((flag(16),22))
    rows.extend((flag(i,j),U[i][j]) for i,j in combinations(I,2) if i//8!=j//8)
    assert len(rows)==127
    rows+=[([-a for a in v],-b)for v,b in rows]
    for i,j,k in combinations(I,3):
        if i//8!=k//8 and U[i][j]==U[i][k]==U[j][k]==8:
            v=flag(i,j,k);rows.extend([(v,4),([-a for a in v],-3)])
    cuts,weights=pack
    for k,d in cuts:
        assert k in I and len(d)==17 and d[k]==0 and all(type(t)==int for t in d)
        b=sum(d[i]*d[j]*(27*H[i][j]+H[k][i]*H[k][j]+18*(U[k][i]+U[k][j])-88)
              for i in I for j in I)
        rows.append(([81*at(m,k)*sum(d[i] for i in I if at(m,i))**2 for m in X],b))
    acc=[0]*len(X);rhs=0
    for j,w in weights:
        assert type(w)==int and w>0 and 0<=j<len(rows)
        v,b=rows[j]
        acc=[a+w*z for a,z in zip(acc,v)];rhs+=w*b
    assert min(acc)>=0 and rhs<0,(u,min(acc),rhs)
    return len(X),len(weights),-rhs
def main():
    gp=list(automorphisms());assert len(gp)==64
    prices=json.loads((base/'prices.json').read_text())
    domain={a|(b<<8) for a,b in product(signs,repeat=2)}
    assert len(domain)==324
    counts=Counter();gaps=[]
    while domain:
        u=min(domain)
        group={move(u,p) for p in gp}
        assert group<=domain
        domain-=group
        U=[[size(u,i,j) for j in I]for i in I]
        H=[[(9*x-44)//7 for x in r]for r in U]
        if rank(H)<0:
            counts['bad']+=len(group);continue
        n,w,g=check(u,U,H,prices.pop(str(u)))
        counts['orbits']+=1;counts['terms']+=w;counts['columns']+=n;gaps.append(g)
        print(u,len(group),n,w,g)
    assert not prices and counts['bad']==24 and counts['orbits']==15
    print('PASS',counts,'minimum gap',min(gaps))
if __name__=='__main__':main()
