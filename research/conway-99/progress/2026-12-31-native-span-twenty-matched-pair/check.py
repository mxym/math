"""Exact checker. Arguments, if given, are the 19-label and the joint-population directories."""
import sys,runpy,json,base64,gzip,hashlib
from pathlib import Path
from itertools import combinations, combinations_with_replacement, product, permutations
from collections import Counter
from functools import reduce, lru_cache
from operator import xor
from math import gcd,comb
if not __debug__:raise RuntimeError("assertions required")
D=Path(__file__).resolve().parent
p,q=map(Path,sys.argv[1:]) if len(sys.argv)==3 else (D.parent/'2026-12-31-native-span-19-seventeen',D.parent/'2026-12-31-matched-octads-joint-population')
assert len(sys.argv) in (1,3)
assert hashlib.sha256((p/'check.py').read_bytes()).hexdigest()=='dede820f1a8483fcfd8f1e107dbff76bb33adf7632f698cf7f8b2b0b71194d30'
sys.argv=[str(p/'check.py'),str(q)]
src=runpy.run_path(str(p/'check.py'))
sig,v,off,pairs,old,trans,parity,rnk=[src[t]for t in ['sig','v','off','pairs','old','trans','parity','psd_rank']]
pop={m:k for m,k in zip(v.K,src['x']) if k}
P=tuple(tuple(sig.index(v.move(s,g))for s in sig)for g in v.group)
assert len(P)==24
for g in v.group:
    assert all(v.U[i][j]==v.U[g[i]][g[j]]for i,j in product(range(14),repeat=2))
    assert all(pop[v.move(m,g)]==c for m,c in pop.items())
def matrix(a,A):
    return [[52 if i==j else off[u][w]-33*row[j] for j,w in enumerate(a)]
            for i,(u,row) in enumerate(zip(a,A))]
def full(a,A):
    H=[r[:]+[4-9*v.at(sig[j],i) for j in a]for i,r in enumerate(v.H)]
    for i,r in enumerate(A):
        H.append(src['cross'][a[i]]+[22 if i==j else 4-9*r[j] for j in range(6)])
    return H
def packs(a,A):
    return tuple(a),tuple(sum(x<<i for i,x in enumerate(r)) for r in A)
@lru_cache(None)
def ren(a):
    best=None;used=set()
    for pi in P:
        b=tuple(pi[i]for i in a)
        test=tuple(sorted(b[:5]))+b[5:]
        if best is not None and test>best:continue
        if best!=test:best=test;used=set()
        for r in permutations(range(5)):
            if tuple(b[i] for i in r)==test[:5]:used.add(r+tuple(range(5,len(a))))
    return best,used
def canonical(a,A):
    b,f=ren(tuple(a))
    return b,min(tuple(sum(A[i][j]<<k for k,j in enumerate(p)) for i in p) for p in f)
