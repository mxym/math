"""Zhang, Yongxian. The ten-axis, three-peripheral, eight-square case."""
import sys,json,tempfile,subprocess,argparse
from pathlib import Path
from itertools import product, permutations
from collections import Counter, defaultdict
from hashlib import sha256
here=Path(__file__).resolve().parent

def matrix(g):
    V=[[2]*10 for i in range(10)]
    it=iter(map(int,g))
    for i in range(10):
        for j in range(i):V[i][j]=V[j][i]=next(it)
    return V


def canon(S):
    C=[[i for i in range(8) if sum(v>>i&1 for v in S)==d] for d in range(1,5)]
    best=None
    for sets in product(*(permutations(s) for s in C)):
        order0=sum(sets,())
        t=[sum((v>>j&1)<<i for i,j in enumerate(order0)) for v in S]
        order=sorted(range(10),key=lambda i:t[i])
        B=tuple(t[i]for i in order)
        if best is None or B<best:best=B;maps=[]
        if B==best:maps.append(order)
    return best,maps

def grams(a):
    files={'edgegraphs':(a.gen,'6e7aba8fb37325b84d8902f60bbcf88bf7357db4cafd3ddf8474a94eebb7a3ff'),
           'parts':(a.gen,'e520ced85f384a60acb3a992b1ad5afe57a5499ee36c5bcce397cbe859accd7d'),
           'finite':(a.up,'a4b637696e7495ded2ec59f2f070a540c131e90974d5396dbc61e1a0c526a1b1')}
    with tempfile.TemporaryDirectory()as tmp:
        def run(n,*args,data=None):
            return subprocess.run([str(Path(tmp)/n),*map(str,args)],input=data,text=True,capture_output=True,check=True)
        for n,(d,h) in files.items():
            src=d/(n+'.cpp')
            assert sha256(src.read_bytes()).hexdigest()==h
            subprocess.run(['c++','-std=c++17','-O3',str(src),'-o',str(Path(tmp)/n)],check=True)
        graphs=run('edgegraphs',8,7,0,4).stdout
        b=run('parts',8,3,data=graphs)
        assert b.stderr.strip()=='graphs 11 assignments 144 designs 328'
        boards=[tuple(map(int,s.split())) for s in b.stdout.splitlines()]
        assert len(boards)==328
        r=run('finite',10,data=b.stdout)
        assert r.stderr.split()[:5]==['total','328','0','0','calls']
    labels={};C=defaultdict(set)
    for l in r.stdout.splitlines():
        i,g=l.split()
        assert len(g)==45 and 0<=int(i)<328
        board=boards[int(i)]
        if board not in labels:labels[board]=canon(board)
        S,L=labels[board];M=matrix(g)
        h=min(''.join(str(M[u][v])for a,u in enumerate(P)for v in P[:a])for P in L)
        C[S].add(h)
    assert len(labels)==36 and len(r.stdout.splitlines())==1848 and len(C)==2
    print('decompositions',len(boards),'surviving boards',len(labels),'labelled matrices',len(r.stdout.splitlines()),flush=True)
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
    assert len(B) in (5,6)
    return B,A[:len(B)]

def product_masks(g):
    M=matrix(g)
    B,A=basis(M)
    r=len(B)
    determinant=1
    # Rows A express the products corresponding to a unit profile on B.
    # Solve for the dual coordinate vectors by adjoining an identity block.
    W=[[M[i][j]for j in B]+[int(i==j)for j in B]for i in B]
    for k in range(r):
        p=next(i for i in range(k,r)if W[i][k])
        if p!=k:determinant=-determinant
        W[k],W[p]=W[p],W[k]
        determinant=determinant*W[k][k]%7
        inv=pow(W[k][k],-1,7)
        W[k]=[z*inv%7 for z in W[k]]
        for i in range(r):
            if i!=k:W[i]=[(a-W[i][k]*b)%7 for a,b in zip(W[i],W[k])]
    Q=[w[r:] for w in W]
    assert all(A[i][j]==sum(Q[i][k]*M[B[k]][j]for k in range(r))%7 for i in range(r)for j in range(10))
    R={}
    for t in product((0,1,2,4,6),repeat=r):
        d=(2-sum(t[i]*t[j]*Q[i][j]for i in range(r)for j in range(r)))%7
        if r==6 and d:continue
        if r==5 and d*determinant%7 not in (0,1,2,4):continue
        out=[sum(t[i]*A[i][j]for i in range(r))%7 for j in range(10)]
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


def check(a):
    src=(a.old/'ledger.py').read_bytes()
    assert sha256(src).hexdigest()=='3eb195b21d8f34ab4c22b0f8c5712ac1317703e2971d767fd59e902483853d91'
    ns={};exec(src,ns)
    global sub
    sub=ns['sub']
    C=grams(a)
    bank=json.loads((here/'prices.json').read_text())
    assert len(bank)==32
    n=terms=0;gaps=[];ranks=Counter()
    for typ,(S,L) in enumerate(sorted(C.items())):
        p=iter((256,512,1024))
        B=[v|8192|(next(p) if v.bit_count()==2 else 0) for v in S]
        F={s for v in B for s in sub(v,2)}
        assert len(F)==41
        M=list(mates(B,4095))
        assert len(M)==(8,24)[typ]
        U=set()
        for g in L:
            ranks[len(basis(matrix(g))[0])]+=1
            U.update(candidates(B,F,g))
        assert len(U)==(336,256)[typ]
        print(typ,'label blocks',S,'grams',len(L),'union',len(U),'matchings',len(M),flush=True)
        for m in M:
            V={v for v in U if all(v&p!=p for p in m)}
            nx,ny,A,b=ns['model'](V,F)
            b[:2]=[-12,9]
            price=bank[n];n+=1
            w=[0]*(nx+ny);rhs=0
            for j,u in price.items():
                j=int(j)
                assert type(u)==int and u>0 and 0<=j<len(A)
                terms+=1;rhs+=b[j]*u
                for i,t in A[j].items():w[i]+=u*t
            assert rhs<0 and min(w)>=0
            gaps.append(-rhs)
    assert n==32 and ranks=={5:3,6:42}
    print('PASS: both endpoint loads at most 21.',n,'prices',terms,'terms','gap',min(gaps))

if __name__=='__main__':
    if not __debug__:raise RuntimeError("enable assertions")
    p=argparse.ArgumentParser()
    for key,name in [('gen','ordinary-coedge-cap-thirteen'),('up','ordinary-eleven-two-peripheral'),('old','ordinary-ten-two-eight-endpoints')]:
        p.add_argument('--'+key,type=Path,default=here.parent/('2027-01-02-'+name))
    check(p.parse_args())
