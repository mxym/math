"""Rank 38 star incidences; integer verification only."""
from pathlib import Path
from hashlib import sha256
from math import comb
from collections import Counter
from functools import lru_cache
import sys,json
if not __debug__:raise RuntimeError("enable assertions")
here=Path(__file__).resolve().parent
prior=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else here.parent/"2027-01-02-ordinary-no-uniform-four-edge"
s=(prior/"port.py").read_bytes()
assert sha256(s).hexdigest()=="e5b07cf5ad055694371e0641ca1c7395dc1271922f20cdb8b9fc45daa1a05fe4"
source=s.decode()
assert source.count("key=(t,y)")==1
ns={}
exec(source.replace("key=(t,y)","key=(t,y,s,c)"),ns)
stock=ns["port"]()
assert len(stock)==1632
def local(k,j,m):
    for v in range(2):
        if (2*j if v else k-2*j)==0:continue
        room=k-1-v
        for t,y,d,c in stock:
            if t>m or t>12 or (t>=12 and y):continue
            z=sum(i*(4-i)*c[i] for i in range(1,6))
            if z<9 and (t,y)!=(1,1):continue
            if t==12 and (z<24 or c[5]):continue
            if d+y>room or (c[5] and room<11):continue
            def pairs(r):return comb(r,2)-max(0,r-(k-j-1))
            if 3*t>pairs(d+y) or 3*t-2*y>pairs(d):continue
            yield v,t,y,d,c,z
def cap(i,k,j,m):
    bad=max(0,i-(k-j))
    a=4*(comb(i,2)-bad)+i//2
    b=comb(i,3)-bad*max(0,i-2)
    return min(4*m,m+a,(3*m+a)//2,(6*m+a)//3,2*m+b,(8*m+b)//3)
def limits(k,j,m):
    for i in range(k+1):
        b=comb(i,2)-max(0,i-(k-j))
        yield cap(i,k,j,m),min(2*m,m+4*b+i//2),min(2*m,m+b)
def fixed(k,j,m,lift,rows,part,h):
    rhs=[k,2*j,4*m,2*m]+([h]if part else [])
    ne=len(rhs)
    rhs.append(lift)
    for arr in zip(*limits(k,j,m)):
        for p in range(1,15):rhs.append(max(c-i*p for i,c in enumerate(arr)))
    rhs.append(168-4*m-2*(comb(14-k,2)-(7-k+j)))
    rhs.append(2)
    if part:
        rhs.extend([0]*126)
        rhs.extend([cap(i,k,j,m)for i in (h,k-h)])
        rhs.extend([m+comb(i,2)for i in (h,k-h)])
        rhs.extend([m+4*comb(i,2)+i//2 for i in (h,k-h)])
    return ne,rhs
@lru_cache(None)
def color_counts(labels):
    u=[0]
    for d in labels:u+=[v+d for v in u]
    return u[1:-1]
def col(r,k,part,h):
    v,t,y,d,c,z=r
    F=[1,v,t,y]
    if part:
        L,q=part
        mark=int((t,y,t-y,c[4],sum(c[3:]),d+y)[L]>=q)
        F.append(mark)
    F.append(z)
    F.extend(max(0,z-p)for z in (t,t-y,y)for p in range(1,15))
    F.extend([d,int(t>=12)])
    if part:
        a=color_counts((y,*c[1:],k-1-y-d))
        F.extend(mark*r-min(r,h-mark)for r in a)
        F.extend(i*f for i in (t,y,t-y)for f in (mark,1-mark))
    return F
def required():
    capm=(0,0,0,0,1,0,3,6,8,11,15,19,23,23,23)
    for k in range(4,15):
        for j in range(max(0,k-7),k//2+1):
            for m in range(1,capm[k]+1):
                if (93*m-18*k)//13>=6*m:
                    yield k,j,m
def check(k,j,m,goal,proof,stats):
    lift=6*m
    rows=list(local(k,j,m))
    if proof[0]=="plain":
        part=None;bank=[[None,proof[1]]]
    else:
        L,q,bank=proof;part=(L,q)
        assert sorted(h for h,p in bank)==list(range(k+1))
    for h,p in bank:
        ne,b=fixed(k,j,m,lift,rows,part,h)
        assert all(type(i)==type(w)==int and 0<=i<len(b) and (i<ne or w>=0) for i,w in p)
        def dot(a):
            assert len(a)==len(b)
            return sum(a[i]*w for i,w in p)
        assert dot(b)<0
        for r in rows:assert dot(col(r,k,part,h))>=0
        stats["prices"]+=1;stats["terms"]+=len(p);stats["columns"]+=len(rows)
    stats["states"]+=1
def main():
    bank=json.loads((here/"prices.json").read_bytes())
    assert sorted((k,j,m)for k,j,m,g,p in bank)==sorted(required())
    st=Counter();gmax=max(g for k,j,m,g,p in bank)
    assert gmax==138
    for k,j,m,goal,cert in bank:
        assert 138==goal==gmax
        check(k,j,m,goal,cert,st)
    print('PASS: P < 6m for nonempty stars;',dict(st))
if __name__=="__main__":main()
