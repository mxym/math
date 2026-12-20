"""Check all 9,000 nonzero binary stripe triples; no orbit quotient."""
from collections import Counter
from functools import lru_cache
from itertools import product
from pathlib import Path
from runpy import run_path

BASE=run_path(str(Path(__file__).resolve().parent.parent/'2026-12-20-parallel-root-binary-pair-sieve'/'binary-twin-pair-sieve.py'))
RANK=BASE['rank']
COORD=BASE['PRISMS']
Q=tuple(tuple(2 if s==t else 4 for t in range(3)) for s in range(3))

def lift(cols):
    value=[0]*16
    for x in range(1,16):
        b=x&-x
        value[x]=value[x^b]^cols[b.bit_length()-1]
    P=[[None for j in range(5)] for i in range(5)]
    for i,j in product(range(5),repeat=2):
        N=tuple(tuple((value[a]&b).bit_count()%2 for b in COORD[j]) for a in COORD[i])
        if any(x for row in N for x in row):
            assert tuple(map(sum,N))==(2,2,2)
            assert tuple(map(sum,zip(*N)))==(2,2,2)
            P[i][j]=N
    while any(z is None for row in P for z in row):
        progress=False
        for is_col in (False,True):
            for i in range(5):
                seq=[P[j][i] if is_col else P[i][j] for j in range(5)]
                unknown=[j for j,x in enumerate(seq) if x is None]
                if len(unknown)!=1:
                    continue
                j,=unknown
                N=tuple(tuple(Q[s][t]-sum(z[s][t] for z in seq if z is not None) for t in range(3)) for s in range(3))
                assert all(z in (0,2) for row in N for z in row)
                assert tuple(map(sum,N))==tuple(map(sum,zip(*N)))==(2,2,2)
                if is_col:
                    P[j][i]=N
                else:
                    P[i][j]=N
                progress=True
        assert progress
    for i,s,t in product(range(5),range(3),range(3)):
        assert sum(P[i][j][s][t] for j in range(5))==sum(P[j][i][s][t] for j in range(5))==Q[s][t]
    return tuple(tuple(P[i//3][j//3][i%3][j%3] for j in range(15)) for i in range(15))

def transpose(M):
    return tuple(zip(*M))

def orient_matrix(M,rev):
    return transpose(M) if rev else M

@lru_cache(None)
def system(X,Y):
    k=0
    def words(M):
        nonlocal k
        out=[]
        for i in range(5):
            r=[]
            for z in range(15):
                a,b=(p for p in range(3) for _ in range(M[3*i+p][z]))
                v=0
                if a!=b:
                    v=1<<k
                    k+=1
                r.append((a,b,v))
            out.append(r)
        return out
    x,y=words(X),words(Y)
    rows=[]
    for w in (x,y):
        for z,c in product(range(15),range(3)):
            m=0
            t=int(c==z%3)
            for i in range(5):
                a,b,v=w[i][z]
                t^=int(a==c)
                if (a==c)!=(b==c):
                    m^=v
            rows.append((m,t,-1,-1))
    for i,j in product(range(5),repeat=2):
        ms=[0]*9
        rhs=[0]*9
        for z in range(15):
            a,b,v=x[i][z]
            c,d,w=y[j][z]
            rhs[3*a+c]^=1
            rhs[3*b+d]^=1
            if v and w:
                for e,f in product((a,b),(c,d)):
                    ms[3*e+f]^=v^w
        for p,q in product(range(3),repeat=2):
            rows.append((ms[3*p+q],rhs[3*p+q],3*i+p,3*j+q))
    return tuple(rows)

def admits(D,X,Y):
    P={}
    for m,b,i,j in system(X,Y):
        if i!=-1:
            b^=D[i][j]&1
        while m:
            k=m&-m
            v=P.get(k)
            if v is None:
                P[k]=(m,b)
                break
            m^=v[0]
            b^=v[1]
        if not m and b:
            return False
    return True

if __name__=='__main__':
    codes=[(f,r) for f,r in BASE['check']() if r]
    mat={f:lift(f) for f,r in codes}
    counts=Counter()
    failed=[0,0,0]
    for (ab,a),(ac,b),(bc,c) in product(codes,repeat=3):
        abt,act,bct=(BASE['transpose'](f) for f in (ab,ac,bc))
        A=tuple((x<<4)|(y<<8) for x,y in zip(ab,ac))
        B=tuple(x|(y<<8) for x,y in zip(abt,bc))
        C=tuple(x|(y<<4) for x,y in zip(act,bct))
        if min(RANK(T,12) for T in (A,B,C))!=4 or RANK(A+B+C,12)!=8:
            continue
        counts[tuple(sorted((a,b,c)))]+=1
        X,Y,Z=(mat[f] for f in (ab,ac,bc))
        for j,args in enumerate(((X,Y,Z),(Y,X,transpose(Z)),(Z,transpose(X),transpose(Y)))):
            if not admits(*args):
                failed[j]+=1
                break
        else:
            raise AssertionError('Unexpected signed-parity survivor')
    assert counts=={(2,2,4):6000,(2,4,4):3000}
    assert failed==[8000,1000,0],failed
    print('No signed-parity survivors in',sum(failed),'marked triples; first failures:',failed)
