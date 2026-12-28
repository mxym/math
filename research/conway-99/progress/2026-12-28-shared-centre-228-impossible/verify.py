"""Exact certificate for the no-shared-228 theorem. Standard library.
No optimizer. Verify from the same directory as prices.b64.
"""
import base64,json,zlib
from pathlib import Path
import itertools
from collections import Counter
from functools import reduce
def mask(S):return sum(1<<j for j in S)
def pop(a):return bin(a).count('1')
def single():
    # positive rows x,p,P0,P1,O+,c0,c1,c2. Negative cols n,N0,N1,N2,O-,m0,m1,m2.
    # N0,N1 belong to the product two cross field; N2 to the product one cross field.
    # likewise P0 is from the product two partner, P1 from product one.
    R=[mask((1,2,3,5)),mask((0,5,6,7))]
    possible=[tuple(mask(q)|h for q in itertools.combinations(range(1,8),4-h)) for h in (0,1)]
    sols=[]; compressed=set()
    colswap=lambda m,i,j: ((m^(1<<i)^(1<<j)) if (m>>i&1)!=(m>>j&1) else m)
    def dfs(r,c):
        if len(r)==8:
            sols.append(r)
            # Permute the three private positive singleton labels and two
            # noncap negatives. Do not permute N0,N1 across distinct parents here.
            a=tuple(r[:5]+sorted(r[5:]))
            b=[colswap(v,6,7) for v in r];b=tuple(b[:5]+sorted(b[5:]))
            compressed.add(min(a,b));return
        for new in possible[int(len(r)>=5)]:
            if any(pop(new&v)>2 for v in r):continue
            nc=[v|(((new>>j)&1)<<len(r)) for j,v in enumerate(c)]
            if any(pop(v)>4 or pop(v)+(7-len(r))<4 for v in nc):continue
            if any(pop(i&j)>2 for i,j in itertools.combinations(nc,2)):continue
            dfs(r+[new],nc)
    dfs(R,[mask(i for i in range(2) if R[i]>>j&1) for j in range(8)])
    return sols,sorted(compressed)

raw,can=single()
if (len(raw),len(can))!=(6480,540):raise ValueError('single-parent inventory')
def key(i,j):return (i,j) if i<j else (j,i)
def setk(D,i,j,v):
    if i==j:return
    e=key(i,j);assert e not in D or D[e]==v,(e,D[e],v);D[e]=v
names=['x','y','z']+[f'P{i}{j}' for i in range(2) for j in range(2)]+[f'N{i}{j}{n}' for i in range(2) for j in range(2) for n in range(2 if i==j else 1)]+[f'o{k}{i}' for k in 'fh' for i in range(2)]+[f'{k}{i}{sg}{v}' for k in 'fh' for i in range(2) for sg in 'pm' for v in range(3)]+['ayz','bx0','bx1','bx2','bx3']
M=len(names);assert M==46
idx=names.index
def shore(k,i):
    p,n=('y','z') if k=='f' else ('z','y')
    ij=lambda j:str(i)+str(j) if k=='f' else str(j)+str(i)
    us=['x',p,'P'+ij(i),'P'+ij(1-i),'o'+k+str(i)]+[f'{k}{i}p{b}' for b in range(3)]
    vs=[n,'N'+ij(i)+'0','N'+ij(i)+'1','N'+ij(1-i)+'0','o'+k+str(1-i)]+[f'{k}{i}m{b}' for b in range(3)]
    return list(map(idx,us)),list(map(idx,vs))
sh=[shore(k,i) for k in 'fh' for i in range(2)]
def restrictions(mother):
    allowed=[[can[r] for r in ids] for ids in mother]
    known={};fs=[]
    for (u,v),pool in zip(sh,allowed):
        f={p:1 for p in u};f.update({p:-1 for p in v});fs.append(f)
        for side in [u,v]:
            for a,b in itertools.combinations(side,2):setk(known,a,b,0)
        for a in range(8):
            for b in range(8):
                bb={r[a]>>b&1 for r in pool}
                if len(bb)==1:setk(known,u[a],v[b],bb.pop())
    H=[{t for t in names if t.startswith('N') or t.endswith('m0') or t.startswith('bx')},
       {'z','ayz'}|{t for t in names if t.startswith(('f0m','f1m','h0p','h1p'))},
       {'y','ayz'}|{t for t in names if t.startswith(('f0p','f1p','h0m','h1m'))}]
    for i,nn in enumerate(H):
        assert len(nn)==14
        for j,l in enumerate(names):setk(known,i,j,int(l in nn))
    return allowed,known,fs

def price(a,b,cert):
    pools=[range(a,b),range(540),range(540),range(540)]
    try: allowed,known,fs=restrictions(pools)
    except AssertionError as e:
        if cert!='conflict' or not e.args or not isinstance(e.args[0],tuple) or len(e.args[0])!=3:raise
        return None
    if cert=='conflict':raise ValueError('absent asserted conflict')
    H=[set(j for j in range(M) if i!=j and known.get(key(i,j))==1) for i in range(M)]
    if [len(h) for h in H[:3]]!=[14]*3:raise ValueError('incomplete hub')
    rows=[]
    def put(terms,L,U):rows.append((terms,L,U))
    for i in range(M):
        put([(key(i,j),1) for j in range(M) if i!=j],0,14)
        for f in fs:put([(key(i,j),c) for j,c in f.items() if i!=j],-4*f.get(i,0),-4*f.get(i,0))
        for j in range(M):
            if i!=j:put([(key(i,h),1) for h in H[j] if h!=i]+[(key(i,j),1)],2 if j<3 else None,2)
    for i,j in itertools.product(range(2),repeat=2):
        v=idx(f'P{i}{j}'); p={h for h in H[0] if fs[i].get(h)==-1};q={h for h in H[0] if fs[2+j].get(h)==-1}
        if p&q!={idx(f'N{i}{j}{m}') for m in range(2 if i==j else 1)}:raise ValueError('negative stock')
        put([(key(v,h),1) for h in p|q],0,2)
    signed=[(l,1,U) for l,L,U in rows]+[(l,-1,-L) for l,L,U in rows if L is not None]
    coef=Counter();high=0
    for n,k in cert:
        if type(k)!=int or not(k>0 and 0<=n<len(signed)):raise ValueError('nonpositive or unknown row')
        term,sg,B=signed[n];high+=B*k
        for e,v in term:coef[e]+=v*sg*k
    low=sum(x*known[e] if e in known else min(x,0) for e,x in coef.items())
    if low<=high:raise ValueError('certificate did not separate')
    return low-high
def main(blob):
    data=json.loads(zlib.decompress(base64.b64decode(blob)))
    left=set(range(540));margin=[]
    for a,b,cert in data:
        if not(0<=a<b<=540):raise ValueError('range')
        margin.append(price(a,b,cert));left.difference_update(range(a,b))
    if left or len(data)!=44:raise ValueError('uncovered first-parent boards')
    print('PASS: 6480 labelled boards -> 540 canonical; 44 domains cover 540/540, other parents unrestricted.')
    print('Strict integer margins:',dict(Counter(margin)))
if __name__=='__main__':
    main(Path(__file__).with_name('prices.b64').read_text().strip())