def kernel(H):
    # Integer row operations and saturation at two. Also find an invertible principal set.
    a=[r[:] for r in H]
    n=len(a)
    rows=[[int(i==j)for j in range(n)]for i in range(n)]
    piv=[]
    for j in range(n):
        if not a[j][j]:
            assert not any(a[j]);continue
        piv.append(j)
        for i in range(j+1,n):
            u,t=a[i][j],a[j][j]
            if not u:continue
            for arr in (a,rows):arr[i]=[t*x-u*y for x,y in zip(arr[i],arr[j])]
            g=gcd(*a[i],*rows[i])
            a[i]=[x//g for x in a[i]];rows[i]=[x//g for x in rows[i]]
    B=[y for i,y in enumerate(rows)if i not in piv]
    assert len(B)==3
    while True:
        w=[sum((x&1)<<j for j,x in enumerate(y))for y in B]
        z=[0]
        for b in w:z += [b^x for x in z]
        if z.count(0)==1:break
        h=z.index(0,1)
        r=[sum(y[j]for i,y in enumerate(B) if h>>i&1) for j in range(n)]
        assert all(v%2==0 for v in r)
        B[h.bit_length()-1]=[x//2 for x in r]
    assert all(not any(v.mv(H,r))for r in B)
    return B,piv,sorted(word.bit_count()for word in z)
def adjacency(row):
    n=len(row)
    for z in range(1<<comb(n-1,2)):
        A=[[0]*n for i in range(n)]
        for b,(i,j) in enumerate(combinations(range(n-1),2)):
            A[i][j]=A[j][i]=z>>b&1
        for i in range(n-1):A[i][-1]=A[-1][i]=row[i]^(sum(A[i])&1)
        assert sum(A[-1])%2==row[-1]
        yield A
def six():
    req=set()
    for m in range(128):
        d=sum(1<<j for k,p in enumerate(pairs) if m>>k&1 for j in p)
        weights=sorted(6+(d^u).bit_count()for u in (0,255,16131,255^16131))
        if min(weights)<12:continue
        req.add((tuple(weights),old(d),tuple(parity(d&z)for z in sig)))
    assert req=={((12,12,12,16),16383,(1,)*12)}
    choices=[a for a in combinations_with_replacement(range(12),6)if reduce(xor,(sig[j]for j in a))==16383]
    reps=[a for a in choices if a==min(tuple(sorted(h[j]for j in a))for h in P)]
    assert (len(choices),len(reps))==(520,33)
    for a in reps:
        for A in adjacency([1]*6):yield a,A
def five():
    seen=set()
    for a in combinations_with_replacement(range(12),5):
        tag=reduce(xor,(sig[j]for j in a))
        if tag not in trans:continue
        for A in adjacency([trans[tag][j]for j in a]):
            S=matrix(a,A)
            if sum(map(sum,S))%8 or rnk(S)!=5:continue
            key=canonical(a,A)
            if key in seen:continue
            seen.add(key)
            for h,mask in product(range(12),range(32)):
                if parity(mask)!=trans[tag][h]:continue
                x=[mask>>i&1 for i in range(5)]
                yield a+(h,),[r+[y] for r,y in zip(A,x)]+[x+[0]]
    print('five-active prefixes up to the permitted renamings',len(seen))
def survivors(active):
    c=Counter();keep=set()
    weights=[0,8,8,12,12,12,12,12 if active==5 else 16]
    for a,A in (five() if active==5 else six()):
        c['tested']+=1
        S=matrix(a,A)
        if sum(sum(r[:active])for r in S[:active])%8:continue
        if rnk(S)!=5:continue
        c['rank5']+=1
        H=full(a,A)
        if kernel(H)[2]!=weights:continue
        keep.add(canonical(a,A)if active==5 else packs(a,A))
    print(active,c,'signed keys requiring station cuts',len(keep),flush=True)
    return keep

def inv(H,piv):
    n=len(piv)
    A=[[H[i][j]for j in piv]+[int(i==j)for j in piv]for i in piv]
    last=1
    for j in range(n):
        p=A[j][j]
        assert p>0
        for i in range(n):
            if i!=j:A[i]=[(p*x-A[i][j]*y)//last for x,y in zip(A[i],A[j])]
        last=p
    D=[r[n:]for r in A]
    assert all(sum(H[i][k]*D[t][b]for t,k in enumerate(piv))==last*(i==j)for i in piv for b,j in enumerate(piv))
    return D,last

@lru_cache(None)
def bits(m):
    return tuple(i for i in range(20)if m>>i&1)

def check_price(H,cuts,pay,gap):
    rows,piv,_=kernel(H)
    U=[[(7*x+44)//9 for x in r]for r in H]
    w=dict(pay)
    assert len(w)==len(pay) and all(type(i)==type(x)==int and x and i>=0 for i,x in pay)
    rhs=0;terms=[];score0={}
    for i,(m,u) in enumerate(pop.items()):
        score0[m]=w.get(i,0)
        rhs+=u*score0[m]
    idx=len(pop)
    for j in range(14,20):
        b=w.get(idx,0);idx+=1
        rhs+=22*b
        if b:terms.append((1<<j,b))
        for i in range(j):
            b=w.get(idx,0);idx+=1
            rhs+=U[i][j]*b
            if b:terms.append(((1<<j)|(1<<i),b))
    for i,j,k in combinations(range(20),3):
        if k>=14 and U[i][j]==U[i][k]==U[j][k]==8:
            a,b=w.get(idx,0),w.get(idx+1,0);idx+=2
            assert min(a,b)>=0
            rhs+=4*a-3*b
            if a!=b:terms.append(((1<<i)|(1<<j)|(1<<k),a-b))
    use=[]
    for k,d in cuts:
        assert 0<=k<20 and len(d)==20 and all(type(x)==int for x in d) and not d[k]
        c=w.get(idx,0);idx+=1;assert c>0
        rhs+=c*sum(d[i]*d[j]*(27*H[i][j]+H[k][i]*H[k][j]+18*(U[k][i]+U[k][j])-88)
                   for i in range(20)for j in range(20))
        use.append((1<<k,d,81*c))
    assert max(w)<idx and rhs==-gap<0
    choices={}
    for j in range(64):
        key=tuple(9*sum(d[i]for i in bits(j<<14))for d in rows)
        choices.setdefault(key,[]).append(j<<14)
    total=rejects=0
    inverse=None
    for m in pop:
        target=tuple(2*sum(d)-9*sum(d[i]for i in bits(m))for d in rows)
        for ext in choices.get(target,()):
            b=m|ext
            score=score0[m]+sum(c for mask,c in terms if b&mask==mask)
            score+=sum(c*sum(d[i]for i in bits(b))**2 for s,d,c in use if b&s)
            total+=1
            if score<0:
                if inverse is None:inverse=inv(H,piv)
                D,k=inverse
                y=[9*((b>>i)&1)-2 for i in piv]
                assert v.dot(y,v.mv(D,y))>28*k
                rejects+=1
    return total,rejects

def run():
    R={k:survivors(k)for k in (5,6)}
    assert [len(R[k])for k in (5,6)]==[117,237]
    b=base64.b64decode(b''.join((D/('p%02d.b64'%i)).read_bytes().strip()for i in range(8)),validate=True)
    data=gzip.decompress(b)
    assert hashlib.sha256(data).hexdigest()=='4d8e420e323f9ab40217af94e677a058625b0b4f4f06d4cc80860b8c812a2f92'
    trials=pays=anchors=total=rejects=0;gaps=[]
    for k,a,m,cuts,pay,gap in json.loads(data):
        A=[[(s>>j)&1 for j in range(6)]for s in m]
        assert sorted(a[:k])==a[:k] and all(A[i][i]==0 and all(A[i][j]==A[j][i]for j in range(6))for i in range(6))
        R[k].remove(packs(a,A)if k==6 else canonical(a,A))
        assert rnk(matrix(a,A))==5
        t,r=check_price(full(a,A),cuts,pay,gap)
        trials+=1;pays+=len(pay);anchors+=len(cuts);total+=t;rejects+=r;gaps.append(gap)
        if trials%50==0:print('verified',trials,flush=True)
    assert not any(R.values())
    assert (trials,pays,anchors,min(gaps))==(354,81840,58,71428287)
    print('PASS all prices',trials,pays,anchors,min(gaps),'kernel-compatible cells',total,'projection checks',rejects)
if __name__=='__main__':run()
