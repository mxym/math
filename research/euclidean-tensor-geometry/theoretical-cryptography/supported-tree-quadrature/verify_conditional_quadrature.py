#!/usr/bin/env python3
"""Small exact cell-by-cell verifier, two states, rank loss, and W_2/W_4."""
from fractions import Fraction as F
from itertools import product, combinations_with_replacement
from math import prod, isqrt, comb
from functools import lru_cache

def add(xs):
    assert xs
    return tuple(map(sum, zip(*xs)))
def scale(a,x): return tuple(a*t for t in x)
def sub(x,y): return tuple(a-b for a,b in zip(x,y))
def dot(x,y): return sum(a*b for a,b in zip(x,y))
def features(x,p):
    return tuple(prod(v, start=F(1)) for a in range(p+1)
                 for v in combinations_with_replacement(x,a))
def pivots(A):
    a=[list(map(F,r)) for r in A]
    j=0; cols=[]
    if not a: return a,cols
    for k in range(len(a[0])):
        i=next((i for i in range(j,len(a)) if a[i][k]),None)
        if i is None: continue
        a[j],a[i]=a[i],a[j]
        a[j]=[u/a[j][k] for u in a[j]]
        for i,r in enumerate(a):
            if i!=j and r[k]: a[i]=[u-r[k]*v for u,v in zip(r,a[j])]
        cols.append(k); j+=1
        if j==len(a): break
    return a,cols

def moments(packet,rows,p):
    return add([scale(w,features(tuple(dot(r,x) for r in rows),p))
                for x,w,_ in packet])
def prune(packet,rows,p):
    initial=moments(packet,rows,p); removals=0
    feats=[features(tuple(dot(r,x) for r in rows),p) for x,w,_ in packet]
    while True:
        kmax=min(len(packet),len(feats[0])+1)
        a,cols=pivots(list(zip(*feats[:kmax])))
        if len(cols)==len(packet): break
        k=next(k for k in range(kmax) if k not in cols)
        u=[F(0)]*kmax; u[k]=F(1)
        for j,c in enumerate(cols): u[c]=-a[j][k]
        assert sum(u)==0 and min(u)<0
        t=min(item[1]/v for item,v in zip(packet,u) if v>0)
        nxt=[]; newfeats=[]
        for idx,((x,w,tag),feat) in enumerate(zip(packet,feats)):
            a=w-t*u[idx] if idx<kmax else w
            assert a>=0
            if a: nxt.append((x,a,tag)); newfeats.append(feat)
        packet,feats=nxt,newfeats
        removals+=1
    assert moments(packet,rows,p)==initial
    return packet,removals

