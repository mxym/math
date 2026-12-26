from itertools import product,permutations,combinations
from collections import Counter
from math import factorial,prod
from fractions import Fraction as F
from pathlib import Path
import gzip,json,tarfile
def native_three(meta):
    shapes=[[(0,0,0),(0,0,0),(0,0,0)],[(0,1,0),(1,0,0),(0,0,0)],[(0,1,0),(1,0,1),(0,1,0)],[(0,1,1),(1,0,1),(1,1,0)]]
    raw=meta['raw']; ids={(e[0],e[1],tuple(e[2])):i for i,e in enumerate(raw) if isinstance(e,list)}
    profiles=[]
    for j in (0,1):
        sig=[(6,1,{-1:6,0:8}),(15,-1,{1:2,0:12}),(2,-1,{1:3,-1:1,0:10}),(37,0,{-1:2,0:12}),(30,0,{1:1,-1:3,0:10}),(9,0,{1:2,-1:4,0:8})]
        tri={(-1,-1,1):j,(-1,-1,0):1-j,(-1,0,1):36-2*j,(0,0,1):6+j,(-1,0,0):81+2*j,(0,0,0):107-j}
        profiles.append((sig,tri))
    profiles.append(([(1,3,{-1:14}),(14,-1,{3:1,-1:1,0:12}),(84,0,{-1:2,0:12})],{(-1,-1,3):7,(-1,0,0):84,(0,0,0):140}))
    def ordered(mask,cols,profile):
        sig,tri=profile; colors=Counter()
        for n,t,v in sig:colors[t]+=n
        allE=((0,1),(0,2),(1,2))
        def required(bits):
            req=[e for i,e in enumerate(allE) if (bits>>i)&1];w=len(req)
            if w==3:
                return tri.get(tuple(sorted(cols)),0)*prod(factorial(n) for n in Counter(cols).values())
            if w==2:
                p=next(iter(set(req[0]) & set(req[1])));a,b=(cols[i] for i in range(3) if i!=p)
                return sum(n*v.get(a,0)*(v.get(b,0)-(a==b)) for n,t,v in sig if t==cols[p])
            if w==1:
                a,b=req[0];c=3-a-b
                return sum(n*v.get(cols[b],0) for n,t,v in sig if t==cols[a])*(colors[cols[c]]-(cols[c]==cols[a])-(cols[c]==cols[b]))
            return prod(colors[x]-cols[:i].count(x) for i,x in enumerate(cols))
        return sum((-1)**((bits^mask).bit_count())*required(bits) for bits in range(8) if (bits&mask)==mask)
    def solve(mat,rhs):
        m=[list(map(F,r))+[F(v)] for r,v in zip(mat,rhs)];n=len(m)
        for i in range(n):
            t=next(j for j in range(i,n) if m[j][i]);m[t],m[i]=m[i],m[t]
            m[i]=[val/m[i][i] for val in m[i]]
            for j in range(n):
                if i!=j:
                    c=m[j][i];m[j]=[a-c*b for a,b in zip(m[j],m[i])]
        return [x[-1] for x in m]
    def label(adj,k):
        aut=[p for p in permutations(range(3)) if all(adj[i][j]==adj[p[i]][p[j]] for i in range(3) for j in range(3))]
        mat=[[1,1,1,-9]]+[[3 if i==j else -adj[i][j] for j in range(3)]+[1] for i in range(3)]
        cand=[]
        for p in aut:
            for sign in [-1,1]:
                a=sign;k1=[sign*k[i] for i in p];*ns,h=[-(c.numerator//c.denominator) for c in solve(mat,[a,*k1])]
                A=a+sum(ns); dt=23*sum(x*x for x in ns)+2*sum(x*(7*j+2*a) for x,j in zip(ns,k1))+2*sum(ns[i]*ns[j]*(2-7*adj[i][j]) for i,j in combinations(range(3),2))
                out=[A-9*h,23+dt-22*A*h+99*h*h]+[k1[i]+3*ns[i]-sum(adj[i][j]*ns[j] for j in range(3))+h for i in range(3)]
                cand.append(tuple(out))
        return min(cand)
    tab={};cold={}
    for shp,adj in enumerate(shapes):
        mask=sum(adj[i][j]<<a for a,(i,j) in enumerate(((0,1),(0,2),(1,2))))
        mass=[6*98406,2*49896,2*8316,6*231][shp]
        sums=[0,0,0]
        for c in product((-1,0,1,3),repeat=3):
            num=[ordered(mask,c,prof) for prof in profiles]
            assert min(num)>=0, (shp,c,num)
            sums=[a+b for a,b in zip(sums,num)]
            lab=('T'+str(shp),'C',label(adj,c))
            idx=ids.get(lab)
            if idx is None:
                assert not any(num),(shp,c,num,lab);continue
            # numerator = N*Y0 + J*(Y1-Y0) + 99*station.
            coeff=tuple(F(v,mass) for v in [num[0],num[1]-num[0],99*num[2]])
            if idx in tab:assert tab[idx]==coeff,(idx,c,coeff,tab[idx])
            tab[idx]=coeff;cold[(shp,c)]=(idx,coeff)
        assert sums==[mass]*3,(shp,sums,mass)
    return tab,cold
def load_meta(path):
    with tarfile.open(path,mode='r:gz') as t:return json.loads(gzip.decompress(t.extractfile('./shells.json.gz').read()))

if __name__=='__main__':
    import hashlib,sys
    src=Path(sys.argv[1]).read_bytes()
    assert hashlib.sha256(src).hexdigest()=='2b62a67564a17f9e579db401db1e7c842c5a7b08efca5f9077f3f651d602d2be'
    tab,cold=native_three(load_meta(sys.argv[1]))
    assert (len(tab),len(cold))==(56,118)
    print('PASS original rank-38 native triples: 256 colored ordered shape queries; 118 present, 56 distinct native atom identities; four adjacency shapes and all three source mass totals exact.')
    if '--rows' in sys.argv:print(json.dumps({k:list(map(str,values)) for k,values in sorted(tab.items())},indent=1))
