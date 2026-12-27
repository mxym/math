
from collections import defaultdict
from functools import lru_cache
from math import comb
from itertools import combinations_with_replacement
@lru_cache(None)
def states(n):
 V=set()
 for z in combinations_with_replacement(range(6),n):
  m=n-z.count(0);S=sum(z)
  if not m or any(i>=m for i in z if i):continue
  P=sum(min(i,m-1-i)for i in z if i);W=sum(i*(5-i)for i in z)
  for x in range(n-m+1):
   if (S+x)%3:continue
   r=(S+x)//3
   if not r or x>r or r>17 or 3*r-2*x>comb(m,2)-max(0,m-6):continue
   if P<3*(r-x) or W<max(0,13-r)*(r-x)+max(0,9-r)*x:continue
   V.add((r,x,m,*[sum(a>=i for a in z)for i in(2,3,4,5)]))
 return sorted(V)

def panels(ns):
    ns=list(ns);P=[]
    def rec(minB):
        a=next((i for i,v in enumerate(ns) if v),None)
        if a is None:
            yield tuple(P);return
        ns[a]-=1
        for b in range(max(a,minB),len(ns)):
            if not ns[b]:continue
            ns[b]-=1;P.append((a,b))
            yield from rec(b if ns[a] else 0)
            P.pop();ns[b]+=1
        ns[a]+=1
    yield from rec(0)

from fractions import Fraction
from math import gcd,lcm
import sys,json,base64,gzip
K=24
def model(h,j,ds,P=None):
    # All columns of an exact Ax=b, x>=0 system, identified only by their INTEGER entries.
    # Finite thresholds ordered 4,3,5,2; 0-based stage records may have no thresholds yet.
    slack=[];nterm=P is not None
    if not nterm:
        nc=['n','eta','r','x']+[('level',s)for s in ds]
        B=[h,2*j,4*K,2*K]+list(ds.values()); vs=set()
        for eta in (0,1):
            if eta==0 and h==2*j or eta==1 and not j:continue
            for r,x,m,*bs in states(h-1-eta):
                cs=[bs[s-2]for s in ds]
                if any(c>max(0,b-1)for c,b in zip(cs,ds.values())):continue
                vs.add((1,eta,r,x,*[int(c!=0)for c in cs],m,m+2*max(0,14-h-(1-eta)-x)))
        slack=[len(B),len(B)+1];B+=limits(h,j)
        return withslack(B,vs,slack)
    # Pairing all seven p-link mate pairs by the maximal label count at each tip.
    from itertools import combinations_with_replacement
    from collections import Counter
    ht=[14,h]+[ds[t]for t in range(2,6)]+[0]
    ns=[ht[a]-ht[a+1]for a in range(6)]
    mc=Counter(P);cats=tuple(a for a in range(1,6)if ns[a])
    N=Counter((a,b)for e in P for a,b in (e,e[::-1])if a)
    R={('tip',a,b):n for (a,b),n in sorted(N.items())}
    R.update({('r',):4*K,('x',):2*K})
    R.update({('deg',a,t):0 for a in cats for t in range(a+1)})
    ab=list(combinations_with_replacement(cats,2))
    ne=len(R)
    for a,b in ab:R['pair',a,b]=(ns[a]*ns[b]if a!=b else comb(ns[a],2))-mc[a,b]
    R['m',],R['blank',]=limits(h,j);R['bad',]=-1
    ids={name:i for i,name in enumerate(R)};B=list(R.values());vs=set()
    def add(v):
        l=[0]*len(B)
        for t,w in v.items():l[ids[t]]=w
        vs.add(tuple(l))
    for a,b in sorted(N):
        eta=int(b>0)
        for r,x,m,*bs in states(h-1-eta):
            dv=[m,*bs,0]
            if any(dv[a:]) or not dv[a-1]:continue
            if any(dv[t-1]>ht[t]-1-int(b>=t)for t in range(1,a+1)):continue
            deg=[x,*[dv[t-1]-dv[t]for t in range(1,a+1)]]
            good=(a,r,x,m,deg)in [(3,6,6,4,[6,0,0,4]),(4,10,2,8,[2,0,0,4,4])]
            vv={('tip',a,b):1,('r',):r,('x',):x,('m',):m,('blank',):m+2*max(0,14-h-(1-eta)-x),('bad',):-int(not good)}
            vv.update({('deg',a,t):-num for t,num in enumerate(deg)})
            add(vv)
    for a,b in ab:
        for t in range(min(a,b)+1):
            v={('pair',a,b):1,('deg',a,t):1,('deg',b,t):1}
            if a==b:v['deg',a,t]=2
            add(v)
    return withslack(B,vs,range(ne,len(R)))