ARITY={0:(),1:(),2:(0,1),3:(),4:(),5:(3,4),6:(2,5)}
D={t:(2 if t==6 else 3) for t in ARITY}
RULES={}
for t in (0,1,3,4):
    for s in range(2):
        RULES[t,s]=[((),F(i+1,7+i), (F((i//3)*(1+t)+s)+F(i*(1+s),10**5),
                      F(1),F((19+t)*(i-6),3))) for i in range(4)]
for t in (2,5):
    for s in range(2):
        RULES[t,s]=[((s,j),F(j+1,5),(t,j)) for j in range(2)]
RULES[6,0]=[((j,1-j),F(1+j,7),(6,j)) for j in range(2)]

def rule(t,label,*x):
    if not x: return label
    (a,b,c),(d,e,f)=x; _,j=label
    if t==6:
        return (a*e+b*d+a*d/7+j*b*e, a*e-b*d+F(j,3)*b*e)
    return (a*e+b*d+F(j+t,11)*a*d+j*b*e, b*e, c*f+c*e)

@lru_cache(None)
def inside(t,s):
    ans=[]
    for k,(ss,w,z) in enumerate(RULES[t,s]):
        for pair in product(*(inside(c,v) for c,v in zip(ARITY[t],ss))):
            ans.append((rule(t,z,*(x for x,u,r in pair)),
                        w*prod(u for x,u,r in pair),
                        (k,*(r for x,u,r in pair))))
    return ans

def eye(n): return tuple(tuple(F(i==j) for i in range(n)) for j in range(n))
def mat_apply(a,x): return tuple(dot(r,x) for r in a)
def transpose(a): return tuple(zip(*a))
def exterior():
    # Aggregate identical complete outside maps, preserving exact masses.
    out={(6,0):{eye(2): F(1)}}
    for t in reversed(tuple(ARITY)):
        for (v,s),cur in list(out.items()):
            if t!=v or not ARITY[t]: continue
            for ss,w,label in RULES[t,s]:
                for j,(c,sc) in enumerate(zip(ARITY[t],ss)):
                    sib=1-j; inp=inside(ARITY[t][sib],ss[sib])
                    dest=out.setdefault((c,sc),{})
                    for y,wy,_ in inp:
                        fn=lambda x:rule(t,label,x,y) if j==0 else rule(t,label,y,x)
                        a=[fn(e) for e in eye(D[c])]
                        for ext,vw in cur.items():
                            comp=transpose(tuple(mat_apply(ext,x) for x in a))
                            dest[comp]=dest.get(comp,F(0))+wy*vw*w
    return out
OUT=exterior()
ROOT=inside(6,0); MASS=sum(w for x,w,r in ROOT)
MEAN=scale(1/MASS,add([scale(w,x) for x,w,r in ROOT]))

def compact_rows(t,s):
    a=tuple(dict.fromkeys(row for ext in OUT[t,s] for row in ext))
    vertices=tuple(dict.fromkeys(x for x,w,r in inside(t,s)))
    basis=[vertices[k] for k in pivots(tuple(zip(*vertices)))[1]]
    signed=[tuple(dot(row,x) for row in a) for x in basis]
    select=tuple(a[k] for k in pivots(signed)[1])
    canon,active=pivots(select)
    return tuple(tuple(r) for r in canon[:len(active)])
ROWS={key:compact_rows(*key) for key in OUT}
assert set(map(len,ROWS.values()))=={2}
assert any(D[t]>len(rows) for (t,s),rows in ROWS.items())
def normpow(x,q): return dot(x,x)**(q//2)
def extension(t,s,q):
    a=OUT[t,s]; wa=sum(a.values())
    if t==6:
        return lambda x,point:normpow(sub(x,MEAN) if point else x,q)
    coeff=[F(0)]*(q+1)
    for c,w in a.items():
        u,v,_=transpose(c)
        z=sub(v,MEAN)
        poly=(dot(z,z),2*dot(u,z),dot(u,u))
        if q==2:
            for i,b in enumerate(poly): coeff[i]+=w*b/wa
        else:
            for i,b in enumerate(poly):
                for j,d in enumerate(poly): coeff[i+j]+=w*b*d/wa
    for test in (F(-3,2),F(0),F(15,7)):
        x=(test,F(1),F(-16))
        assert sum(d*test**k for k,d in enumerate(coeff))==sum(
            w*normpow(sub(mat_apply(c,x),MEAN),q) for c,w in a.items())/wa
    @lru_cache(None)
    def norm(x,point):
        assert x[1]==point
        return (sum(d*x[0]**k for k,d in enumerate(coeff)) if point
                else coeff[-1]*x[0]**q)
    return norm

def bucket(vertices, norm, q, tau):
    groups=[]; guide={}
    for m,(x,w,packs) in enumerate(vertices):
        a=norm(x,True)
        if not a: key=None
        else:
            j=(a.numerator.bit_length()-a.denominator.bit_length())//q
            while a<F(2)**(j*q): j-=1
            while a>=F(2)**((j+1)*q): j+=1
            key=j
        possible=guide.setdefault(key,[])
        for seed,g in possible:
            if key is None or norm(sub(x,seed),False)<=(tau*F(2)**key)**q:
                groups[g].append(m); break
        else:
            possible.append((x,len(groups))); groups.append([m])
    return groups

def solve(q,p,epsilon):
    pools={}; which={}; removed=0; cells_total=0; cert=0; centered=0
    peak_packet=0
    tau=epsilon/(4*q*(1+isqrt(len(ARITY)-1)))
    for t in ARITY:
        for (v,s),rows in ROWS.items():
            if v!=t: continue
            cand=[]; keys=[]
            for k,(ss,w,z) in enumerate(RULES[t,s]):
                for js in product(*(range(len(pools[c,cs]))
                                    for c,cs in zip(ARITY[t],ss))):
                    child=[pools[c,cs][j] for c,cs,j in zip(ARITY[t],ss,js)]
                    x=rule(t,z,*(a for a,b,c in child))
                    mass=w*prod(b for a,b,c in child)
                    packets=[]
                    for tup in product(*(c for a,b,c in child)):
                        packets.append((rule(t,z,*(a for a,b,c in tup)),
                                        w*prod(b for a,b,c in tup),
                                        (k,*(c for a,b,c in tup))))
                    cand.append((x,mass,packets));keys.append((k,*js))
            groups=bucket(cand,extension(t,s,q),q,tau)
            loc={keys[i]:j for j,ids in enumerate(groups) for i in ids}
            def classify(run):
                k,*subs=run
                return loc[(k,*(which[c,cs,rr] for c,cs,rr
                            in zip(ARITY[t],RULES[t,s][k][0],subs)))]
            ground=[[] for ids in groups]
            for item in inside(t,s):
                j=classify(item[2]);ground[j].append(item)
                which[t,s,item[2]]=j
            result=[]
            for j,ids in enumerate(groups):
                raw=ground[j]
                mass=sum(cand[i][1] for i in ids)
                center=scale(1/mass,add([scale(cand[i][1],cand[i][0]) for i in ids]))
                assert mass==sum(w for x,w,r in raw)
                assert center==scale(1/mass,add([scale(w,x) for x,w,r in raw]))
                packet,n=prune(sum((cand[i][2] for i in ids),[]),rows,p)
                removed+=n; cells_total+=1
                peak_packet=max(peak_packet,len(packet))
                assert len(packet)<=comb(len(rows)+p,p)
                witnesses={rr:x for x,w,rr in raw}
                assert all(witnesses.get(rr)==x and which[t,s,rr]==j for x,w,rr in packet)
                assert moments(packet,rows,p)==moments(raw,rows,p)
                if t==6:
                    sec=lambda A,B:sum(wa*wb*normpow(sub(a,b),q)
                                      for a,wa,_ in A for b,wb,_ in B)/mass/MASS
                    c=sec(packet,packet)
                    assert c==sec(raw,packet)
                    cert+=c
                    centered+=sum(w*normpow(sub(x,center),q) for x,w,r in raw)/MASS
                result.append((center,mass,packet))
            pools[t,s]=result
    baseline=sum(w*normpow(sub(x,MEAN),q) for x,w,r in ROOT)/MASS
    assert 0<cert<=epsilon**q*baseline
    if q==2: assert cert==2*centered
    assert removed>0 and max(D.values())>max(map(len,ROWS.values()))
    print("q,p",q,p,"runs",len(ROOT),"states",len(ROWS),"verified cells",
          cells_total,"pivots",removed,"peak legal packet",peak_packet,
          "exact coupling and relative bound PASS")
if __name__=="__main__":
    solve(2,2,F(1,2))
    solve(4,4,F(1))
