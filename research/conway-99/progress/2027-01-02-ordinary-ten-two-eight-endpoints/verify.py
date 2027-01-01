"""Zhang, Yongxian. Endpoint test on the ten-axis, two-peripheral, eight-square frame."""
import sys,json,tempfile,subprocess,argparse
from pathlib import Path
from itertools import product, permutations
from collections import Counter
from hashlib import sha256
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here))
from ledger import sub,bits,model

def triples(edges):
    if not edges:
        yield []
        return
    p=min(edges)
    for c in sub(255^p,1):
        v=p|c
        t=set(sub(v,2))
        if t<=edges:
            for more in triples(edges-t):yield [v]+more

def matrix(g):
    V=[[2]*10 for i in range(10)]
    it=iter(map(int,g))
    for i in range(10):
        for j in range(i):V[i][j]=V[j][i]=next(it)
    return V

def canon(S):
    deg=[sum(v>>j&1 for v in S)for j in range(8)]
    best=None
    for A,D in product(*(permutations(i for i,x in enumerate(deg)if x==d)for d in (3,4))):
        t=[sum((v>>j&1)<<i for i,j in enumerate(A+D))for v in S]
        order=sorted(range(10),key=lambda i:t[i])
        B=tuple(t[i]for i in order)
        if best is None or B<best:best=B;maps=[]
        if B==best:maps.append(order)
    return best,maps

def grams(up):
    src=up/'finite.cpp'
    assert sha256(src.read_bytes()).hexdigest()=='a4b637696e7495ded2ec59f2f070a540c131e90974d5396dbc61e1a0c526a1b1'
    missing={9,6}
    peripheral=[48,192]
    base=set(sub(255,2))-missing-set(peripheral)
    boards=[peripheral+T for T in triples(base)]
    assert len(boards)==8
    data=''.join(' '.join(map(str,b))+'\n' for b in boards)
    with tempfile.TemporaryDirectory()as tmp:
        exe=Path(tmp)/'gen'
        subprocess.run(['c++','-O3','-std=c++17',str(src),'-o',str(exe)],check=True)
        r=subprocess.run([str(exe),'10'],text=True,input=data,capture_output=True,check=True)
    assert r.stderr.split()[:5]==['total','8','0','0','calls']
    labels=[canon(b)for b in boards]
    C=Counter()
    for l in r.stdout.splitlines():
        i,g=l.split()
        assert len(g)==45 and 0<=int(i)<8
        S,L=labels[int(i)];M=matrix(g)
        h=min(''.join(str(M[u][v])for a,u in enumerate(P)for v in P[:a])for P in L)
        C[S,h]+=1
    assert len(C)==9 and len(set(S for S,g in C))==1
    print('decompositions',len(boards),'labelled Gram survivors',sum(C.values()),'normalized classes',len(C),flush=True)
    return C

def basis(M):
    # Row-reduce six independent linear combinations of the input rows to pivot columns.
    A=[a.copy()for a in M];B=[]
    for j in range(10):
        k=len(B)
        u=next((i for i in range(k,10)if A[i][j]),None)
        if u is None:continue
        A[u],A[k]=A[k],A[u]
        d=pow(A[k][j],-1,7)
        A[k]=[d*z%7 for z in A[k]]
        for i in range(10):
            if i!=k:A[i]=[(x-A[i][j]*y)%7 for x,y in zip(A[i],A[k])]
        B.append(j)
    assert len(B)==6
    return B,A[:6]

