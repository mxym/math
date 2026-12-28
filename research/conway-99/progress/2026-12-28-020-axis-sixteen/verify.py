"""Exact integer check: at most eight matched 020 invoices when its shores are independent.
The inequalities price only physically necessary 79-site marginals, not motifs inferred
from an actual candidate graph. Requires the adjacent prices.b64 file.
"""
import base64,json,zlib
from pathlib import Path
from itertools import combinations,permutations,product
from functools import reduce
from collections import Counter,defaultdict
def pc(x):return bin(x).count('1')
def mask(v):return sum(1<<i for i in v)
def enc(s):return sum(x<<(len(s)*i) for i,x in enumerate(s))
def small(n):
    E=list(combinations(range(n),2));P=list(permutations(range(n)))
    done=set();res=[]
    for S in range(1<<len(E)):
        if S in done:continue
        G=[0]*n
        for k,(i,j) in enumerate(E):
            if S>>k&1:G[i]|=1<<j;G[j]|=1<<i
        res.append(tuple(G))
        for pp in P:
            done.add(mask(k for k,(i,j) in enumerate(E) if G[pp[i]]>>pp[j]&1))
    return res
def boards():
  for a in small(4):
    for b in small(5):
      if sum(map(pc,b))-sum(map(pc,a))!=8:continue
      rows=[3-pc(i) for i in a];cols=[4-pc(i) for i in b]
      if min(rows+cols)<0:continue
      choices=[list(combinations(range(5),n)) for n in rows]
      for C in product(*choices):
        if [sum(j in row for row in C) for j in range(5)]!=cols:continue
        G=[30]+[(a[i]<<1)|1|(mask(C[i])<<5) for i in range(4)]+[(b[j]<<5)|mask(i+1 for i in range(4) if j in C[i]) for j in range(5)]
        if all(pc(x&y)<=2 for x,y in combinations(G,2)):yield G

from functools import lru_cache
@lru_cache(None)
def aut(g):
 n=len(g);return [p for p in permutations(range(n)) if all(((g[i]>>j)&1)==((g[p[i]]>>p[j])&1) for i,j in combinations(range(n),2))]
def rootcanon(G,X):
 a=tuple((G[i+1]>>1)&15 for i in range(4));b=tuple(G[j+5]>>5 for j in range(5))
 xa=mask(X)
 pats=(tuple((G[i+1]>>5) for i in range(4)))
 # produce orbits under automorphisms of the two already chosen internal graphs
 return a,b,min((tuple(mask(j for j in range(5) if pats[p[i]]>>q[j]&1) for i in range(4)),mask(j for j in range(5) if xa>>(5+q[j])&1)) for p in aut(a) for q in aut(b))


@lru_cache(None)
def normalized(G,root):
    def ren(C):
        ed=list(combinations(range(len(C)),2))
        return min(permutations(C),key=lambda p:mask(t for t,(a,b) in enumerate(ed) if G[p[a]]>>p[b]&1))
    near=[i for i in range(10) if G[root]>>i&1]
    far=[i for i in range(10) if i!=root and not G[root]>>i&1]
    perm=(root,)+ren(near)+ren(far)
    H=tuple(mask(j for j in range(10) if G[perm[i]]>>perm[j]&1) for i in range(10))
    return H,perm
@lru_cache(None)
def key_at(G,i,X):
    H,p=normalized(G,i)
    return rootcanon(H,[j for j in range(10) if p[j] in X])
@lru_cache(None)
def outer(G):
    M={h:[] for h in range(11)}
    for p in range(1024):
        if all(pc(G[i]&G[j])<=1 for i,j in combinations(range(10),2) if p>>i&1 and p>>j&1):M[pc(p)].append(p)
    return [(p,q) for L in M.values() for p in L for q in L if all(pc(G[i]&q)+(p>>i&1)<=2 and pc(G[i]&p)+(q>>i&1)<=2 for i in range(10))]
pair20=list(combinations(range(20),2))
def check_price(G,X,price):
    x=mask(X);y=1022^G[0]^x
    s=[(y>>j&1)-(x>>j&1) for j in range(10)]
    goal=[79]+[10]*20+[2-pc(G[i%10]&G[j%10]) if i//10==j//10 else 2-(G[i%10]>>(j%10)&1) for i,j in pair20]+[-2]+[-4*s[i%10]-sum(s[j] for j in range(10) if G[i%10]>>j&1) for i in range(20)]
    assert all(0<=k<len(goal) and type(v)==int for k,v in price)
    gap=-sum(value*goal[k] for k,value in price)
    assert gap>0
    for p,q in outer(G):
        m=p|(q<<10);bits=[m>>i&1 for i in range(20)]
        base=[1]+bits+[bits[i]*bits[j] for i,j in pair20]
        c=sum(value*base[k] for k,value in price if k<len(base))
        dd=sum(value*(1 if k==len(base) else bits[k-len(base)-1]) for k,value in price if k>=len(base))
        bp,bm=bool(p&1 or q&y),bool(q&1 or p&x)
        hp,hm=bool(p&1 or q&x),bool(q&1 or p&y)
        # At any exterior point sum of its two source entries is delta = A_q-A_p.
        # The ordering by the two positive-shore negative remotes
        # rules out a (+1,-1) opposition but leaves (-1,+1) unrestricted.
        for u,v in product((-1,0,1),repeat=2):
            if (u,v)==(1,-1) or u+v!=(q&1)-(p&1):continue
            if (u==1 and bp) or (u==-1 and bm) or (v==1 and hp) or (v==-1 and hm):continue
            assert c+dd*(u-v)>=0
    return gap
def turns(G,choices,I):
    ans=[]
    for t in combinations(I,3):
        if any(G[i]>>j&1 for i,j in combinations(t,2)):continue
        ans.append(sum(sum(j in choices[i] for j in t if j!=i)==1 for i in t))
    return ans
def main(data):
    cases=json.loads(zlib.decompress(base64.b64decode(data)))
    catalog=list(map(tuple,boards()))
    assert len(catalog)==208
    rootkeys={rootcanon(G,X) for G in catalog for X in combinations(range(5,10),2)}
    assert len(rootkeys)==112
    bad=set();gaps=[]
    for G,X,p in cases:
        G=tuple(G);k=rootcanon(G,X)
        assert k in rootkeys and k not in bad and G in catalog
        gaps.append(check_price(G,X,p));bad.add(k)
    assert len(bad)==105
    survivors=rootkeys-bad; hist=Counter();tested=0; fullviol=[]
    for G in catalog:
        opt={}
        for i in range(10):
            far=tuple(j for j in range(10) if j!=i and not G[i]>>j&1)
            opt[i]=[X for X in combinations(far,2) if key_at(G,i,X) in survivors]
        hist[sum(not X for X in opt.values())]+=1
        for missing in [-1]+list(range(10)):
            I=[i for i in range(10) if i!=missing]
            for sel in product(*(opt[i] for i in I)):
                tested+=1;U=turns(G,dict(zip(I,sel)),I)
                assert 2 in U # the short neutral-24 witness excludes exactly two turns
                if missing==-1:fullviol.append(tuple(sorted(Counter(U).items())))
    assert hist==Counter({5:64,10:56,6:46,4:40,0:2}) and tested==22 and fullviol==[((2,10),)]*2
    print('PASS: 208 marked physical matrices, 112 decorations, 105 exact separating prices, seven unpriced. Minimum positive price gap',min(gaps))
    print('Two final matrices; all 22 full or one-omission assignments contain a forbidden two-turn triangle.')
if __name__=='__main__':
    main(Path(__file__).with_name('prices.b64').read_text())