def limits(h,j):
    inactive_nonedges=comb(14-h,2)-(7-h+j)
    return [2*(comb(h,2)-j-K),2*(84-2*K-inactive_nonedges)]

def withslack(B,V,I):
    for i in I:
        b=[0]*len(B);b[i]=1;V.add(tuple(b))
    return B,sorted(V)

def make(B,V):
    import numpy as np
    from scipy.optimize import linprog
    from scipy.sparse import csc_matrix,hstack
    B=np.array(B,dtype=int);V=np.array(V,dtype=int)
    A=csc_matrix(V)
    z=linprog(np.ones(2*len(B)),A_ub=hstack([-A,A]),b_ub=np.zeros(len(V)),A_eq=[np.r_[B,-B]],b_eq=[-1],bounds=(0,None),method='highs')
    if not z.success:
        if z.status!=2:raise ValueError(z.message)
        return None
    w=z.x[:len(B)]-z.x[len(B):]
    for lim in (1000,1000000,100000000):
        f=[Fraction(float(i)).limit_denominator(lim)for i in w]
        d=lcm(*(x.denominator for x in f));y=[int(x*d)for x in f]
        Z=gcd(*y);y=[v//Z for v in y]
        if valid(B.tolist(),V.tolist(),y):return y
    raise ValueError(('numerical support requires exact solve',w))
def valid(B,V,y):
    return len(y)==len(B) and all(isinstance(z,int)for z in y) and sum(a*b for a,b in zip(B,y))<0 and all(sum(a*b for a,b in zip(col,y))>=0 for col in V)
gen='--make'in sys.argv
if gen: rec={}
else:
 from pathlib import Path
 rec=json.loads(gzip.decompress(base64.b64decode(Path(sys.argv[1]).read_bytes())))
seen=set();nrows=[0]*6;live=[0]*5;fin=0
def dead(h,j,ds,P,stage):
    key=json.dumps([h,j,list(ds.items()),P],separators=(',',':'));B,V=model(h,j,ds,P);nrows[stage]+=1
    if gen:
        y=make(B,V)
        if y is None:return False
        rec[key]=y
    else:
        if key not in rec:return False
        y=rec[key]
    assert valid(B,V,y),key
    seen.add(key);return True
def walk(h,j,ds,i):
    global fin
    if dead(h,j,ds,None,i):return
    live[i]+=1
    if i==4:
        ht=[14,h]+[ds[t] for t in range(2,6)]+[0];n=[ht[t]-ht[t+1]for t in range(6)]
        P=[pp for pp in panels(n)if sum(a>0 and b>0 for a,b in pp)==j]
        assert P
        for pp in P:
            assert dead(h,j,ds,pp,5),(h,j,ds,pp)
            fin+=1
        return
    t=(4,3,5,2)[i];lo=max([0]+[v for s,v in ds.items()if s>t]);hi=min([h]+[v for s,v in ds.items()if s<t])
    for ht in range(lo,hi+1):
        if ht==1:continue # Any nonempty physical simple edge graph has >=2 nonisolated vertices
        walk(h,j,{**ds,t:ht},i+1)
for h in range(10,15):
 for j in range(h-7,h//2+1):walk(h,j,{},0)
assert set(rec)==seen
print("PASS graph systems",nrows,"surviving internal nodes",live,"final marked systems",fin,"integer prices",len(rec),flush=True)

assert nrows==[9,51,45,39,43,40] and live==[4,7,5,8,3] and fin==40 and len(rec)==200
# Once every active tip is one of the two regular types:
sol=[(l,b) for l in range(15) for b in range(15) if l*6+b*10==4*K and l*6+b*2==2*K]
assert sol==[(6,6)]
# Six large tips joined on fourfold edges form K6 minus a perfect matching.
# There are eight triangles, while each of the twelve large-outer incidences gives one distinct triangle.
from itertools import combinations
match={(0,1),(2,3),(4,5)}
tri=[t for t in combinations(range(6),3) if all(e not in match for e in combinations(t,2))]
assert len(tri)==8<6*2
assert 99*23//16==142
print("PASS six small, six large; 12 distinct triangles required, only 8 available; no228 k<=23 D<=142.")

if gen:print("B64",base64.b64encode(gzip.compress(json.dumps(rec,separators=(',',':'),sort_keys=True).encode(),mtime=0)).decode(),flush=True)
