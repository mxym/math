from itertools import product,permutations,combinations
from collections import Counter
from math import factorial,prod
from fractions import Fraction as F
from pathlib import Path
import gzip,json,tarfile
def whole_three(meta):
    shapes=[[(0,0,0),(0,0,0),(0,0,0)],[(0,1,0),(1,0,0),(0,0,0)],[(0,1,0),(1,0,1),(0,1,0)],[(0,1,1),(1,0,1),(1,1,0)]]
    raw=meta['raw']; ids={(e[0],e[1],tuple(e[2])):i for i,e in enumerate(raw) if isinstance(e,list)}
    profiles=[]
    labels=[]
    for e in (0,1):
      for j in range(e+2):
       for k in (e,):
        sig=[(6-2*e,1,{-1:6,0:8}),(2*e,1,{1:1,-1:7,0:6}),(15-2*e,-1,{1:2,0:12}),(2+2*e,-1,{1:3,-1:1,0:10}),(37-e,0,{-1:2,0:12}),(30+6*e,0,{1:1,-1:3,0:10}),(9-5*e,0,{1:2,-1:4,0:8})]
        tri={(-1,1,1):k,(0,1,1):e-k,(-1,-1,1):j,(-1,-1,0):e+1-j,(-1,0,1):36+2*e-2*j-2*k,(0,0,1):6-4*e+2*k+j,(-1,0,0):81-4*e+k+2*j}
        tri[(0,0,0)]=231-sum(tri.values())
        profiles.append((sig,tri));labels.append((e,j,k))
    profiles.append(([(1,3,{-1:14}),(14,-1,{3:1,-1:1,0:12}),(84,0,{-1:2,0:12})],{(-1,-1,3):7,(-1,0,0):84,(0,0,0):140}))

    # W=d_p+F with F_p=-1.  Orient F so its seven positive/negative roots form shores.
    nonunit=([(1,2,{-1:10,0:4}), (3,1,{-1:6,0:8}), (6,-1,{1:2,0:12}), (4,-1,{2:1,0:13}), (6,-1,{2:1,1:1,-1:1,0:11}), (4,0,{2:1,-1:4,0:9}), (24,0,{1:1,-1:3,0:10}), (51,0,{-1:2,0:12})],{(-1,-1,2):3,(-1,0,2):4,(-1,0,1):18,(0,0,1):3,(-1,0,0):84,(0,0,0):119})
    profiles.append(nonunit)
    for sig,tri in profiles:
        assert sum(n for n,_,_ in sig)==99 and all(sum(v.values())==14 for _,_,v in sig) and sum(tri.values())==231
        deg=Counter(); tri_deg=Counter()
        for n,i,nn in sig:
            for j,vv in nn.items():deg[tuple(sorted((i,j)))]+=n*vv
        for xyz,n in tri.items():
            for i,j in combinations(xyz,2):tri_deg[i,j]+=n
        assert deg=={ij:2*num for ij,num in tri_deg.items()} or all(deg[ij]==2*tri_deg[ij]for ij in set(deg)|set(tri_deg))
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
        sums=[0]*len(profiles)
        for c in product((-1,0,1,2,3),repeat=3):
            num=[ordered(mask,c,prof) for prof in profiles]
            assert min(num)>=0, (shp,c,num)
            sums=[a+b for a,b in zip(sums,num)]
            lab=('T'+str(shp),'W',label(adj,c))
            idx=ids.get(lab)
            if idx is None:
                assert not any(num),(shp,c,num,lab);continue
            # numerator = N*Y0 + J*(Y1-Y0) + 99*station.
            one=num[labels.index((0,0,0))];E=num[labels.index((1,0,1))]-one;J=num[labels.index((0,1,0))]-one
            assert all(val==one+e*E+j*J for val,(e,j,k) in zip(num,labels))
            coeff=tuple(F(v,mass) for v in [one,E,J,14*num[-1],99*num[-2]])
            if idx in tab:assert tab[idx]==coeff,(idx,c,coeff,tab[idx]);
            tab[idx]=coeff;cold[(shp,c)]=(idx,coeff)
        assert sums==[mass]*len(profiles),(shp,sums,mass)
    return tab,cold
def load_meta(path):
    with tarfile.open(path,mode='r:gz') as t:return json.loads(gzip.decompress(t.extractfile('./shells.json.gz').read()))


if __name__=='__main__':
 import hashlib,sys
 src=Path(sys.argv[1]).read_bytes();assert hashlib.sha256(src).hexdigest()=='2b62a67564a17f9e579db401db1e7c842c5a7b08efca5f9077f3f651d602d2be';meta=load_meta(sys.argv[1]);tb,co=whole_three(meta);assert (len(tb),len(co))==(79,194);print('PASS 500 colored ordered triple sorts:',len(co),'original charge/label matches;',len(tb),'ordinary atoms in quotient')
 if '--rows' in sys.argv:print(json.dumps({k:list(map(str,v)) for k,v in sorted(tb.items())},indent=1))