def product_masks(g):
    M=matrix(g)
    B,A=basis(M)
    # Rows A express the products corresponding to a unit profile on B.
    # Solve for the dual coordinate vectors by adjoining an identity block.
    W=[[M[i][j]for j in B]+[int(i==j)for j in B]for i in B]
    for k in range(6):
        p=next(i for i in range(k,6)if W[i][k])
        W[k],W[p]=W[p],W[k]
        inv=pow(W[k][k],-1,7)
        W[k]=[z*inv%7 for z in W[k]]
        for i in range(6):
            if i!=k:W[i]=[(a-W[i][k]*b)%7 for a,b in zip(W[i],W[k])]
    Q=[w[6:] for w in W]
    assert all(A[i][j]==sum(Q[i][k]*M[B[k]][j]for k in range(6))%7 for i in range(6)for j in range(10))
    R={}
    for t in product((0,1,2,4,6),repeat=6):
        if sum(t[i]*t[j]*Q[i][j]for i in range(6)for j in range(6))%7!=2:continue
        out=[sum(t[i]*A[i][j]for i in range(6))%7 for j in range(10)]
        if 3 in out or 5 in out:continue
        x,y=(sum((a==z)<<i for i,a in enumerate(out))for z in (4,6))
        R.setdefault(x,set()).add(y)
    return R

def candidates(B,used,g):
    R=product_masks(g)
    for v in sub(8191,4):
        hits=[(v&b).bit_count()for b in B]
        if max(hits)>2 or all(p in used for p in sub(v,2)):continue
        x,y=(sum((a==z)<<i for i,a in enumerate(hits))for z in (2,1))
        if any(u&y==0 for u in R.get(x,())):yield v

def mates(B,mask):
    if not mask:
        yield ()
        return
    low=mask&-mask
    for b in sub(mask^low,1):
        p=b|low
        if all(p&v!=p for v in B):
            for more in mates(B,mask^p):yield (p,)+more

def project(C):
    S=next(iter(C))[0];p=iter((256,512))
    B=[v|8192|(next(p) if v.bit_count()==2 else 0)for v in S]
    F={a for v in B for a in sub(v,2)}
    assert len(F)==40 and sum(not (v&8192) for v in F)==30
    M=list(mates(B,4095))
    assert len(M)==8
    U=set()
    for s,g in C:
        assert s==S
        U.update(candidates(B,F,g))
    def keep(m):
        return {v for v in U if all((v&a)!=a for a in m)}
    V=keep(M[0]);assert len(V)==107
    for m in M:
        R=keep(m);assert len(R)==107
        for a,b,c in product(range(2),repeat=3):
            P=list(range(14))
            for z,i,j in [(a,10,11),(b,0,1),(b,2,3),(b,5,6),(c,4,7)]:
                if z:P[i],P[j]=P[j],P[i]
            act=lambda v:sum(1<<P[i]for i in bits(v))
            if {act(v)for v in R}==V and {act(p)for p in F}==F:break
        else:raise AssertionError('unaccounted matching')
    print('physical mate matchings',len(M),'optional masks per matching',len(V),flush=True)
    return V,F

def check_tree(V,F):
    nx,ny,A,b=model(V,F)
    assert (nx,ny,len(b))==(572,42,456)
    stats=Counter()
    def verify(t,chosen,unused,depth):
        if type(t)==list:
            i,no,yes=t
            assert type(i)==int and 0<=i<nx+ny and i not in chosen|unused
            verify(no,chosen,unused|{i},depth+1)
            verify(yes,chosen|{i},unused,depth+1)
            return
        assert type(t)==dict
        m=[0]*(nx+ny);rhs=0
        for j,w in t.items():
            j=int(j)
            assert 0<=j<len(A) and type(w)==int and w>0
            rhs+=w*b[j]
            for i,c in A[j].items():m[i]+=w*c
        lower=sum(x if i in chosen else min(x,0)for i,x in enumerate(m)if i not in unused)
        assert lower>rhs
        stats['prices']+=1;stats['terms']+=len(t)
        stats['min_gap']=min(stats.get('min_gap',lower-rhs),lower-rhs)
        stats['depth']=max(stats['depth'],depth)
    verify(json.loads((here/'ledger-price.json').read_text()),set(),set(),0)
    print('PASS: no ten additional lines at either endpoint.',dict(stats))

if __name__=='__main__':
    if not __debug__:raise RuntimeError("enable assertions")
    p=argparse.ArgumentParser()
    p.add_argument('--up',type=Path,default=here.parent/'2027-01-02-ordinary-eleven-two-peripheral')
    a=p.parse_args()
    check_tree(*project(grams(a.up)))
